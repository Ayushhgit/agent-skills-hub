"""Find, fetch and install skills from this monorepo.

    python scripts/skills.py list [category]            # categories and repos
    python scripts/skills.py search <words>             # search skill names/paths (no download)
    python scripts/skills.py fetch <category|repo> ...  # shallow-init those submodules (alias: get)
    python scripts/skills.py install <skill> [--project | --target DIR] [--force] [--link]

<skill> can be:  skill-name | repo-name:skill-name | owner/repo:skill-name
<category> can be:  04-design | 04 | design | a unique prefix such as anim
Default install target is ~/.claude/skills/<skill-name>.
"""
import argparse
import json
import os
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "data" / "repos.json").read_text(encoding="utf-8"))
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
IGNORE = shutil.ignore_patterns(".git", ".github", "node_modules", "__pycache__", ".DS_Store")


def sub_path(r):
    owner, name = r["repo"].split("/")
    return f"{r['category']}/{owner}__{name}"


def all_skills():
    for r in DATA:
        for s in r["skills"]:
            yield r, s


def skill_id(r, s):
    return f"{r['name']}:{s['name']}"


def match_repo(token):
    t = token.lower()
    return [r for r in DATA if t in (r["repo"].lower(), r["name"].lower(), sub_path(r).lower())]


CATEGORIES = sorted({r["category"] for r in DATA})


def slug(cat):
    return cat.split("-", 1)[1]


def repos_for(token):
    """Repos a fetch/list target names: '04-design', '04' or 'design' first, then a repo, then a unique prefix like 'anim'."""
    t = token.lower()
    cats = [c for c in CATEGORIES if t in (c, c.split("-", 1)[0], slug(c))]
    if not cats:
        found = match_repo(token)
        if found:
            return found
        cats = [c for c in CATEGORIES if slug(c).startswith(t)]
    if len(cats) > 1:
        sys.exit(f"'{token}' matches several categories: {', '.join(cats)}")
    if not cats:
        sys.exit(f"unknown category or repo: {token}. Categories: {', '.join(slug(c) for c in CATEGORIES)}")
    return [r for r in DATA if r["category"] == cats[0]]


def initialized(r):
    p = ROOT / sub_path(r)
    return p.is_dir() and any(p.iterdir())


def fetch(repos):
    paths = [sub_path(r) for r in repos if not initialized(r)]
    if not paths:
        return
    print(f"fetching {len(paths)} sub-repo(s), shallow...")
    subprocess.run(
        ["git", "submodule", "update", "--init", "--depth", "1", "--", *paths], cwd=ROOT, check=True
    )


def cmd_list(a):
    cats = {}
    for r in DATA:
        cats.setdefault(r["category"], []).append(r)
    if a.category:
        keep = {r["category"] for t in a.category for r in repos_for(t)}
        cats = {c: rows for c, rows in cats.items() if c in keep}
    for cat, rows in cats.items():
        print(f"\n{cat}")
        for r in sorted(rows, key=lambda r: -r["stars"]):
            mark = "*" if initialized(r) else " "
            print(f"  {mark} {r['repo']:<55} {r['stars']:>7}★ {len(r['skills']):>5} skills")
    print("\n* = downloaded")


def cmd_search(a):
    words = [w.lower() for w in a.words]
    hits = [
        (r, s)
        for r, s in all_skills()
        if all(w in f"{r['repo']} {s['path']}".lower() for w in words)
    ]
    hits.sort(key=lambda x: (-x[0]["stars"], x[1]["name"]))
    for r, s in hits[: a.limit]:
        print(f"{skill_id(r, s):<60} {r['stars']:>7}★  {s['path']}")
    if len(hits) > a.limit:
        print(f"... {len(hits) - a.limit} more (use --limit)")
    if not hits:
        print("no match")


def cmd_fetch(a):
    repos = []
    for t in a.targets:
        repos += [r for r in repos_for(t) if r not in repos]
    fetch(repos)


def resolve(spec):
    if ":" in spec:
        repo_tok, name = spec.split(":", 1)
        repos = match_repo(repo_tok)
        if not repos:
            sys.exit(f"unknown repo: {repo_tok}")
        folder = lambda s: s["path"].rsplit("/", 1)[0] if "/" in s["path"] else ""
        cands = [(r, s) for r in repos for s in r["skills"] if folder(s).lower() == name.strip("/").lower()]
        if not cands:
            cands = [(r, s) for r in repos for s in r["skills"] if s["name"].lower() == name.lower()]
        if not cands:
            cands = [(r, s) for r in repos for s in r["skills"] if name.lower() in s["path"].lower()]
    else:
        cands = [(r, s) for r, s in all_skills() if s["name"].lower() == spec.lower()]
        if not cands:
            # a repo that is itself a single skill (SKILL.md at its root)
            cands = [(r, s) for r in match_repo(spec) for s in r["skills"]]
    if not cands:
        sys.exit(f"no skill matches '{spec}'. Try: python scripts/skills.py search {spec}")
    if len(cands) > 1:
        cands.sort(key=lambda x: -x[0]["stars"])
        print(f"'{spec}' matches {len(cands)} skills; pick one:")
        for r, s in cands[:30]:
            folder = s["path"].rsplit("/", 1)[0] if "/" in s["path"] else ""
            print(f"  {r['name']}:{folder or s['name']}   ({r['stars']}★)")
        sys.exit(1)
    return cands[0]


def cmd_install(a):
    r, s = resolve(a.skill)
    fetch([r])
    src_dir = ROOT / sub_path(r) / (s["path"].rsplit("/", 1)[0] if "/" in s["path"] else "")
    if not (src_dir / pathlib.Path(s["path"]).name).exists():
        sys.exit(f"{s['path']} not found in {sub_path(r)}; run fetch_metadata.py + build.py to refresh")
    if a.target:
        base = pathlib.Path(os.path.expanduser(a.target))
    elif a.project:
        base = pathlib.Path.cwd() / ".claude" / "skills"
    else:
        base = pathlib.Path.home() / ".claude" / "skills"
    dest = base / s["name"]
    if dest.exists() or dest.is_symlink():
        if not a.force:
            sys.exit(f"{dest} exists; use --force to replace")
        if dest.is_symlink() or dest.is_file():
            dest.unlink()
        else:
            shutil.rmtree(dest)
    base.mkdir(parents=True, exist_ok=True)
    if a.link:
        os.symlink(src_dir, dest, target_is_directory=True)
    else:
        shutil.copytree(src_dir, dest, ignore=IGNORE)
    print(f"installed {skill_id(r, s)} -> {dest}  (license: {r['license']})")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)
    l = sp.add_parser("list")
    l.add_argument("category", nargs="*", help="only these categories, e.g. design")
    l.set_defaults(fn=cmd_list)
    s = sp.add_parser("search")
    s.add_argument("words", nargs="+")
    s.add_argument("--limit", type=int, default=40)
    s.set_defaults(fn=cmd_search)
    f = sp.add_parser("fetch", aliases=["get"])
    f.add_argument("targets", nargs="+")
    f.set_defaults(fn=cmd_fetch)
    i = sp.add_parser("install")
    i.add_argument("skill")
    g = i.add_mutually_exclusive_group()
    g.add_argument("--project", action="store_true", help="install into ./.claude/skills")
    g.add_argument("--target", help="install into this skills directory")
    i.add_argument("--force", action="store_true", help="replace an existing install")
    i.add_argument("--link", action="store_true", help="symlink instead of copy (tracks updates)")
    i.set_defaults(fn=cmd_install)
    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
