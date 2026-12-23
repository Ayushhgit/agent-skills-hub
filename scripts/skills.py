"""Find, fetch and install skills from this monorepo.

    python scripts/skills.py list [category]            # categories and repos
    python scripts/skills.py search <words>             # search names, paths and descriptions (no download)
    python scripts/skills.py fetch <category|repo> ...  # shallow-init those submodules (alias: get)
    python scripts/skills.py install <skill> [--project | --target DIR] [--force] [--link]
    python scripts/skills.py install --pack design      # a hand-picked list from packs/design.txt
    python scripts/skills.py install --category design --top 10 [--dry-run]
    python scripts/skills.py packs                      # the packs you can install
    python scripts/skills.py installed                  # what this hub installed, and what has updates
    python scripts/skills.py update [name ...]          # re-install from the hub's newer pins (git pull first)
    python scripts/skills.py remove <name> ...          # uninstall

<skill> can be:  skill-name | repo-name:skill-name | owner/repo:skill-name
<category> can be:  04-design | 04 | design | a unique prefix such as anim
Default install target is ~/.claude/skills/<skill-name>.
"""
import argparse
import datetime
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
PACKS = ROOT / "packs"
RECORD = ".skills-hub.json"  # what this hub installed into a skills folder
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


def fetch(repos, refresh=False):
    """Shallow-init these submodules. refresh=True also moves ones already
    downloaded to the commit the hub now pins."""
    paths = [sub_path(r) for r in repos if refresh or not initialized(r)]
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
    hits = distinct(
        (r, s)
        for r, s in all_skills()
        if all(w in f"{r['repo']} {s['path']} {s['name']} {s.get('description', '')}".lower() for w in words)
    )
    hits.sort(key=lambda x: (-x[0]["stars"], x[1]["name"]))
    for r, s in hits[: a.limit]:
        about = s.get("description") or s["path"]
        print(f"{skill_id(r, s):<50} {r['stars']:>7}★  {about[:90]}")
    if len(hits) > a.limit:
        print(f"... {len(hits) - a.limit} more (use --limit)")
    if not hits:
        print("no match")


def cmd_fetch(a):
    repos = []
    for t in a.targets:
        repos += [r for r in repos_for(t) if r not in repos]
    fetch(repos)


def folder(s):
    return s["path"].rsplit("/", 1)[0] if "/" in s["path"] else ""


def basename(s):
    return folder(s).rsplit("/", 1)[-1].lower()


def distinct(cands):
    """One entry per repo and skill name. Many repos ship the same skill several times
    (one copy per agent, or per translation); keep the copy with the shortest path."""
    best = {}
    for r, s in cands:
        key = (r["repo"], s["name"].lower())
        if key not in best or (len(s["path"]), s["path"]) < (len(best[key][1]["path"]), best[key][1]["path"]):
            best[key] = (r, s)
    return list(best.values())


def resolve(spec):
    """The one (repo, skill) a spec names. Raises LookupError with a message otherwise."""
    if ":" in spec:
        repo_tok, name = spec.split(":", 1)
        repos = match_repo(repo_tok)
        if not repos:
            raise LookupError(f"unknown repo: {repo_tok}")
        cands = [(r, s) for r in repos for s in r["skills"] if folder(s).lower() == name.strip("/").lower()]
        if not cands:
            cands = [(r, s) for r in repos for s in r["skills"] if s["name"].lower() == name.lower()]
        if not cands:  # the folder's own name, which a skill's frontmatter name can differ from
            cands = [(r, s) for r in repos for s in r["skills"] if basename(s) == name.lower()]
        if not cands:
            cands = [(r, s) for r in repos for s in r["skills"] if name.lower() in s["path"].lower()]
    else:
        cands = [(r, s) for r, s in all_skills() if s["name"].lower() == spec.lower()]
        if not cands:
            cands = [(r, s) for r, s in all_skills() if basename(s) == spec.lower()]
        if not cands:
            # a repo that is itself a single skill (SKILL.md at its root)
            cands = [(r, s) for r in match_repo(spec) for s in r["skills"]]
    cands = distinct(cands)
    if not cands:
        raise LookupError(f"no skill matches '{spec}'. Try: python scripts/skills.py search {spec}")
    if len(cands) > 1:
        cands.sort(key=lambda x: -x[0]["stars"])
        lines = [f"'{spec}' matches {len(cands)} skills; pick one:"]
        lines += [f"  {r['name']}:{folder(s) or s['name']}   ({r['stars']}★)" for r, s in cands[:30]]
        raise LookupError("\n".join(lines))
    return cands[0]


def pack_specs(name):
    f = PACKS / f"{name}.txt"
    if not f.is_file():
        have = ", ".join(sorted(x.stem for x in PACKS.glob("*.txt"))) or "none"
        sys.exit(f"no pack '{name}' (looked for {f.relative_to(ROOT)}). Packs: {have}")
    lines = (l.split("#", 1)[0].strip() for l in f.read_text(encoding="utf-8").splitlines())
    return [l for l in lines if l]


def top_of(token, n):
    """A spread across the most-starred repos of a category (or one repo):
    one skill from each repo per round, until n are picked."""
    def main_first(pick):
        # a repo's own skill (taste-skill in Leonxlnx/taste-skill) first, then the shallowest paths
        repo, name = pick[0]["name"].lower(), pick[1]["name"].lower()
        own = 0 if name == repo else 1 if name in repo or repo in name else 2
        return own, pick[1]["path"].count("/"), pick[1]["path"]

    repos = sorted(repos_for(token), key=lambda r: -r["stars"])
    queues = [sorted(distinct((r, s) for s in r["skills"]), key=main_first) for r in repos]
    picks = []
    while len(picks) < n and any(queues):
        for q in queues:
            if q and len(picks) < n:
                picks.append(q.pop(0))
    return picks


def dest_names(picks, base, force):
    """Install folder for each pick. A name taken earlier in this batch gets the repo
    repo owner in front, so two skills called `critique` never overwrite each other."""
    used, out = set(), []
    for r, s in picks:
        tail = folder(s).replace("/", "-") or s["name"]
        owner = r["repo"].split("/")[0]
        for name in (s["name"], f"{owner}__{s['name']}", f"{r['repo'].replace('/', '__')}__{tail}"):
            if name.lower() not in used:
                break
        used.add(name.lower())
        dest = base / name
        exists = dest.exists() or dest.is_symlink()
        out.append((r, s, dest, "replace" if exists and force else "exists" if exists else "new"))
    return out


def copy_skill(r, s, dest, link):
    src_dir = ROOT / sub_path(r) / folder(s)
    if not (src_dir / pathlib.Path(s["path"]).name).exists():
        return f"{s['path']} not found in {sub_path(r)}; run fetch_metadata.py + build.py to refresh"
    if dest.is_symlink() or dest.is_file():
        dest.unlink()
    elif dest.exists():
        shutil.rmtree(dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    if link:
        os.symlink(src_dir, dest, target_is_directory=True)
    else:
        shutil.copytree(src_dir, dest, ignore=IGNORE)
    return None


def target_base(a):
    if a.target:
        return pathlib.Path(os.path.expanduser(a.target))
    if a.project:
        return pathlib.Path.cwd() / ".claude" / "skills"
    return pathlib.Path.home() / ".claude" / "skills"


def load_record(base):
    f = base / RECORD
    return json.loads(f.read_text(encoding="utf-8")) if f.is_file() else {}


def save_record(base, record):
    base.mkdir(parents=True, exist_ok=True)
    (base / RECORD).write_text(json.dumps(record, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def remember(record, r, s, dest, link):
    record[dest.name] = {"repo": r["repo"], "skill": s["name"], "path": s["path"], "sha": r["sha"],
                         "link": bool(link), "installed": datetime.date.today().isoformat()}


def cmd_install(a):
    base = target_base(a)

    if a.top is not None and not a.category:
        sys.exit("--top goes with --category")
    specs = list(a.skills) + (pack_specs(a.pack) if a.pack else [])
    if not specs and not a.category:
        sys.exit("name a skill, or use --pack <name> or --category <name>")

    # One skill named on its own keeps the old, strict behaviour.
    single = len(a.skills) == 1 and not a.pack and not a.category
    picks, failed = [], []
    for spec in specs:
        try:
            pick = resolve(spec)
        except LookupError as e:
            if single:
                sys.exit(str(e))
            failed.append(f"{spec}: {str(e).splitlines()[0]}")
            continue
        if pick not in picks:
            picks.append(pick)
    if a.category:
        picks += [p for p in top_of(a.category, a.top or 10) if p not in picks]

    plan = dest_names(picks, base, a.force)
    if single and plan[0][3] == "exists":
        sys.exit(f"{plan[0][2]} exists; use --force to replace")

    if a.dry_run:
        for r, s, dest, state in plan:
            note = {"new": "", "exists": "  (exists: skipped, --force replaces)", "replace": "  (replaces existing)"}[state]
            print(f"{dest.name:<40} {r['repo'] + ':' + s['name']:<60} {r['license']}{note}")
            if s.get("n_scripts"):
                print(f"{'':<40} bundles {s['n_scripts']} script(s): {', '.join(s['scripts'][:5])}"
                      + (f" +{s['n_scripts'] - 5} more" if s["n_scripts"] > 5 else ""))
        renamed = sum(1 for r, s, dest, _ in plan if dest.name != s["name"])
        scripted = sum(1 for _, s, _, _ in plan if s.get("n_scripts"))
        print(f"\n{len(plan)} skill(s) from {len({r['repo'] for r, *_ in plan})} repo(s) -> {base}"
              + (f"; {renamed} renamed to avoid a name clash" if renamed else ""))
        if scripted:
            print(f"{scripted} of them bundle scripts your agent may run: read them before installing.")
        for f in failed:
            print(f"not found: {f}")
        return

    todo = [p for p in plan if p[3] != "exists"]
    fetch(list({r["repo"]: r for r, *_ in todo}.values()))
    record = load_record(base)
    for r, s, dest, state in plan:
        if state == "exists":
            print(f"skipped {skill_id(r, s)}: {dest} exists (use --force to replace)")
            continue
        err = copy_skill(r, s, dest, a.link)
        if err:
            if single:
                sys.exit(err)
            failed.append(f"{skill_id(r, s)}: {err}")
        else:
            remember(record, r, s, dest, a.link)
            save_record(base, record)
            print(f"installed {skill_id(r, s)} -> {dest}  (license: {r['license']})")
    for f in failed:
        print(f"failed: {f}")
    if failed:
        sys.exit(1)


def catalog_entry(rec):
    """The catalog's current (repo, skill) for an install record, or None."""
    repos = [r for r in DATA if r["repo"].lower() == rec["repo"].lower()]
    if not repos:
        return None
    r = repos[0]
    same_path = [s for s in r["skills"] if s["path"] == rec["path"]]
    same_name = [s for s in r["skills"] if s["name"].lower() == rec["skill"].lower()]
    if same_path:
        return r, same_path[0]
    if same_name:  # the skill moved inside its repo
        return distinct((r, s) for s in same_name)[0]
    return None


def install_state(base, name, rec):
    if not ((base / name).exists() or (base / name).is_symlink()):
        return "missing"
    hit = catalog_entry(rec)
    if not hit:
        return "gone from catalog"
    return "up to date" if hit[0]["sha"] == rec["sha"] else "update available"


def cmd_installed(a):
    base = target_base(a)
    record = load_record(base)
    if not record:
        print(f"nothing installed by this hub in {base}")
    for name, rec in sorted(record.items()):
        state = install_state(base, name, rec)
        how = "link" if rec.get("link") else "copy"
        print(f"{name:<40} {rec['repo'] + ':' + rec['skill']:<55} {rec['installed']}  {how:<4}  {state}")
    others = sorted(d.name for d in base.iterdir() if not d.name.startswith(".") and d.name not in record) if base.is_dir() else []
    if others:
        print(f"\n{len(others)} other skill folder(s) here were not installed by this hub")
    if any(install_state(base, n, r) == "update available" for n, r in record.items()):
        print("\nupdates come from this hub's pins: `git pull` in the hub, then `skills.py update`")


def cmd_update(a):
    base = target_base(a)
    record = load_record(base)
    names = a.names or sorted(record)
    unknown = [n for n in names if n not in record]
    if unknown:
        sys.exit(f"not installed by this hub: {', '.join(unknown)}. See: python scripts/skills.py installed")
    todo = []
    for n in names:
        state = install_state(base, n, record[n])
        if state == "gone from catalog":
            print(f"skipped {n}: {record[n]['repo']} is no longer in the catalog")
        elif state == "up to date" and not a.force:
            continue
        else:
            todo.append((n, *catalog_entry(record[n])))
    if not todo:
        print("everything is up to date with this hub's pins (`git pull` in the hub for newer ones)")
        return
    fetch(list({r["repo"]: r for _, r, _ in todo}.values()), refresh=True)
    for n, r, s in todo:
        err = copy_skill(r, s, base / n, record[n].get("link"))
        if err:
            print(f"failed {n}: {err}")
            continue
        old = record[n]["sha"][:7]
        remember(record, r, s, base / n, record[n].get("link"))
        save_record(base, record)
        print(f"updated {n}: {r['repo']} {old} -> {r['sha'][:7]}")


def cmd_remove(a):
    base = target_base(a)
    record = load_record(base)
    for n in a.names:
        dest = base / n
        if n not in record and not a.force:
            print(f"skipped {n}: not installed by this hub (use --force to delete it anyway)")
            continue
        if dest.is_symlink() or dest.is_file():
            dest.unlink()
        elif dest.exists():
            shutil.rmtree(dest)
        record.pop(n, None)
        save_record(base, record)
        print(f"removed {dest}")


def cmd_packs(_):
    files = sorted(PACKS.glob("*.txt"))
    if not files:
        print("no packs yet: add a file under packs/")
    for f in files:
        print(f"{f.stem:<20} {len(pack_specs(f.stem)):>3} skills   python scripts/skills.py install --pack {f.stem}")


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
    i.add_argument("skills", nargs="*", metavar="skill")
    i.add_argument("--pack", help="install every skill listed in packs/<name>.txt")
    i.add_argument("--category", help="install a spread of skills from a category, e.g. design")
    i.add_argument("--top", type=int, help="how many skills --category installs (default 10)")
    i.add_argument("--dry-run", action="store_true", help="show what would be installed and stop")
    g = i.add_mutually_exclusive_group()
    g.add_argument("--project", action="store_true", help="install into ./.claude/skills")
    g.add_argument("--target", help="install into this skills directory")
    i.add_argument("--force", action="store_true", help="replace an existing install")
    i.add_argument("--link", action="store_true", help="symlink instead of copy (tracks updates)")
    i.set_defaults(fn=cmd_install)
    sp.add_parser("packs").set_defaults(fn=cmd_packs)

    where = argparse.ArgumentParser(add_help=False)
    wg = where.add_mutually_exclusive_group()
    wg.add_argument("--project", action="store_true", help="the ./.claude/skills folder")
    wg.add_argument("--target", help="this skills folder")
    sp.add_parser("installed", parents=[where]).set_defaults(fn=cmd_installed)
    u = sp.add_parser("update", parents=[where])
    u.add_argument("names", nargs="*", help="installed folder names (default: all)")
    u.add_argument("--force", action="store_true", help="re-install even if already at the hub's pin")
    u.set_defaults(fn=cmd_update)
    rm = sp.add_parser("remove", parents=[where])
    rm.add_argument("names", nargs="+", help="installed folder names")
    rm.add_argument("--force", action="store_true", help="also delete folders this hub did not install")
    rm.set_defaults(fn=cmd_remove)
    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
