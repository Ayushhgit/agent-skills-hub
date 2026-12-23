"""Build the monorepo from data/repos.json.

- Writes .gitmodules (one submodule per repo, shallow, tracking its default branch)
- Registers each submodule at its pinned commit with `git update-index`
  (no cloning needed; the pointer is all git stores)
- Writes README.md (catalog) and INDEX.md (every individual SKILL.md)
- Writes docs/skills.json for the search page in docs/index.html

Run after scripts/fetch_metadata.py.
"""
import json
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "data" / "repos.json").read_text(encoding="utf-8"))
# SHA-256 repositories cannot be submodules of a SHA-1 repository
for _r in [r for r in DATA if len(r["sha"]) != 40]:
    print(f"skip {_r['repo']}: SHA-256 object format")
DATA = [r for r in DATA if len(r["sha"]) == 40]

CATEGORIES = {
    "01-official": ("Official", "Skills published by the companies behind the tools (Anthropic, OpenAI, Google, Microsoft, Vercel, Cloudflare, Hugging Face, Sentry...)."),
    "02-engineering": ("Engineering workflows", "Methodologies and skill packs that change how an agent plans, codes, reviews, tests and ships."),
    "03-underrated": ("Underrated and new", "Small, sharp, newer skills that do one thing well. Several have under 3k stars and are easy to miss."),
    "04-design": ("Design and frontend", "Taste, UI/UX, anti-slop interfaces and design systems."),
    "16-animation-motion": ("Animation, motion and 3D", "GSAP, Three.js, WebGL shaders, Motion, Remotion, HyperFrames, Awwwards-style scroll effects, motion graphics and video."),
    "05-browser-testing": ("Browser and testing", "Let the agent drive a real browser, run Playwright and check its own work."),
    "06-docs-diagrams": ("Docs, diagrams and explainers", "Architecture diagrams, draw.io, Excalidraw, HTML explainers and slide decks."),
    "07-research-writing": ("Research and writing", "Science, social/web research, paper review and human-sounding prose."),
    "08-security": ("Security", "Audits, vulnerability research, skill scanning and reverse engineering. For authorized work only."),
    "09-business": ("Marketing, product and business", "Marketing, SEO, product management, founders and trading research."),
    "10-media-games": ("Media and games", "Game dev, Blender, sprites, motion graphics and image/content pipelines."),
    "12-devops-cloud-data": ("DevOps, cloud and data", "Kubernetes, Terraform, AWS/GCP/Azure, CI/CD, observability, databases and data engineering."),
    "13-languages-platforms": ("Languages and platforms", "Language, framework, mobile, desktop, embedded and game-engine skills."),
    "14-ai-ml-agents": ("AI, ML and agent building", "ML training, RAG, evals, MCP, prompt and context engineering, agent memory and meta-skills."),
    "15-productivity-knowledge": ("Productivity and knowledge", "Notes, second brain, documents, email, learning and everyday domains."),
    "11-mega-collections": ("Mega collections and directories", "Huge aggregations and curated link lists. Big to clone: fetch only what you need."),
}

NOTES = {
    "anthropics/financial-services": "Anthropic skills and plugins for finance: research, modeling, analysis.",
    "gsd-build/get-shit-done": "Command and workflow framework (no SKILL.md files).",
    "NVIDIA/SkillSpector": "Security scanner for agent skills. Its SKILL.md files are test fixtures, so they are hidden from the installer.",
    "snyk/agent-scan": "Scans skills and MCP servers for prompt injection and exfiltration. SKILL.md files are test fixtures (hidden).",
    "cisco-ai-defense/skill-scanner": "Skill scanner for prompt injection and malicious patterns. SKILL.md files are test fixtures (hidden).",
    "VoltAgent/awesome-design-md": "DESIGN.md files extracted from popular brand design systems: drop one in and the agent matches that look.",
    "VoltAgent/awesome-claude-design": "68 DESIGN.md design-system inspirations for Claude Design and coding agents.",
    "VoltAgent/official-design-md": "Official DESIGN.md files published by companies themselves.",
    "emilkowalski/skills": "Emil Kowalski's animation and interface-craft skills (web animation, easing, transitions).",
    "heygen-com/hyperframes": "HyperFrames: HTML-based video and motion graphics framework with agent skills.",
    "VoltAgent/claude-code-skills": "Curated link list (no SKILL.md files).",
    "travisvn/awesome-claude-skills": "Curated link list.",
    "hesreallyhim/awesome-claude-code": "Curated link list of skills, hooks, commands and tools.",
    "agentskills/agentskills": "The open Agent Skills specification.",
    "vercel-labs/skills": "The `npx skills` installer CLI.",
    "multica-ai/andrej-karpathy-skills": "A single CLAUDE.md/skill of Karpathy-style coding rules.",
    "karthikrshet/seed-skill": "Seed skill: idea to funded startup (research, sizing, model, deck, SAFE math, YC review).",
    "mankidev/antialgorithm": "Anti-algorithm skill: steers the model off its first, most average pick.",
    "Q00/ouroboros": "Interview-gated spec (\"Seed\") generation and self-improving agent loop.",
}


def write(path, text):
    # open() rather than Path.write_text(newline=...), which needs Python 3.10
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def distinct_count(rows):
    """Skills once per repo and name: many repos ship one copy per agent or per translation."""
    return len({(r["repo"], s["name"].lower()) for r in rows for s in r["skills"]})


def distinct_skills(r):
    """[(skill, copies)] once per name, keeping the copy with the shortest path."""
    groups = {}
    for s in r["skills"]:
        groups.setdefault(s["name"].lower(), []).append(s)
    out = [(min(g, key=lambda s: (len(s["path"]), s["path"])), len(g)) for g in groups.values()]
    return sorted(out, key=lambda x: x[0]["path"].lower())


def sh(*args):
    subprocess.run(args, cwd=ROOT, check=True)


def path_for(r):
    owner, name = r["repo"].split("/")
    return f"{r['category']}/{owner}__{name}"


def clean(text, limit=140):
    text = " ".join((text or "").split()).replace("|", "\\|")
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def stars(n):
    return f"{n/1000:.1f}k" if n >= 1000 else str(n)


def count(r):
    n = distinct_count([r])
    return f"{n}+" if r["tree_truncated"] else str(n)


def write_gitmodules():
    lines = []
    for r in DATA:
        p = path_for(r)
        lines += [
            f'[submodule "{p}"]',
            f"\tpath = {p}",
            f"\turl = https://github.com/{r['repo']}.git",
            f"\tbranch = {r['branch']}",
            "\tshallow = true",
        ]
    write(ROOT / ".gitmodules", "\n".join(lines) + "\n")


def register_gitlinks():
    current = subprocess.run(
        ["git", "ls-files", "-s"], cwd=ROOT, capture_output=True, text=True, check=True
    ).stdout
    staged = {}
    for line in current.splitlines():
        meta, p = line.split("\t", 1)
        mode, sha, _ = meta.split()
        if mode == "160000":
            staged[p] = sha
    wanted = {path_for(r): r["sha"] for r in DATA}
    for p in staged.keys() - wanted.keys():
        sh("git", "update-index", "--force-remove", p)
        d = ROOT / p
        if d.is_dir() and not any(d.iterdir()):
            d.rmdir()
    for p, sha in wanted.items():
        (ROOT / p).mkdir(parents=True, exist_ok=True)
        if staged.get(p) != sha:
            sh("git", "update-index", "--add", "--cacheinfo", f"160000,{sha},{p}")


def write_readme():
    total = sum(len(r["skills"]) for r in DATA)
    mega = [r for r in DATA if r["category"] == "11-mega-collections"]
    empty = sum(1 for r in DATA if not r["skills"])
    out = [
        "# Agent Skills Monorepo",
        "",
        f"One repository, **{len(DATA)} skill repositories** as git submodules, **{total:,} `SKILL.md` files**.",
        f"That is **{distinct_count(DATA):,} distinct skills** once per-agent and translated copies are counted once;",
        f"{distinct_count(mega):,} of them come from the {len(mega)} mega collections, and {empty} of the repos are",
        "link lists or frameworks with no `SKILL.md` of their own.",
        "",
        "Researched and curated from GitHub by stars, usefulness and freshness: official packs, the big",
        "frameworks, and a lot of small underrated skills that are easy to miss.",
        "",
        "Every repo was checked through the GitHub API: real `SKILL.md` files, not archived, active in 2026.",
        "Star-farmed look-alike repos, archived repos, detection-evasion tools and person-targeting OSINT were left out.",
        "",
        "Each skill repo stays a real sub-repository: its own history, its own license, one command to update.",
        "Nothing is copied or relicensed here.",
        "",
        "Works with Claude Code, Codex, Cursor, Gemini CLI, Copilot and any agent that reads `SKILL.md`.",
        "",
        "- [Search page](https://ayushhgit.github.io/agent-skills-hub/): search every skill by name or description and copy its install command",
        "- [INDEX.md](INDEX.md): every individual skill with a direct link, one page per category",
        "- [data/repos.json](data/repos.json): machine-readable catalog (stars, license, pinned commit, skill paths)",
        "",
        "## Quick start",
        "",
        "```bash",
        "# 1. Clone the hub only (fast: submodules are just pointers)",
        "git clone https://github.com/Ayushhgit/agent-skills-hub.git skills && cd skills",
        "",
        "# 2. Find a skill (works without downloading anything else)",
        "python scripts/skills.py search tdd",
        "",
        "# 3. Install it into ~/.claude/skills (downloads only that one sub-repo, shallow)",
        "python scripts/skills.py install superpowers:test-driven-development",
        "",
        "# Install into the current project instead (.claude/skills)",
        "python scripts/skills.py install antialgorithm --project",
        "",
        "# Install for another agent: --target ~/.codex/skills, ~/.cursor/skills, ...",
        "",
        "# Install a hand-picked pack (packs/*.txt), or a spread from a whole category",
        "python scripts/skills.py packs",
        "python scripts/skills.py install --pack design",
        "python scripts/skills.py install --category design --top 10 --dry-run",
        "# a second skill with a name already in the batch goes in <owner>__<name>",
        "",
        "# See what the hub installed, update it after a `git pull` of the hub, or remove it",
        "python scripts/skills.py installed",
        "python scripts/skills.py update",
        "python scripts/skills.py remove unslop",
        "```",
        "",
        "Fetch whole sub-repos when you want to browse them:",
        "",
        "```bash",
        "python scripts/skills.py fetch 03-underrated          # one category",
        "python scripts/skills.py get design                   # same, by short name (04-design, 04, design)",
        "python scripts/skills.py list design                  # what a category holds, before you fetch it",
        "python scripts/skills.py fetch obra/superpowers       # one repo",
        "git submodule update --init --depth 1                 # everything (large: several GB)",
        "```",
        "",
        "Update every pointer to the latest upstream commit and rebuild the catalog:",
        "",
        "```bash",
        "python scripts/fetch_metadata.py && python scripts/build.py",
        "```",
        "",
        "A weekly GitHub Action does this automatically (`.github/workflows/update.yml`).",
        "",
        "> **Review before you install.** Skills are instructions plus scripts that your agent will follow and run.",
        "> Read the `SKILL.md` and any bundled scripts first, the same as any code from the internet.",
        "> `NVIDIA/SkillSpector` (in 08-security) can scan skills for malicious patterns.",
        "",
        "## Catalog",
        "",
        "Stars and skill counts as of the last metadata refresh.",
        "",
    ]
    for cat, (title, blurb) in CATEGORIES.items():
        rows = sorted([r for r in DATA if r["category"] == cat], key=lambda r: -r["stars"])
        if not rows:
            continue
        out += [f"### {cat}: {title}", "", blurb, "", "| Repo | Stars | Skills | License | What it is |", "|---|---:|---:|---|---|"]
        for r in rows:
            desc = clean(NOTES.get(r["repo"]) or r["description"])
            out.append(
                f"| [{r['repo']}]({r['url']}) | {stars(r['stars'])} | {count(r)} | {r['license']} | {desc} |"
            )
        out.append("")
    out += [
        "## Licenses",
        "",
        "Every submodule keeps its upstream license; check it before redistributing anything from it.",
        "`NOASSERTION` means GitHub could not detect a standard license: treat it as all rights reserved",
        "unless the repo says otherwise. The scripts and docs in this hub are MIT.",
        "",
    ]
    write(ROOT / "README.md", "\n".join(out))


PER_REPO_CAP = 300
PAGE_BYTES = 400_000


def write_index():
    """INDEX.md is a table of contents; each category gets index/<category>.md
    (one big file would be too large for GitHub to render)."""
    idx = ROOT / "index"
    idx.mkdir(exist_ok=True)
    for old in idx.glob("*.md"):
        old.unlink()
    toc = [
        "# Skill Index",
        "",
        "Every skill in the sub-repositories, one page per category. Copies of the same skill",
        "inside one repo (one per agent, or per translation) are listed once.",
        "Install any of them with `python scripts/skills.py install <repo-name>:<skill-name>`,",
        "or search them all with `python scripts/skills.py search <words>`.",
        "",
        "| Category | Repos | Skills |",
        "|---|---:|---:|",
    ]
    for cat, (title, blurb) in CATEGORIES.items():
        rows = sorted([r for r in DATA if r["category"] == cat], key=lambda r: -r["stars"])
        if not rows:
            continue
        n = distinct_count(rows)
        toc.append(f"| [{cat}: {title}](index/{cat}.md) | {len(rows)} | {n:,} |")
        blocks = []
        for r in rows:
            b = [f"## [{r['repo']}]({r['url']})", "", f"{stars(r['stars'])} stars, {count(r)} skills, {r['license']}", ""]
            note = NOTES.get(r["repo"]) or r["description"]
            if note:
                b += [f"_{clean(note, 200)}_", ""]
            if cat == "11-mega-collections":
                b.append(f"Browse on GitHub: {r['url']}")
            elif not r["skills"]:
                b.append("_No installable SKILL.md files: see the repo README._")
            else:
                base = f"https://github.com/{r['repo']}/blob/{r['branch']}/"
                skills = distinct_skills(r)
                for s, copies in skills[:PER_REPO_CAP]:
                    folder = s["path"].rsplit("/", 1)[0] if "/" in s["path"] else "."
                    line = f"- [{s['name']}]({base}{s['path']}) `{folder}`"
                    if copies > 1:
                        line += f" ({copies} copies)"
                    if s.get("description"):
                        line += f": {clean(s['description'], 120)}"
                    b.append(line)
                extra = len(skills) - PER_REPO_CAP
                if extra > 0:
                    b.append(f"- ...and {extra} more: browse {r['url']} or use `scripts/skills.py search`")
            b.append("")
            blocks.append("\n".join(b))
        # pack repo blocks into pages small enough for GitHub to render
        pages, cur = [], []
        for b in blocks:
            if cur and sum(len(x.encode()) for x in cur) + len(b.encode()) > PAGE_BYTES:
                pages.append(cur)
                cur = []
            cur.append(b)
        pages.append(cur)
        names = [f"{cat}.md" if i == 0 else f"{cat}-{i + 1}.md" for i in range(len(pages))]
        links = " ".join(f"[{i + 1}]({n})" for i, n in enumerate(names)) if len(pages) > 1 else ""
        for i, (name, page) in enumerate(zip(names, pages)):
            head = [f"# {cat}: {title}" + (f" (part {i + 1} of {len(pages)})" if len(pages) > 1 else ""), "", blurb, "",
                    "[Back to index](../INDEX.md)" + (f" · Parts: {links}" if links else ""), ""]
            write(idx / name, "\n".join(head) + "\n" + "\n".join(page))
        parts = "" if len(pages) == 1 else " (" + ", ".join(f"[part {i + 1}](index/{n})" for i, n in enumerate(names)) + ")"
        toc[-1] = toc[-1].replace(f"(index/{cat}.md) |", f"(index/{cat}.md){parts} |")
    toc.append("")
    write(ROOT / "INDEX.md", "\n".join(toc))


def write_site():
    """docs/skills.json for the search page in docs/index.html (GitHub Pages, main branch, /docs).
    Like INDEX.md, it leaves out the mega collections' skills and lists each skill once per repo."""
    repos, skills = [], []
    for r in sorted(DATA, key=lambda r: -r["stars"]):
        if r["category"] == "11-mega-collections" or not r["skills"]:
            continue
        i = len(repos)
        repos.append([r["repo"], r["stars"], r["license"], r["category"], r["branch"]])
        for s, _ in distinct_skills(r):
            skills.append([i, s["name"], s["path"], " ".join((s.get("description") or "").split())[:160], s.get("n_scripts", 0)])
    (ROOT / "docs").mkdir(exist_ok=True)
    write(ROOT / "docs" / "skills.json",
          json.dumps({"repos": repos, "skills": skills}, ensure_ascii=False, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    write_gitmodules()
    register_gitlinks()
    write_readme()
    write_index()
    write_site()
    print(f"built {len(DATA)} submodules")
