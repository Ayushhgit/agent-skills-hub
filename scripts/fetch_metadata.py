"""Fetch metadata for every repo in repos.tsv using the GitHub CLI.

Writes data/repos.json with stars, license, description, default branch,
pinned commit SHA and, for every SKILL.md in the repo: its path, its name and
description from the frontmatter, and the scripts bundled next to it.
Needs `gh` logged in. No cloning required.

    python scripts/fetch_metadata.py               # refresh everything to the latest upstream commit
    python scripts/fetch_metadata.py --keep-pins   # keep the pinned commits; only fill in missing skill details

Cheap on API quota, so the weekly GitHub Action fits in its token's limit:
- repo metadata comes from GraphQL, 40 repos per request
- a repo's file tree is fetched again only when its commit changed
- SKILL.md frontmatter comes from GraphQL too, 50 files per request, and is
  read again only when the file's blob changed
- if a repo cannot be fetched, its last known entry is kept
"""
import argparse
import concurrent.futures as cf
import json
import pathlib
import re
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "repos.tsv"
OUT = ROOT / "data" / "repos.json"
BATCH = 40
BLOB_BATCH = 50
SCRIPT_EXT = {".sh", ".bash", ".zsh", ".py", ".js", ".mjs", ".cjs", ".ts", ".rb", ".pl", ".php",
              ".ps1", ".bat", ".cmd", ".go", ".rs", ".lua", ".swift", ".kts", ".exe", ".bin"}
MAX_SCRIPTS = 5  # name a few; n_scripts has the full count
MAX_DESCRIPTION = 200
NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,79}$")

# Security scanners whose SKILL.md files are test fixtures (some deliberately
# malicious). Keep the repo, but never offer those files for install.
FIXTURE_REPOS = {"snyk/agent-scan", "cisco-ai-defense/skill-scanner", "nvidia/skillspector"}

FIELDS = """
  nameWithOwner name url description stargazerCount forkCount isArchived createdAt
  watchers { totalCount }
  licenseInfo { spdxId }
  defaultBranchRef { name target { oid } }
"""


def gh(*args, attempts=4):
    for i in range(attempts):
        r = subprocess.run(["gh", "api", *args], capture_output=True, text=True, encoding="utf-8")
        if r.returncode == 0:
            return json.loads(r.stdout)
        err = r.stderr.strip() or r.stdout.strip()
        # GraphQL returns partial data plus errors for missing repos: keep the data
        if r.stdout.strip().startswith("{") and '"data"' in r.stdout:
            return json.loads(r.stdout)
        if "Not Found" in err or i == attempts - 1:
            raise RuntimeError(err)
        time.sleep(2 * (i + 1))


def read_manifest():
    rows = []
    for line in MANIFEST.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        cat, repo = line.split("\t")
        rows.append((cat, repo))
    return rows


def graphql_meta(repos):
    """{requested owner/repo: repository fields or None}"""
    out = {}
    for start in range(0, len(repos), BATCH):
        chunk = repos[start : start + BATCH]
        parts = []
        for i, repo in enumerate(chunk):
            owner, name = repo.split("/")
            parts.append(f'r{i}: repository(owner: {json.dumps(owner)}, name: {json.dumps(name)}) {{{FIELDS}}}')
        data = gh("graphql", "-f", "query={" + "\n".join(parts) + "}").get("data") or {}
        for i, repo in enumerate(chunk):
            out[repo] = data.get(f"r{i}")
    return out


def is_script(item):
    p = item["path"].lower()
    return item.get("mode") == "100755" or any(p.endswith(e) for e in SCRIPT_EXT)


def skills_for(repo, sha, name):
    tree = gh(f"repos/{repo}/git/trees/{sha}?recursive=1")
    items = [i for i in tree.get("tree", []) if i["type"] == "blob"]
    skills = {}
    for item in items:
        p = item["path"]
        if re.search(r"(^|/)SKILL\.md$", p, re.I):
            d = p.rsplit("/", 1)[0] if "/" in p else ""
            skills[d] = {"name": d.rsplit("/", 1)[-1] if d else name, "path": p, "blob": item["sha"],
                         "files": 0, "scripts": []}
    # everything under a skill's folder is installed with it: count it, and name the scripts
    for item in items:
        p = item["path"]
        parts = p.split("/")
        for depth in range(len(parts)):
            d = "/".join(parts[:depth])
            s = skills.get(d)
            if s is None:
                continue
            s["files"] += 1
            if is_script(item):
                s["scripts"].append(p[len(d) + 1:] if d else p)
    out = []
    for s in skills.values():
        s["n_scripts"] = len(s["scripts"])
        s["scripts"] = sorted(s["scripts"])[:MAX_SCRIPTS]
        out.append(s)
    out.sort(key=lambda s: s["path"].lower())
    if repo.lower() in FIXTURE_REPOS:
        out = []
    return out, tree.get("truncated", False)


def unquote(v):
    v = v.strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "'\"":
        q, v = v[0], v[1:-1]
        v = v.replace("''", "'") if q == "'" else v.replace('\\"', '"')
    return v


def frontmatter(text):
    """name and description from a SKILL.md's YAML frontmatter (the common shapes:
    plain, quoted, folded > and literal | values, and indented continuation lines)."""
    lines = (text or "").lstrip("\ufeff").splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    fm, key, buf = {}, None, []

    def flush():
        if key in ("name", "description"):
            fm[key] = unquote(" ".join(x.strip() for x in buf if x.strip()))

    for line in lines[1:200]:
        if line.strip() in ("---", "..."):
            break
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if m and not line.startswith((" ", "\t")):
            flush()
            key, val = m.group(1).lower(), m.group(2)
            buf = [] if val.strip() in ("", "|", ">", "|-", ">-", "|+", ">+") else [val]
        elif key:
            buf.append(line)
    flush()
    return fm


def fetch_frontmatter(blobs):
    """{blob sha: {"name", "description"}} for [(owner/repo, blob sha)], 50 per GraphQL request."""
    out = {}

    def one(chunk):
        parts = []
        for i, (repo, oid) in enumerate(chunk):
            owner, name = repo.split("/")
            parts.append(f'b{i}: repository(owner: {json.dumps(owner)}, name: {json.dumps(name)}) '
                         f'{{ object(oid: "{oid}") {{ ... on Blob {{ text }} }} }}')
        try:
            data = gh("graphql", "-f", "query={" + "\n".join(parts) + "}").get("data") or {}
        except RuntimeError as e:
            print("WARN frontmatter batch failed:", str(e)[:200], file=sys.stderr)
            return {}
        got = {}
        for i, (_, oid) in enumerate(chunk):
            obj = (data.get(f"b{i}") or {}).get("object") or {}
            got[oid] = frontmatter(obj.get("text") or "")
        return got

    chunks = [blobs[i:i + BLOB_BATCH] for i in range(0, len(blobs), BLOB_BATCH)]
    with cf.ThreadPoolExecutor(max_workers=4) as ex:
        for n, got in enumerate(ex.map(one, chunks), 1):
            out.update(got)
            if n % 50 == 0:
                print(f"frontmatter: {n}/{len(chunks)} requests", file=sys.stderr)
    return out


def add_details(results, cache):
    """Fill each skill's name and description from its SKILL.md frontmatter, reusing
    what the last run read for any blob that has not changed."""
    known = {}  # blob sha -> {"name", "description"}
    for old in cache.values():
        for s in old.get("skills", []):
            if s.get("blob") and "description" in s:
                known[s["blob"]] = {"name": s["name"], "description": s["description"]}
    todo, seen = [], set()
    for r in results:
        for s in r["skills"]:
            b = s.get("blob")
            if b and b not in known and b not in seen:
                seen.add(b)
                todo.append((r["repo"], b))
    if todo:
        print(f"reading frontmatter of {len(todo)} SKILL.md files", file=sys.stderr)
        known.update(fetch_frontmatter(todo))
    for r in results:
        for s in r["skills"]:
            fm = known.get(s.get("blob"))
            if fm is None:
                continue
            fm_name = (fm.get("name") or "").strip()
            if NAME_RE.match(fm_name):
                s["name"] = fm_name
            s["description"] = " ".join((fm.get("description") or "").split())[:MAX_DESCRIPTION].rstrip()


def dump(repos):
    """repos.json with one line per skill: about half the size of indent=2, and diffs stay readable."""
    parts = []
    for r in repos:
        head = json.dumps({k: v for k, v in r.items() if k != "skills"}, indent=2, ensure_ascii=False)[:-2]
        skills = ",\n".join("    " + json.dumps(s, ensure_ascii=False) for s in r["skills"])
        parts.append(head + ',\n  "skills": [' + (f"\n{skills}\n  " if skills else "") + "]\n}")
    return "[\n" + ",\n".join(parts) + "\n]\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--keep-pins", action="store_true",
                    help="keep each repo's pinned commit instead of moving to the latest one")
    args = ap.parse_args()
    rows = read_manifest()
    cache = {}
    if OUT.exists():
        for x in json.loads(OUT.read_text(encoding="utf-8")):
            cache[x["repo"].lower()] = x
            cache[x.get("requested", x["repo"]).lower()] = x

    metas = graphql_meta([r for _, r in rows])
    results, errors, trees = [], [], 0

    def build(cat, repo):
        m = metas.get(repo)
        old = cache.get(repo.lower())
        if not m or not m.get("defaultBranchRef"):
            if old:
                return {**old, "category": cat, "requested": repo}, f"{repo}: not reachable, kept last known entry"
            return None, f"{repo}: not found"
        full = m["nameWithOwner"]
        sha = m["defaultBranchRef"]["target"]["oid"]
        if args.keep_pins and old:
            sha = old["sha"]
        # entries written before skills carried a blob sha need their tree read once more
        current = old and all("blob" in s for s in old["skills"])
        if current and old.get("sha") == sha and old["repo"].lower() == full.lower():
            skills, truncated, fetched = old["skills"], old.get("tree_truncated", False), False
        else:
            try:
                skills, truncated = skills_for(full, sha, m["name"])
                fetched = True
            except Exception as e:  # noqa: BLE001
                if old:
                    return {**old, "category": cat, "requested": repo}, f"{repo}: tree failed ({e}), kept last known entry"
                return None, f"{repo}: {e}"
        if full.lower() in FIXTURE_REPOS:
            skills = []
        return {
            "requested": repo,
            "category": cat,
            "repo": full,
            "name": m["name"],
            "stars": m["stargazerCount"],
            "license": (m.get("licenseInfo") or {}).get("spdxId") or "NOASSERTION",
            "description": (m.get("description") or "").strip(),
            "branch": m["defaultBranchRef"]["name"],
            "sha": sha,
            "url": m["url"],
            "tree_truncated": truncated,
            "created": m["createdAt"][:10],
            "forks": m["forkCount"],
            "watchers": m["watchers"]["totalCount"],
            "archived": m["isArchived"],
            "skills": skills,
            "_fetched": fetched,
        }, None

    with cf.ThreadPoolExecutor(max_workers=8) as ex:
        for res, err in ex.map(lambda cr: build(*cr), rows):
            if err:
                errors.append(err)
            if res:
                trees += res.pop("_fetched", False)
                results.append(res)

    add_details(results, cache)

    # renamed repos redirect: keep the first entry per canonical name
    seen, unique = set(), []
    for x in results:
        if x["repo"].lower() not in seen:
            seen.add(x["repo"].lower())
            unique.append(x)
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(dump(unique), encoding="utf-8")
    print(f"ok={len(unique)} trees_fetched={trees} warnings={len(errors)} "
          f"skills={sum(len(x['skills']) for x in unique)}")
    for e in errors:
        print("WARN", e, file=sys.stderr)


if __name__ == "__main__":
    main()
