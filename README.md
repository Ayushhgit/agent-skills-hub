# Agent Skills Monorepo

One repository, **697 skill repositories** as git submodules, **54,686 `SKILL.md` files**.
That is **39,111 distinct skills** once per-agent and translated copies are counted once;
13,995 of them come from the 14 mega collections, and 10 of the repos are
link lists or frameworks with no `SKILL.md` of their own.

Researched and curated from GitHub by stars, usefulness and freshness: official packs, the big
frameworks, and a lot of small underrated skills that are easy to miss.

Every repo was checked through the GitHub API: real `SKILL.md` files, not archived, active in 2026.
Star-farmed look-alike repos, archived repos, detection-evasion tools and person-targeting OSINT were left out.

Each skill repo stays a real sub-repository: its own history, its own license, one command to update.
Nothing is copied or relicensed here.

Works with Claude Code, Codex, Cursor, Gemini CLI, Copilot and any agent that reads `SKILL.md`.

- [Search page](https://ayushhgit.github.io/agent-skills-hub/): search every skill by name or description and copy its install command
- [INDEX.md](INDEX.md): every individual skill with a direct link, one page per category
- [data/repos.json](data/repos.json): machine-readable catalog (stars, license, pinned commit, skill paths)

## Quick start

```bash
# 1. Clone the hub only (fast: submodules are just pointers)
git clone https://github.com/Ayushhgit/agent-skills-hub.git skills && cd skills

# 2. Find a skill (works without downloading anything else)
python scripts/skills.py search tdd

# 3. Install it into ~/.claude/skills (downloads only that one sub-repo, shallow)
python scripts/skills.py install superpowers:test-driven-development

# Install into the current project instead (.claude/skills)
python scripts/skills.py install antialgorithm --project

# Install for another agent: --target ~/.codex/skills, ~/.cursor/skills, ...

# Install a hand-picked pack (packs/*.txt), or a spread from a whole category
python scripts/skills.py packs
python scripts/skills.py install --pack design
python scripts/skills.py install --category design --top 10 --dry-run
# a second skill with a name already in the batch goes in <owner>__<name>

# See what the hub installed, update it after a `git pull` of the hub, or remove it
python scripts/skills.py installed
python scripts/skills.py update
python scripts/skills.py remove unslop
```

Fetch whole sub-repos when you want to browse them:

```bash
python scripts/skills.py fetch 03-underrated          # one category
python scripts/skills.py get design                   # same, by short name (04-design, 04, design)
python scripts/skills.py list design                  # what a category holds, before you fetch it
python scripts/skills.py fetch obra/superpowers       # one repo
git submodule update --init --depth 1                 # everything (large: several GB)
```

Update every pointer to the latest upstream commit and rebuild the catalog:

```bash
python scripts/fetch_metadata.py && python scripts/build.py
```

A weekly GitHub Action does this automatically (`.github/workflows/update.yml`).

> **Review before you install.** Skills are instructions plus scripts that your agent will follow and run.
> Read the `SKILL.md` and any bundled scripts first, the same as any code from the internet.
> `NVIDIA/SkillSpector` (in 08-security) can scan skills for malicious patterns.

## Catalog

Stars and skill counts as of the last metadata refresh.

### 01-official: Official

Skills published by the companies behind the tools (Anthropic, OpenAI, Google, Microsoft, Vercel, Cloudflare, Hugging Face, Sentry...).

| Repo | Stars | Skills | License | What it is |
|---|---:|---:|---|---|
| [anthropics/skills](https://github.com/anthropics/skills) | 213.0k | 20 | NOASSERTION | Public repository for Agent Skills |
| [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) | 60.1k | 7 | MIT | Teach your agent to use Obsidian and open formats including Markdown, Bases, JSON Canvas. |
| [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | 50.8k | 58 | Apache-2.0 | Official, Anthropic-managed directory of high quality Claude Code Plugins. |
| [github/awesome-copilot](https://github.com/github/awesome-copilot) | 42.5k | 506 | MIT | Community-contributed instructions, agents, skills, and configurations to help you make the most of GitHub Copilot. |
| [anthropics/financial-services](https://github.com/anthropics/financial-services) | 42.3k | 64 | Apache-2.0 | Anthropic skills and plugins for finance: research, modeling, analysis. |
| [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) | 38.7k | 244 | Apache-2.0 | Open source repository of plugins primarily intended for knowledge workers to use in Claude Cowork |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | 36.5k | 9 | NOASSERTION | Vercel's official collection of agent skills |
| [openai/skills](https://github.com/openai/skills) | 30.9k | 43 | NOASSERTION | Skills Catalog for Codex |
| [google/skills](https://github.com/google/skills) | 27.9k | 244 | Apache-2.0 | Agent Skills for Google products and technologies |
| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 22.0k | 1 | MIT | Agent skills |
| [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | 19.1k | 16 | Apache-2.0 | A library of Agent Skills designed to work with the Stitch MCP server. Each skill follows the Agent Skills open standard, for compatibility… |
| [huggingface/skills](https://github.com/huggingface/skills) | 11.6k | 23 | Apache-2.0 | Give your agents the power of the Hugging Face ecosystem |
| [remotion-dev/skills](https://github.com/remotion-dev/skills) | 10.5k | 14 | NOASSERTION | Agent Skills |
| [dotnet/skills](https://github.com/dotnet/skills) | 6.7k | 98 | MIT | Repository for skills to assist AI coding agents with .NET and C# |
| [expo/skills](https://github.com/expo/skills) | 4.5k | 25 | MIT | A collection of AI agent skills for working with Expo projects and Expo Application Services |
| [cloudflare/skills](https://github.com/cloudflare/skills) | 3.8k | 25 | Apache-2.0 | Skills for teaching agents how to build on Cloudflare. |
| [microsoft/skills](https://github.com/microsoft/skills) | 3.4k | 214 | MIT | Skills, MCP servers, Custom Agents, Agents.md for SDKs to ground Coding Agents |
| [supabase/agent-skills](https://github.com/supabase/agent-skills) | 3.3k | 2 | MIT | Agent Skills to help developers using AI agents with Supabase |
| [anthropics/launch-your-agent](https://github.com/anthropics/launch-your-agent) | 1.8k | 2 | Apache-2.0 | Claude Code skills that take a founder from idea to a live Claude Managed Agent: interview, scope a v0, launch in their own account, grade… |
| [callstackincubator/agent-skills](https://github.com/callstackincubator/agent-skills) | 1.8k | 13 | MIT | A collection of agent-optimized React Native skills for AI coding assistants. |
| [langchain-ai/langchain-skills](https://github.com/langchain-ai/langchain-skills) | 1.4k | 29 | MIT |  |
| [getsentry/skills](https://github.com/getsentry/skills) | 1.3k | 33 | Apache-2.0 | Agent Skills used by the Sentry team for development. |
| [hashicorp/agent-skills](https://github.com/hashicorp/agent-skills) | 963 | 20 | MPL-2.0 | A collection of Agent skills and Claude Code plugins for HashiCorp products. |
| [posit-dev/skills](https://github.com/posit-dev/skills) | 607 | 31 | MIT | A collection of Claude Skills from Posit |

### 02-engineering: Engineering workflows

Methodologies and skill packs that change how an agent plans, codes, reviews, tests and ships.

| Repo | Stars | Skills | License | What it is |
|---|---:|---:|---|---|
| [mattpocock/skills](https://github.com/mattpocock/skills) | 359.2k | 39 | MIT | Skills for Real Engineers. Straight from my .agents directory. |
| [obra/superpowers](https://github.com/obra/superpowers) | 344.9k | 15 | MIT | An agentic skills framework & software development methodology that works. |
| [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | 243.6k | 1 | NOASSERTION | A single CLAUDE.md/skill of Karpathy-style coding rules. |
| [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) | 165.9k | 1 | Apache-2.0 | Turn any codebase, with its docs, SQL schemas, configs, and PDFs, into a queryable knowledge graph. A /graphify skill for Claude Code, Curs… |
| [github/spec-kit](https://github.com/github/spec-kit) | 157.4k | 2 | MIT | 💫 Toolkit to help you get started with SDD or any other process! |
| [garrytan/gstack](https://github.com/garrytan/gstack) | 146.2k | 73 | MIT | Ship agent-written code you can trust: review, QA, a destructive-command guard and PRs that carry their own evidence, for Claude Code and o… |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 127.1k | 26 | MIT | Production-grade engineering skills for AI coding agents. |
| [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec) | 78.0k | 17 | MIT | Spec-driven development (SDD) for AI coding assistants. |
| [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) | 64.9k | 8 | BSD-3-Clause | Chrome DevTools for coding agents |
| [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) | 57.5k | 71 | NOASSERTION | Breakthrough Method for Agile Ai Driven Development |
| [wshobson/agents](https://github.com/wshobson/agents) | 44.2k | 186 | MIT | Marketplace of plugins, agents, skills, and commands for Claude Code, Codex, Cursor, OpenCode, Antigravity, GitHub Copilot, and Pi, written… |
| [openai/codex-plugin-cc](https://github.com/openai/codex-plugin-cc) | 36.3k | 3 | Apache-2.0 | Use Codex from Claude Code to review code or delegate tasks. |
| [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) | 31.7k | 474 | MIT | 410 Claude Code skills & agent skills & plugins (120+ Agents, custom commands, 410+ skills, customizable references, scripts)for Claude Cod… |
| [OthmanAdi/planning-with-files](https://github.com/OthmanAdi/planning-with-files) | 28.8k | 7 | MIT | Planning with Files (PWF) is a Markdown planning skill for AI coding agents. Resume work after a context reset, keep parallel tasks separat… |
| [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin) | 26.6k | 38 | MIT | Official Compound Engineering plugin for Claude Code, Codex, Cursor, and more |
| [muratcankoylan/Agent-Skills-for-Context-Engineering](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering) | 18.6k | 30 | MIT | A comprehensive collection of Agent Skills for context engineering, multi-agent architectures, and production agent systems. Use when build… |
| [max-sixty/worktrunk](https://github.com/max-sixty/worktrunk) | 13.2k | 5 | Apache-2.0 | Worktrunk is a CLI for Git worktree management, designed for parallel AI agent workflows |
| [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills) | 12.8k | 71 | MIT | 71 Specialized Skills for Full-Stack Developers. Transform Claude Code into your expert pair programmer. |
| [tech-leads-club/agent-skills](https://github.com/tech-leads-club/agent-skills) | 7.3k | 97 | NOASSERTION | The secure, validated skill registry for professional AI coding agents. Extend Antigravity, Claude Code, Cursor, Copilot and more with abso… |
| [czlonkowski/n8n-skills](https://github.com/czlonkowski/n8n-skills) | 6.9k | 15 | MIT | n8n skillset for Claude Code to build flawless n8n workflows |
| [twostraws/SwiftUI-Agent-Skill](https://github.com/twostraws/SwiftUI-Agent-Skill) | 6.8k | 1 | MIT | SwiftUI agent skill for Claude Code, Codex, and other AI tools. |
| [antfu/skills](https://github.com/antfu/skills) | 6.2k | 18 | MIT | Anthony Fu's curated collection of agent skills. |
| [nyldn/claude-octopus](https://github.com/nyldn/claude-octopus) | 4.6k | 64 | MIT | Run multiple AI models against the same research, design, or coding task. Surface disagreements before you ship. |
| [Dimillian/Skills](https://github.com/Dimillian/Skills) | 4.1k | 16 | MIT | My Codex Skills |
| [gemini-cli-extensions/conductor](https://github.com/gemini-cli-extensions/conductor) | 3.9k | 6 | Apache-2.0 | A plugin for AI coding agents (Antigravity, Claude Code) enabling Spec-Driven Development to specify, plan, and implement software features. |
| [gotalab/cc-sdd](https://github.com/gotalab/cc-sdd) | 3.8k | 18 | MIT | Turn approved specs into long-running autonomous implementation. A minimal, adaptable SDD harness with Agent Skills for Claude Code, Codex,… |
| [ciembor/agent-rules-books](https://github.com/ciembor/agent-rules-books) | 3.6k | 14 | MIT | AGENTS.md rules / skills for AI coding agents: Codex, Cursor & Claude Code. Inspired by Clean Code, Refactoring, DDD, Clean Architecture an… |
| [addyosmani/web-quality-skills](https://github.com/addyosmani/web-quality-skills) | 3.4k | 6 | MIT | Agent Skills for optimizing web quality based on Lighthouse and Core Web Vitals. |
| [mitsuhiko/agent-stuff](https://github.com/mitsuhiko/agent-stuff) | 3.3k | 18 | Apache-2.0 | These are commands I use with agents, mostly Claude |
| [softaworks/agent-toolkit](https://github.com/softaworks/agent-toolkit) | 2.8k | 43 | MIT | A curated collection of skills for AI coding agents. Skills are packaged instructions and scripts that extend agent capabilities across dev… |
| [nizos/tdd-guard](https://github.com/nizos/tdd-guard) | 2.4k | 1 | MIT | Automated TDD enforcement for Claude Code |
| [mrgoonie/claudekit-skills](https://github.com/mrgoonie/claudekit-skills) | 2.3k | 45 | NOASSERTION | All powerful skills of ClaudeKit.cc! |
| [oil-oil/beautify-github-readme](https://github.com/oil-oil/beautify-github-readme) | 2.1k | 1 | MIT | README design skill for Claude Code & Codex. 帮你把 GitHub README 做得好看又好懂。 |
| [Trystan-SA/product-engineer-skills](https://github.com/Trystan-SA/product-engineer-skills) | 2.1k | 15 | MIT | Agent skills for product engineers: count the clicks on your happy path, test flows against a UX budget, plan adoption, instrument analytic… |
| [mcollina/skills](https://github.com/mcollina/skills) | 2.0k | 11 | MIT | My own collection of skills for modern Node.js development |
| [NeoLabHQ/context-engineering-kit](https://github.com/NeoLabHQ/context-engineering-kit) | 1.9k | 68 | GPL-3.0 | Hand-crafted Claude Code Skills focused on improving agent results quality. Compatible with OpenCode, Cursor, Antigravity, Gemini CLI, and… |
| [codeaholicguy/ai-devkit](https://github.com/codeaholicguy/ai-devkit) | 1.7k | 31 | Apache-2.0 | The control plane for AI coding agents. |
| [michaelshimeles/rstack](https://github.com/michaelshimeles/rstack) | 1.7k | 7 | NOASSERTION | Agent skills and an AGENTS.md workflow template — isolate in worktrees, build to a service layer, prove with evidence, ship with before/aft… |
| [daymade/claude-code-skills](https://github.com/daymade/claude-code-skills) | 1.6k | 133 | MIT | Professional Claude Code skills marketplace featuring production-ready skills for enhanced development workflows. |
| [skills-directory/skill-codex](https://github.com/skills-directory/skill-codex) | 1.5k | 1 | MIT | A claude code skill to delegate prompts to codex |
| [conorluddy/ios-simulator-skill](https://github.com/conorluddy/ios-simulator-skill) | 1.4k | 1 | MIT | XCode CLI & Simulator Skill. Progressive disclosure of output. Minimises context & token use. Lets AI agents build, run sim & drive iOS app… |
| [dgreenheck/webgpu-claude-skill](https://github.com/dgreenheck/webgpu-claude-skill) | 1.3k | 1 | NOASSERTION | A Claude skill for developing WebGPU applications with Three.js |
| [Aaronontheweb/dotnet-skills](https://github.com/Aaronontheweb/dotnet-skills) | 1.3k | 41 | MIT | Claude Code skills and sub-agents for .NET Developers |
| [CharlesWiltgen/Axiom](https://github.com/CharlesWiltgen/Axiom) | 1.3k | 71 | MIT | Battle-tested Claude Code skills for modern xOS (iOS, iPadOS, watchOS, tvOS) development |
| [jezweb/claude-skills](https://github.com/jezweb/claude-skills) | 1.2k | 63 | MIT | Skills for Claude Code CLI such as full stack dev Cloudflare, React, Tailwind v4, and AI integrations. |
| [rshankras/claude-code-apple-skills](https://github.com/rshankras/claude-code-apple-skills) | 972 | 184 | MIT | Claude Code skills for Apple platform development (iOS, macOS, iPadOS) — product validation, code generation, App Store optimization, and m… |
| [ast-grep/agent-skill](https://github.com/ast-grep/agent-skill) | 923 | 2 | NOASSERTION |  |
| [kingbootoshi/cartographer](https://github.com/kingbootoshi/cartographer) | 869 | 1 | NOASSERTION | Claude Code plugin that maps and documents codebases of any size using parallel AI subagents |
| [citypaul/.dotfiles](https://github.com/citypaul/.dotfiles) | 778 | 52 | NOASSERTION | My dotfiles |
| [shinpr/claude-code-workflows](https://github.com/shinpr/claude-code-workflows) | 729 | 27 | MIT | Development workflows for Claude Code that keep broad exploration focused on the outcome you approved. |
| [mhattingpete/claude-skills-marketplace](https://github.com/mhattingpete/claude-skills-marketplace) | 707 | 18 | Apache-2.0 | Claude Code Skills for software engineering workflows - Git automation, testing, and code review |
| [ramziddin/solid-skills](https://github.com/ramziddin/solid-skills) | 658 | 1 | NOASSERTION | AI agent skill for writing senior-engineer quality code through SOLID principles, TDD, and clean architecture |
| [nWave-ai/nWave](https://github.com/nWave-ai/nWave) | 645 | 187 | MIT | AI agents that guide you from idea to working code, with you in control at every step. |
| [levnikolaevich/claude-code-skills](https://github.com/levnikolaevich/claude-code-skills) | 601 | 41 | MIT | Standalone skills for Claude Code and Codex to plan features, implement fixes, review code, verify deployments and investigate incidents. |
| [juxt/allium](https://github.com/juxt/allium) | 557 | 7 | MIT | The specification language that talks back |
| [Community-Access/accessibility-agents](https://github.com/Community-Access/accessibility-agents) | 483 | 113 | MIT | WCAG 2.2 AA accessibility review for AI coding tools: Agent Skills, an edit gate and accessibility scanners for Claude Code, GitHub Copilot… |
| [boshu2/agentops](https://github.com/boshu2/agentops) | 469 | 33 | Apache-2.0 | DevOps discipline for AI coding agents: shape the work, track it as a graph, and get each change judged by a context that didn't write it. |
| [currents-dev/playwright-best-practices-skill](https://github.com/currents-dev/playwright-best-practices-skill) | 466 | 1 | MIT | AI Skill for Playwright Best Practices—made by Currents.dev |
| [Klerith/fernando-skills](https://github.com/Klerith/fernando-skills) | 466 | 2 | MIT | Spec-driven development skills for Claude Code, Cursor, Codex, and Antigravity. By Fernando Herrera. |
| [greptileai/skills](https://github.com/greptileai/skills) | 456 | 5 | MIT | Agent skill for checking PR review comments, status checks, and description completeness |
| [obra/superpowers-lab](https://github.com/obra/superpowers-lab) | 445 | 4 | MIT | Experimental skills for Claude Code Superpowers - new techniques and tools |
| [testdino-hq/playwright-skill](https://github.com/testdino-hq/playwright-skill) | 443 | 8 | MIT | TestDino Playwright Skill: AI-powered guides for Playwright best practices, made by testdino.com. |
| [athola/night-market-flow](https://github.com/athola/night-market-flow) | 363 | 222 | MIT | 23 workflow plugins: TDD enforcement hooks, git/PR workflows, spec-driven development, code review, documentation and AI-slop detection, pr… |
| [mohitmishra786/low-level-dev-skills](https://github.com/mohitmishra786/low-level-dev-skills) | 336 | 150 | MIT | A curated suite of AI agent skills for systems and low-level programming with C/C++, Rust, and Zig toolchains, covering compilers, debugger… |
| [antithesishq/antithesis-skills](https://github.com/antithesishq/antithesis-skills) | 332 | 4 | Apache-2.0 | AI Skills for Antithesis Users |
| [astral-sh/agent-plugins](https://github.com/astral-sh/agent-plugins) | 330 | 3 | Apache-2.0 |  |
| [coderabbitai/skills](https://github.com/coderabbitai/skills) | 274 | 6 | MIT |  |
| [ArabelaTso/Skills-4-SE](https://github.com/ArabelaTso/Skills-4-SE) | 266 | 188 | Apache-2.0 | A curated list of 180+ useful Claude Skills for Software Engineering and resources for customizing AI for SE workflows. |
| [pproenca/dot-skills](https://github.com/pproenca/dot-skills) | 237 | 209 | MIT | A collection of AI agent skills following the Agent Skills open format |
| [ertugrul-dmr/clean-code-skills](https://github.com/ertugrul-dmr/clean-code-skills) | 233 | 8 | MIT |  |
| [rshdhere/commit-skill](https://github.com/rshdhere/commit-skill) | 214 | 2 | MIT | A commit-message skill for coding agents and a cross-platform CLI for your terminal. Turn Git diffs into Conventional Commits that explain… |
| [proyecto26/system-design-skills](https://github.com/proyecto26/system-design-skills) | 179 | 22 | MIT | A divide-and-conquer wiki of system-design skills for Claude Code — reason about scalable systems, don't memorize architectures. |
| [mfranzon/tdd](https://github.com/mfranzon/tdd) | 143 | 1 | NOASSERTION | tdd skill for coding agents |
| [AccessLint/skills](https://github.com/AccessLint/skills) | 133 | 7 | NOASSERTION |  |
| [nathankim0/clean-architecture-skills](https://github.com/nathankim0/clean-architecture-skills) | 125 | 2 | MIT | Clean Architecture and Kent Beck refactoring skills for Claude Code and OpenAI Codex: code review, architecture design, SOLID, and simple d… |
| [existential-birds/beagle](https://github.com/existential-birds/beagle) | 93 | 86 | Apache-2.0 | framework-aware skills for code review, documentation, test-plan generation, AI-writing detection, architectural analysis, and git workflow… |
| [skillrecordings/adr-skill](https://github.com/skillrecordings/adr-skill) | 93 | 1 | NOASSERTION |  |
| [mkanat/skills](https://github.com/mkanat/skills) | 73 | 1 | CC0-1.0 | Code-quality skills by Max Kanat-Alexander. |
| [mgifford/accessibility-skills](https://github.com/mgifford/accessibility-skills) | 71 | 34 | AGPL-3.0 | A collection of Claude Skill to mirror https://mgifford.github.io/ACCESSIBILITY.md |
| [lufox-digital/git-workflow-skill](https://github.com/lufox-digital/git-workflow-skill) | 66 | 1 | NOASSERTION | Agent Skill for Git workflow best practices - branching, commits, PR workflows \| Claude Code compatible |
| [qodo-ai/qodo-skills](https://github.com/qodo-ai/qodo-skills) | 63 | 10 | MIT |  |
| [l-mb/python-refactoring-skills](https://github.com/l-mb/python-refactoring-skills) | 60 | 8 | MIT | Python refactoring "skills" for Claude Code and others |
| [nrwl/nx-ai-agents-config](https://github.com/nrwl/nx-ai-agents-config) | 32 | 13 | MIT |  |

### 03-underrated: Underrated and new

Small, sharp, newer skills that do one thing well. Several have under 3k stars and are easy to miss.

| Repo | Stars | Skills | License | What it is |
|---|---:|---:|---|---|
| [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | 129.2k | 22 | Apache-2.0 | why use many token when few token do trick. Skill + local proxy for coding agents: shorter answers, smaller tool output, every original rec… |
| [virgiliojr94/book-to-skill](https://github.com/virgiliojr94/book-to-skill) | 41.2k | 2 | MIT | Turn books and documents into structured, on-demand Agent Skills — ready to study, reference, and apply knowledge across AI agents. |
| [nidhinjs/prompt-master](https://github.com/nidhinjs/prompt-master) | 17.5k | 1 | MIT | A Claude skill that writes the accurate prompts for any AI tool. Zero tokens or credits wasted. Full context and memory retention |
| [RinDig/icm-architect](https://github.com/RinDig/icm-architect) | 16.0k | 1 | MIT | Agent skill: design any process, idea, or problem into an ICM workspace (folder structure as agent architecture), or restructure an existin… |
| [danyuchn/asd-ste100-skill](https://github.com/danyuchn/asd-ste100-skill) | 7.7k | 1 | MIT | ASD-STE100 Simplified Technical English rules, repurposed as a Claude Code skill for rewriting ambiguous agent-facing English. |
| [QingYunA/answer-me-with-html](https://github.com/QingYunA/answer-me-with-html) | 7.2k | 1 | MIT | Answer me with HTML — an agent skill that answers hard questions with a one-page HTML you can actually read. 让 AI Agent 用一页 HTML 回答复杂问题。 |
| [Q00/ouroboros](https://github.com/Q00/ouroboros) | 6.5k | 27 | MIT | Interview-gated spec ("Seed") generation and self-improving agent loop. |
| [aiwithremy/claude-skills-llm-council](https://github.com/aiwithremy/claude-skills-llm-council) | 3.8k | 1 | NOASSERTION | LLM Council — a Claude Code skill that runs your decisions through 5 AI advisors with peer review |
| [Kiterlin/anti-defensive-writing](https://github.com/Kiterlin/anti-defensive-writing) | 2.8k | 1 | MIT | Codex skill for removing defensive writing and strengthening prose. |
| [EricJujianZou/rederive](https://github.com/EricJujianZou/rederive) | 2.8k | 1 | MIT | Explain code that AI wrote for you, in an interview or at work. An open source Claude Code skill that asks how you would build each part of… |
| [RobMitt/grill-me-skill](https://github.com/RobMitt/grill-me-skill) | 2.7k | 1 | NOASSERTION | Claude Code / Cowork skill: interview the user relentlessly until reaching shared understanding |
| [DrCatHicks/learning-opportunities](https://github.com/DrCatHicks/learning-opportunities) | 2.7k | 2 | CC-BY-4.0 | A Claude or Codex skill for deliberate skill development during AI-assisted coding |
| [mankidev/antialgorithm](https://github.com/mankidev/antialgorithm) | 2.6k | 1 | MIT | Anti-algorithm skill: steers the model off its first, most average pick. |
| [DreambigOu/ELI5](https://github.com/DreambigOu/ELI5) | 2.4k | 1 | MIT | ELI5 — A Claude Code skill that explains anything to anyone: kids, managers, engineers, parents. Adapts tone, vocabulary, and analogies to… |
| [Jakeschincariol/arena-skill](https://github.com/Jakeschincariol/arena-skill) | 1.8k | 1 | MIT | When Claude keeps giving you bad answers, make 100 versions of it fight to the death. Same task, 100 different strategies, a bracket, one a… |
| [AhmadHassan-BTed/MyAgentIsSchizophrenic](https://github.com/AhmadHassan-BTed/MyAgentIsSchizophrenic) | 1.4k | 1 | MIT | Therapy for AI agents that forget your rules, invent functions and fake 'all tests pass'. A Claude Code skill built on how clinicians treat… |
| [mohi-devhub/antivibe](https://github.com/mohi-devhub/antivibe) | 1.1k | 1 | MIT | Learn what AI writes, not just accept it. A Claude Code skill that turns AI-generated code into educational deep dives. |
| [Kulaxyz/self-learning-skills](https://github.com/Kulaxyz/self-learning-skills) | 929 | 1 | MIT | A self-improving skill for AI coding agents (Claude Code, Cursor, AGENTS.md): recognize a hard-won golden path in a session and harvest it… |
| [karthikrshet/seed-skill](https://github.com/karthikrshet/seed-skill) | 13 | 13 | MIT | Seed skill: idea to funded startup (research, sizing, model, deck, SAFE math, YC review). |

### 04-design: Design and frontend

Taste, UI/UX, anti-slop interfaces and design systems.

| Repo | Stars | Skills | License | What it is |
|---|---:|---:|---|---|
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 174.5k | 7 | MIT | An AI skill that provides design intelligence for building professional UI/UX across multiple platforms. |
| [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) | 147.7k | 0 | MIT | DESIGN.md files extracted from popular brand design systems: drop one in and the agent matches that look. |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | 134.5k | 17 | MIT | Agent skills that give coding agents taste: art direction, reference images and a browser check instead of generic AI pages |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | 132.0k | 2 | Apache-2.0 | The design vocabulary for your coding agent. Steer with polish and bolder, review with critique and audit, catch AI slop before it ships. |
| [nexu-io/open-design](https://github.com/nexu-io/open-design) | 113.8k | 419 | Apache-2.0 | The 1st Collaborative AI Design Agent Workspace. Local-first and open source. Create motion, prototypes, websites, apps, dashboards, presen… |
| [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master) | 87.4k | 1 | MIT | AI turns documents or topics into real, native PowerPoint decks—with native shapes, transitions and animations, data-backed charts and tabl… |
| [slidevjs/slidev](https://github.com/slidevjs/slidev) | 50.0k | 1 | MIT | Presentation Slides for Developers |
| [freestylefly/awesome-gpt-image-2](https://github.com/freestylefly/awesome-gpt-image-2) | 37.0k | 1 | MIT | Prompt as Code \| GPT Image 2 / 2.5 提示词与案例库，530+ 个案例、20+ 套工业级模板与可复用 Skills，新增 2.5 同提示词对比专区，附完整提示词与生成记录，持续更新。 |
| [zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides) | 35.2k | 1 | MIT | Create beautiful slides on the web using a coding agent's frontend skills |
| [heydamir/unslop](https://github.com/heydamir/unslop) | 34.7k | 1 | CC-BY-4.0 | A Claude skill that turns vibecoded, AI-looking UI into a designed interface |
| [alchaincyf/huashu-design](https://github.com/alchaincyf/huashu-design) | 33.0k | 1 | MIT | Huashu Design 3.4 · 在 agent 里打一句话，拿回能交付的设计：网页 / App 原型 / App Store 宣传图 / 小红书图文 / 可编辑 PPTX / 动画 / 信息图 · 六个候选挑三个方向 · 92 种带样张的风格库 · 该是图的地方放真图… |
| [google-labs-code/design.md](https://github.com/google-labs-code/design.md) | 30.3k | 4 | Apache-2.0 | A format specification for describing a visual identity to coding agents. DESIGN.md gives agents a persistent, structured understanding of… |
| [earthtojake/text-to-cad](https://github.com/earthtojake/text-to-cad) | 29.5k | 9 | MIT | Design physical products with AI |
| [ConardLi/garden-skills](https://github.com/ConardLi/garden-skills) | 17.2k | 8 | MIT | ConardLi's open-source Skills collection, featuring web design, knowledge retrieval, image generation, and more. |
| [Anionex/banana-slides](https://github.com/Anionex/banana-slides) | 16.3k | 1 | AGPL-3.0 | 一站式原生AI PPT生成应用，几分钟内生成一套幻灯片; 支持上传任意模板图片，上传任意素材&智能解析，一句话/大纲/页面描述自动生成PPT，口头修改指定区域、一键导出可编辑ppt、视频等 - An AI-native slides generator based on nan… |
| [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | 14.7k | 17 | MIT | A collection of agent skills that help you build great interfaces. |
| [MengTo/Skills](https://github.com/MengTo/Skills) | 14.5k | 310 | MIT | Agent skills for designers and builders using Codex, Claude, Cursor, and other AI coding agents. At DesignCode, I teach courses on using AI… |
| [yizhiyanhua-ai/fireworks-tech-graph](https://github.com/yizhiyanhua-ai/fireworks-tech-graph) | 12.3k | 1 | MIT | Generate production-quality SVG+PNG technical diagrams from natural language. 7 styles, UML support, and AI/Agent workflow patterns. |
| [chuspeeism/dashi-ppt-skill](https://github.com/chuspeeism/dashi-ppt-skill) | 12.1k | 1 | AGPL-3.0 | An AI-agent skill that generates browser-editable presentations from multiple visual themes, exportable to HTML, PDF, and PPTX. |
| [kaankiziltug/logo-design-skill](https://github.com/kaankiziltug/logo-design-skill) | 10.2k | 1 | MIT | A comprehensive logo-design skill for Claude, Gemini CLI, Codex and other AI agents: principles, process, SVG craft, testing tools and a 1,… |
| [lewislulu/html-ppt-skill](https://github.com/lewislulu/html-ppt-skill) | 9.6k | 1 | MIT | HTML PPT Studio — AgentSkill with 24 themes, 31 layouts, 20+ animations for building professional HTML presentations |
| [ningzimu/codex-ppt-skill](https://github.com/ningzimu/codex-ppt-skill) | 8.7k | 1 | MIT | GPT-Image-2 PPT Generator Skill for Creating Image-Based PowerPoint Presentations in Codex and Other Skill-Compatible Agents |
| [op7418/guizang-social-card-skill](https://github.com/op7418/guizang-social-card-skill) | 8.7k | 1 | AGPL-3.0 | 🪧 Claude Code / Codex skill — generate Xiaohongshu carousels & WeChat 21:9+1:1 cover pairs. Editorial × Swiss visual systems, 28 layouts, 1… |
| [larashero3-dotcom/lieflat-charts](https://github.com/larashero3-dotcom/lieflat-charts) | 7.3k | 1 | NOASSERTION | Data visualization Skill for AI Agents, turning data into polished, interactive HTML charts. 面向 AI Agents 的数据可视化 Skill，将数据快速生成精致、可交互的 HTML… |
| [s1dashu/ip-as-logo-skill](https://github.com/s1dashu/ip-as-logo-skill) | 7.1k | 1 | MIT | A compact Agent Skill for highly simplified, rounded, subtly neo-skeuomorphic IP mascot logos. |
| [nateherkai/scroll-craft](https://github.com/nateherkai/scroll-craft) | 6.8k | 1 | MIT | An agent skill for building premium, immersive, scroll-driven websites. Works with Codex, Claude Code, and other coding agents. Also availa… |
| [wuyoscar/GPT-Image2-Skill](https://github.com/wuyoscar/GPT-Image2-Skill) | 6.4k | 2 | MIT | GPT Image 2/2.5/2.6 prompt gallery, image prompt library, agentic skill, and CLI for OpenAI image generation/editing |
| [scenario-labs/skills](https://github.com/scenario-labs/skills) | 6.2k | 249 | MIT | Get production-ready images, video, audio, and 3D from any AI agent: skills that pick the right model, price before spending, and keep char… |
| [coleam00/excalidraw-diagram-skill](https://github.com/coleam00/excalidraw-diagram-skill) | 5.5k | 1 | NOASSERTION | Skill to give Claude Code (and any coding agent) the ability to generate beautiful and practical Excalidraw diagrams. |
| [icip-cas/PPTAgent](https://github.com/icip-cas/PPTAgent) | 5.4k | 1 | MIT | An Agentic Framework for Reflective PowerPoint Generation |
| [VoltAgent/awesome-claude-design](https://github.com/VoltAgent/awesome-claude-design) | 5.0k | 0 | MIT | 68 DESIGN.md design-system inspirations for Claude Design and coding agents. |
| [oil-oil/oil-ui](https://github.com/oil-oil/oil-ui) | 4.9k | 3 | MIT | UI design skill for Claude Code, Codex and other AI agents: explore distinct directions, compare them side by side, refine against real scr… |
| [bergside/awesome-design-skills](https://github.com/bergside/awesome-design-skills) | 4.2k | 67 | MIT | List of 67 awesome DESIGN.md and SKILL.md design skill files for agentic tools like Claude Design, Google Stitch, Codex, Cursor, and other… |
| [ibelick/skills](https://github.com/ibelick/skills) | 3.9k | 16 | MIT | Making things with agents. |
| [Owl-Listener/designer-skills](https://github.com/Owl-Listener/designer-skills) | 3.8k | 111 | MIT | Designer Skills Collection: agentic skills, commands, and plugins for design — from research to systems, UI, interaction, and delivery. |
| [ningzimu/image-to-editable-ppt-skill](https://github.com/ningzimu/image-to-editable-ppt-skill) | 3.8k | 1 | MIT | Codex skill for converting slide images, PDFs, and image-based PPTX files into editable PowerPoint decks. |
| [plugin87/ux-ui-agent-skills](https://github.com/plugin87/ux-ui-agent-skills) | 3.4k | 27 | MIT | Design-system skills for Claude Code, Codex, Cursor, Copilot and Gemini CLI: DTCG tokens, WCAG 2.2 AA to AAA, 2,144 design systems, 26 skil… |
| [dominikmartn/nothing-design-skill](https://github.com/dominikmartn/nothing-design-skill) | 3.0k | 1 | MIT | A Claude Code skill for generating UI in the Nothing design language. Monochrome, typographic, industrial. |
| [VaneAi888/vane-gpt-image-skills](https://github.com/VaneAi888/vane-gpt-image-skills) | 2.9k | 7 | MIT | GPT Image 2.6 好玩又能用的开源玩法合集，持续更新 |
| [figma/mcp-server-guide](https://github.com/figma/mcp-server-guide) | 2.7k | 20 | NOASSERTION | A guide on how to use the Figma MCP server |
| [GordenSun/GordenSuperPPTSkills](https://github.com/GordenSun/GordenSuperPPTSkills) | 2.4k | 3 | NOASSERTION | AI PPT赛道终结者，史上最最最强 PPT Skill！！！ 使用GPT生成豪华的图片格式PPT，然后转换为完全可编辑的PPTX文件。 |
| [ReScienceLab/opc-skills](https://github.com/ReScienceLab/opc-skills) | 2.0k | 12 | Apache-2.0 | Agent Skills for Solopreneurs |
| [Gabberflast/academic-pptx-skill](https://github.com/Gabberflast/academic-pptx-skill) | 2.0k | 1 | MIT | A Claude Skill for creating academic presentations (conference talks, seminar slides, thesis defenses, grant briefings). Enforces action ti… |
| [carnot-tech/jinba-consulting-pptx-skill](https://github.com/carnot-tech/jinba-consulting-pptx-skill) | 1.7k | 1 | NOASSERTION | AIにまじなPPTXを作らせる Claude Code / Codex スキル |
| [abdiraimov-otabek/dashboard-design-skill](https://github.com/abdiraimov-otabek/dashboard-design-skill) | 1.7k | 1 | MIT | A Claude Code skill for clean, honest dashboard UI: KPI tiles, charts, date pickers, ranked lists, states, layouts and a screenshot QA pass… |
| [imxv/Pretty-mermaid-skills](https://github.com/imxv/Pretty-mermaid-skills) | 1.6k | 1 | MIT | AI Agent Skill to generate and render beautiful Mermaid diagrams as SVG or terminal ASCII — 15 themes, 6 diagram types, batch CLI, no brows… |
| [freshtechbro/claudedesignskills](https://github.com/freshtechbro/claudedesignskills) | 1.6k | 23 | MIT | A comprehensive collection of Claude Code skills for modern web development, specializing in 3D graphics, animation, and interactive web ex… |
| [JuneYaooo/gpt-image2-ppt-skills](https://github.com/JuneYaooo/gpt-image2-ppt-skills) | 1.6k | 1 | Apache-2.0 | Clone any .pptx into your own deck — OpenAI gpt-image-2 mimics the layout, you supply the content. 10 bundled styles. \| 把任何 .pptx 模板"抄"成你的… |
| [adithya-s-k/manim_skill](https://github.com/adithya-s-k/manim_skill) | 1.5k | 3 | MIT | Agent skills for Manim to create 3Blue1Brown style animations. |
| [YouMind-OpenLab/ai-image-prompts-skill](https://github.com/YouMind-OpenLab/ai-image-prompts-skill) | 1.4k | 1 | MIT | AI Image Prompts — 10,000+ curated prompts for any model. Works with Nano Banana Pro, Nano Banana 2, Seedream 5.0, GPT Image 1.5, Midjourne… |
| [AgriciDaniel/banana-claude](https://github.com/AgriciDaniel/banana-claude) | 1.4k | 1 | MIT | AI image generation skill for Claude Code - Creative Director powered by Gemini |
| [rampstackco/claude-skills](https://github.com/rampstackco/claude-skills) | 1.2k | 110 | MIT | Stack-agnostic Claude Skills covering the full website lifecycle: brand, design, content, SEO, dev, ops, growth, and research. Build, ship,… |
| [Jaksenc/icon-design](https://github.com/Jaksenc/icon-design) | 1.2k | 1 | MIT | One icon skill for Claude Code, Codex, and Cursor. Match your app's icons or draw crisp custom sets from scratch. |
| [smixs/visual-skills](https://github.com/smixs/visual-skills) | 1.1k | 2 | CC-BY-4.0 | AI film director skills for agents: cinematic dramaturgy (Murch, blocking, montage) + exact prompt syntax for Seedance 2.5, Kling 3.0 Turbo… |
| [dominikmartn/hue](https://github.com/dominikmartn/hue) | 998 | 1 | MIT | open-source skill that learns any brand and turns it into a complete design system. works on claude code and codex. install once, every UI… |
| [raphaelsalaja/userinterface-wiki](https://github.com/raphaelsalaja/userinterface-wiki) | 982 | 1 | MIT | A Living Manual for Better Interfaces |
| [langchain-ai/design-agent](https://github.com/langchain-ai/design-agent) | 858 | 51 | Apache-2.0 | Open-source design agent: on-brand stills, decks, diagrams, charts and motion graphics from a chat thread, built on Deep Agents. |
| [ItsssssJack/power-design](https://github.com/ItsssssJack/power-design) | 853 | 1 | NOASSERTION | A Claude skill for slides that don't look like AI made them. Brand DNA × 20 codified design principles. |
| [inference-sh/skills](https://github.com/inference-sh/skills) | 851 | 98 | NOASSERTION | inference.sh Agent skills for using our API to give your agents access to hundreds of apps and other agents |
| [bitwize-music-studio/claude-ai-music-skills](https://github.com/bitwize-music-studio/claude-ai-music-skills) | 811 | 63 | CC0-1.0 | Human + AI music production workflow for Suno - skills, templates, and tools |
| [arla6ka/design.how](https://github.com/arla6ka/design.how) | 728 | 85 | MIT | Design systems, skills and visuals for coding agents |
| [kwakseongjae/oh-my-design](https://github.com/kwakseongjae/oh-my-design) | 685 | 50 | MIT | Give your AI coding agent a design system. One command installs 500+ quality-graded company DESIGN.md references + skills into Claude Code,… |
| [elevenlabs/skills](https://github.com/elevenlabs/skills) | 683 | 14 | MIT | Collections of skills for building with ElevenLabs |
| [Railly/tinte](https://github.com/Railly/tinte) | 642 | 3 | MIT | Compile your design system into an Agent Plugin. Extract an identity from any reference, emit SKILL.md + tokens.css, lint what bypasses you… |
| [fatihaydost/brand-identity-skill](https://github.com/fatihaydost/brand-identity-skill) | 639 | 2 | MIT | A Claude Code skill that designs a brand identity as one system: logo, typography and colour palette built together from one brief, measure… |
| [Sleepy-Avacado/FigGenie-paper-diagram-skill](https://github.com/Sleepy-Avacado/FigGenie-paper-diagram-skill) | 614 | 1 | MIT | FigGenie — 无痛画顶会风格论文图. Painless top-conf-style paper figures: get a camera-ready diagram (SVG, PDF, editable PPTX). |
| [antvis/chart-visualization-skills](https://github.com/antvis/chart-visualization-skills) | 561 | 9 | MIT | ⛏️ Turning data into a visual language for better thinking with Skills. |
| [VoltAgent/official-design-md](https://github.com/VoltAgent/official-design-md) | 556 | 0 | MIT | Official DESIGN.md files published by companies themselves. |
| [educlopez/ui-craft](https://github.com/educlopez/ui-craft) | 540 | 30 | MIT | Design engineering system for AI coding agents — ship UI with craft-level quality. Install as an agent skill. |
| [orange2ai/orange-line-illustration](https://github.com/orange2ai/orange-line-illustration) | 470 | 1 | NOASSERTION | 🍊 New Yorker-style minimalist editorial illustration skill for AI agents — one idea, one accent, lots of silence. Free for open-source use;… |
| [arvindrk/extract-design-system](https://github.com/arvindrk/extract-design-system) | 432 | 1 | MIT | Extract design tokens (colors, typography, spacing, border radius, shadows) from any public website. Generates JSON and CSS custom properti… |
| [ryanbbrown/revealjs-skill](https://github.com/ryanbbrown/revealjs-skill) | 431 | 1 | MIT | Coding agent skill for making reveal.js presentations |
| [jakubkrehel/oklch-skill](https://github.com/jakubkrehel/oklch-skill) | 302 | 1 | MIT | An agent skill that helps you work with OKLCH colors. |
| [calesthio/generative-media-skills](https://github.com/calesthio/generative-media-skills) | 300 | 153 | MIT | Research-backed agent skills and tools for premium image, video, audio, voice, and generative media production across AI coding assistants. |
| [shaom/svg-hand-drawn-skill](https://github.com/shaom/svg-hand-drawn-skill) | 273 | 1 | NOASSERTION |  |
| [uxKero/anydesign](https://github.com/uxKero/anydesign) | 272 | 1 | MIT | Claude skill that analyzes images, websites, and Figma files and generates a structured design.md with token system, component inventory, a… |
| [dembrandt/dembrandt-skills](https://github.com/dembrandt/dembrandt-skills) | 270 | 46 | MIT | Senior-level UX and design-system knowledge, packaged so your AI agent applies it automatically. |
| [redongreen/uSpec](https://github.com/redongreen/uSpec) | 252 | 13 | MIT | Generate design system documentation for your UI components, directly from your AI agent. Renders into Figma or a portable .md file. Works… |
| [cuellarfr/design-skills](https://github.com/cuellarfr/design-skills) | 193 | 10 | MIT | UX and design skills for Claude Code — research, critique, accessibility, journey mapping and more. |
| [Leonxlnx/imagegen-skills](https://github.com/Leonxlnx/imagegen-skills) | 184 | 4 | MIT | Design image-generation skills for coding agents: website comps, mobile app screens, brand kits, and image-to-code. |
| [zeke/swiss-design-skill](https://github.com/zeke/swiss-design-skill) | 171 | 1 | MIT | A Swiss International Style design system skill for AI agents |
| [black-forest-labs/skills](https://github.com/black-forest-labs/skills) | 159 | 10 | MIT | Official agent skills from Black Forest Labs for FLUX image and video generation — prompting guides and API integration patterns for Claude… |
| [alima-max/prototype-to-figma-skill](https://github.com/alima-max/prototype-to-figma-skill) | 144 | 1 | MIT | Claude skill: Prototype → Figma. Analyzes a Claude Code prototype, maps components to your Figma design system via search + Code Connect, e… |
| [muthuishere/hand-drawn-diagrams](https://github.com/muthuishere/hand-drawn-diagrams) | 99 | 1 | NOASSERTION | Hand-drawn diagram skill for Claude Code and Codex. Generates monochrome architecture, workflow, and UX blueprint diagrams as PNGs. |
| [fucha1122/minimalist-bw-logo-skill](https://github.com/fucha1122/minimalist-bw-logo-skill) | 69 | 1 | MIT | minimalist-bw-logo |
| [wapsyed/aesthetic-science](https://github.com/wapsyed/aesthetic-science) | 63 | 2 | NOASSERTION | Nature News & Views and Nature Graphics editorial design system, AI Agent Skill (illustrations, 600 DPI Canva .pptx, Python/R charts, 4:5 o… |
| [skthewimp/karthik-data-visualization-skill](https://github.com/skthewimp/karthik-data-visualization-skill) | 54 | 21 | MIT | Public data visualization skill for Codex and Claude |
| [bfollington/terma](https://github.com/bfollington/terma) | 54 | 31 | CC-BY-SA-4.0 | གཏེར་མ |
| [danium/practicaltypography](https://github.com/danium/practicaltypography) | 39 | 1 | MIT | Typography skill for AI agents - audit and produce publication-grade text. Butterick's Practical Typography for your coding agent. |
| [Emily2040/nano-banana-image-skill](https://github.com/Emily2040/nano-banana-image-skill) | 39 | 2 | Apache-2.0 | Production-grade, agent-portable image prompting skill for Nano Banana Pro and Nano Banana 2 in the Gemini image family |

### 16-animation-motion: Animation, motion and 3D

GSAP, Three.js, WebGL shaders, Motion, Remotion, HyperFrames, Awwwards-style scroll effects, motion graphics and video.

| Repo | Stars | Skills | License | What it is |
|---|---:|---:|---|---|
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | 115.5k | 25 | Apache-2.0 | HyperFrames: HTML-based video and motion graphics framework with agent skills. |
| [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | 91.6k | 92 | AGPL-3.0 | Create and edit videos with AI agents. OpenMontage is an open-source video production system that turns plain-language prompts into complet… |
| [emilkowalski/skills](https://github.com/emilkowalski/skills) | 68.9k | 17 | MIT | Emil Kowalski's animation and interface-craft skills (web animation, easing, transitions). |
| [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | 29.6k | 1 | Apache-2.0 | AI video skill for Claude Code & Codex — cinematic, editable product promos with Remotion: 124 shot recipe cards, 150 motion previews, beat… |
| [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | 20.6k | 8 | MIT | Official AI skills for GSAP. These skills teach AI coding agents how to correctly use GSAP (GreenSock Animation Platform), including best p… |
| [doorlessai/stickman-video-director](https://github.com/doorlessai/stickman-video-director) | 15.1k | 1 | MIT | AI Agent Skill (Claude Code, Codex & more): Turn any script into animated stickman videos for faceless YouTube, Shorts & TikTok. 20+ styles… |
| [patch-gg/pixelfx](https://github.com/patch-gg/pixelfx) | 14.4k | 1 | MIT | 244 pixel art effects, every one a small piece of code. Plus a Claude Code skill to make your own. |
| [mromidev/claude-animated-shorts](https://github.com/mromidev/claude-animated-shorts) | 8.0k | 1 | MIT | Free Claude skill: viral animated story shorts (2D characters in a 3D world) with three.js + Remotion |
| [CloudAI-X/threejs-skills](https://github.com/CloudAI-X/threejs-skills) | 5.8k | 18 | MIT |  |
| [elvarofficial/teardown](https://github.com/elvarofficial/teardown) | 5.5k | 1 | MIT | A Claude Code skill that turns any machine into a 3D simulator you can take apart |
| [nexu-io/html-video](https://github.com/nexu-io/html-video) | 5.1k | 14 | Apache-2.0 | Programmatic video for coding agents — HTML to video on your laptop. Turn HTML, CSS & data into real MP4s with pluggable render engines, 21… |
| [aldegad/sprite-gen](https://github.com/aldegad/sprite-gen) | 4.9k | 1 | Apache-2.0 | Generate clean 2D game sprites & animation atlases — component-row pipeline: state rows, alpha cleanup, frame extraction, runtime atlases.… |
| [NiazMorshed2007/reanimate](https://github.com/NiazMorshed2007/reanimate) | 4.4k | 1 | MIT | A Claude Code skill that reverse-engineers any animation frame by frame, then proves the copy moves the same. |
| [Vincentwei1021/anything2explainer](https://github.com/Vincentwei1021/anything2explainer) | 4.3k | 1 | NOASSERTION | Topic in, narrated explainer video out. A Claude Code / Codex skill that turns any topic into a black-canvas motion-graphics explainer vide… |
| [Motionsites-AI/claude-skill](https://github.com/Motionsites-AI/claude-skill) | 4.3k | 4 | NOASSERTION | MotionSites Cinematic Web Builder: make Claude build websites that feel like a movie. 4 free skills, 39 designs with their full prompts. |
| [artemnovitckii/claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills) | 4.3k | 16 | MIT | Sixteen Claude Code skills that make animations for reels, no footage needed: PS2, Sims, Roblox, Anthropic, Vox, low-poly, Minecraft, Kurzg… |
| [nateherkai/herk-edit-kit](https://github.com/nateherkai/herk-edit-kit) | 3.9k | 15 | NOASSERTION | Herk Edit Kit by Nate Herk: edit videos, reels, and YouTube Shorts with Codex or Claude Code. 15 skills, transcript-driven cuts, storytelli… |
| [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills) | 3.8k | 10 | MIT | 56 open-source skills that teach your AI coding agent to make motion graphics, animation & video — kinetic typography, data-viz, explainers… |
| [oil-oil/oil-motion](https://github.com/oil-oil/oil-motion) | 3.4k | 1 | MIT | Web animation skill for Claude Code & Codex. 帮你做跟着滚动和鼠标动的网页动画。 |
| [nolangz/pixel2motion](https://github.com/nolangz/pixel2motion) | 2.8k | 1 | MIT | AI logo animation skill: turn raster logos into smooth SVG animation, animated HTML demos, GIF/video previews, and motion QA evidence. |
| [Tejashmakwana/motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing) | 2.5k | 1 | Apache-2.0 | Looksmaxxing for motion graphics. An agent skill that turns AI slop videos into films that look made by a motion designer. |
| [XiaoyeCodes/code-animation-prompts](https://github.com/XiaoyeCodes/code-animation-prompts) | 2.2k | 1 | NOASSERTION | 341 种代码动画风格提示词、196 张参考静帧与离线挑选器，封装为 Claude Code / Codex Skill，支持一键导入与 HTML 视频渲染。 |
| [scrolltide/ai-studio-skill](https://github.com/scrolltide/ai-studio-skill) | 2.2k | 1 | NOASSERTION | Free Claude skill for websites that move when you scroll: scroll films, layered parallax, self-drawing paths. Built from the real source of… |
| [haidrrrry/claude-remotion-skill](https://github.com/haidrrrry/claude-remotion-skill) | 2.0k | 1 | MIT | Open-source Claude agent skill that teaches Claude Code, Claude Desktop & Claude AI to create and edit professional motion graphics videos… |
| [Barty-Bart/motion-graphics](https://github.com/Barty-Bart/motion-graphics) | 2.0k | 6 | NOASSERTION | Motion-graphics skills for Claude Code and Codex. |
| [JDhruv14/line-art-animation](https://github.com/JDhruv14/line-art-animation) | 1.8k | 1 | MIT | A Claude skill and TypeScript library for animated line-art SVG components: ink figures that walk and react, scenes with a day/night cycle. |
| [kurbaitaev/ghost-editor](https://github.com/kurbaitaev/ghost-editor) | 1.7k | 2 | MIT | ghost-editor is a free, open-source Claude Code video editing skill under the MIT license that also works with Codex. |
| [gokayfem/shader-skills](https://github.com/gokayfem/shader-skills) | 1.6k | 1 | MIT | Shader Skills helps coding agents write, debug and optimize procedural GLSL for Shadertoy and WebGL2. Start with an editable scene, change… |
| [echris6/motion-video-kit](https://github.com/echris6/motion-video-kit) | 1.6k | 1 | MIT | Claude Code skill kit for premium AI-assisted business videos: independent critic loop, motion principles from 28 launch films, quality bar… |
| [fahniazz/shorts-studio-skills](https://github.com/fahniazz/shorts-studio-skills) | 1.2k | 4 | MIT | Agent skills for Claude Code, Codex and Gemini CLI to create vertical shorts with 3D animation, Minecraft stories and word-synced captions… |
| [cclank/lanshu-animated-architecture-diagram](https://github.com/cclank/lanshu-animated-architecture-diagram) | 1.1k | 1 | MIT | Premium hand-drawn animated architecture diagram Codex skill |
| [rossark0/rossark-motion-skill](https://github.com/rossark0/rossark-motion-skill) | 1.1k | 1 | MIT | Turn any SVG into a professional 60 fps animation. A Claude Code skill that brings anything drawn to life: live faces, full-body acting and… |
| [op7418/guizang-product-video-skill](https://github.com/op7418/guizang-product-video-skill) | 1.0k | 1 | AGPL-3.0 | 归藏 product video skill：复用真实产品组件和设计语言，用代码制作软件更新宣传片。包含分镜文案、原创配乐、动作音效与视频渲染，支持 Claude Code 和 Codex。 |
| [AgriciDaniel/claude-shorts](https://github.com/AgriciDaniel/claude-shorts) | 1.0k | 1 | MIT | Interactive longform-to-shortform video creator — Claude Code skill with Remotion-rendered animated captions, AI segment scoring, cursor tr… |
| [howseen-ai/claude-motion-design](https://github.com/howseen-ai/claude-motion-design) | 988 | 1 | MIT | A Claude Code skill to make motion design videos in pure code: HTML + Playwright + ffmpeg. No After Effects, no Remotion license. |
| [AirsupHQ/machine-skill](https://github.com/AirsupHQ/machine-skill) | 954 | 1 | MIT | Describe any machine in one line. Claude builds a photoreal, physics based, interactive simulation of it in one HTML file, plus the film to… |
| [GenielabsOpenSource/spine-animation-ai](https://github.com/GenielabsOpenSource/spine-animation-ai) | 947 | 2 | NOASSERTION | AI-powered Claude skill for Spine 2D skeletal animation — auto-rig, animate, and preview characters |
| [agiwhitelist/auteur](https://github.com/agiwhitelist/auteur) | 944 | 1 | MIT | The Claude Code skill that directs a website like a film. Commit-sheet, generated assets, build, and an executable anti-slop linter that ga… |
| [Orkas-AI/Orkas-VideoStudio](https://github.com/Orkas-AI/Orkas-VideoStudio) | 854 | 15 | MIT | AI video editor for coding agents: Claude Code, Codex or Cursor edits your footage, makes motion graphics, adds narration and captions, and… |
| [dylantarre/animation-principles](https://github.com/dylantarre/animation-principles) | 827 | 144 | MIT | Disney's 12 Animation Principles - Claude Code Skill Marketplace |
| [0xS4N4TG/kinetograph](https://github.com/0xS4N4TG/kinetograph) | 595 | 8 | Apache-2.0 | A blazingly fast programmatic video engine, made for agents. |
| [Kianzzz/xilo-opus-video](https://github.com/Kianzzz/xilo-opus-video) | 506 | 1 | MIT | 用 Claude Opus 5.5 写代码做视频：先给三个方案和预览，确认后逐帧渲染成片 \| Canvas / WebGL / Three.js / Remotion / HyperFrames \| Claude Code Skill |
| [AustinZ21/cinematic-skills](https://github.com/AustinZ21/cinematic-skills) | 496 | 2 | MIT | Agent skills that direct films, not just generate them: camera language, shot planning and a still-to-film pipeline for any AI agent. |
| [mattypark/Motion-graphics-skill](https://github.com/mattypark/Motion-graphics-skill) | 376 | 1 | NOASSERTION | Best Motion graphics and video editing skill for Claude Code, Codex and Cursor. Plan, animate, edit, caption and sound-design complete vide… |
| [remi-kailli/blender-procedural-animation-skill](https://github.com/remi-kailli/blender-procedural-animation-skill) | 283 | 10 | NOASSERTION | Agent skills to direct, animate, review and deliver short 3D films in Blender through Python, with a multi-agent quality pipeline (golden p… |
| [199-biotechnologies/motion-dev-animations-skill](https://github.com/199-biotechnologies/motion-dev-animations-skill) | 257 | 1 | MIT | Claude Code skill for Motion.dev -- 120fps web animations, spring physics, scroll effects, gesture interactions |
| [buildwithhanif/claude-animation-skill](https://github.com/buildwithhanif/claude-animation-skill) | 240 | 1 | MIT | Hand-drawn 2D animation written as code: detail bible, a detailed ant rig, brush/watercolour pen, frame-matched recreation loop, synthesise… |
| [Liamrjohnston/remotion-motion-graphics-skill](https://github.com/Liamrjohnston/remotion-motion-graphics-skill) | 219 | 4 | MIT | Production-ready Remotion motion graphics skills for AI video workflows |
| [camilleroux/genart-skill](https://github.com/camilleroux/genart-skill) | 206 | 1 | MIT | Generative art skill for Claude Code — deterministic, hash-seeded, onchain-ready |
| [Hype-yolo/claude-motion-skill](https://github.com/Hype-yolo/claude-motion-skill) | 170 | 2 | MIT | Source-assisted animation Skill: 47 open-source cases, editable scenes and MP4 export. Public beta. |
| [iart-ai/web-animation-skills](https://github.com/iart-ai/web-animation-skills) | 155 | 9 | MIT | Web animation skills for Claude Code — GSAP, SVG, Lottie, micro-interactions, page transitions, and 60fps performance, installed straight i… |

### 05-browser-testing: Browser and testing

Let the agent drive a real browser, run Playwright and check its own work.

| Repo | Stars | Skills | License | What it is |
|---|---:|---:|---|---|
| [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser) | 57.0k | 13 | Apache-2.0 | Browser automation CLI for AI agents |
| [microsoft/playwright-cli](https://github.com/microsoft/playwright-cli) | 16.3k | 2 | Apache-2.0 | CLI for common Playwright actions. Record and generate Playwright code, inspect selectors and take screenshots. |
| [SawyerHood/dev-browser](https://github.com/SawyerHood/dev-browser) | 6.8k | 1 | MIT | A Claude Skill to give your agent the ability to use a web browser |
| [lackeyjb/playwright-skill](https://github.com/lackeyjb/playwright-skill) | 3.4k | 1 | MIT | General-purpose Playwright automation for coding agents |

### 06-docs-diagrams: Docs, diagrams and explainers

Architecture diagrams, draw.io, Excalidraw, HTML explainers and slide decks.

| Repo | Stars | Skills | License | What it is |
|---|---:|---:|---|---|
| [tt-a1i/archify](https://github.com/tt-a1i/archify) | 114.9k | 6 | Apache-2.0 | Turn any idea, plan, or codebase into an interactive diagram or one-page answer: 10 diagram types, Architecture Diagnosis, Story video and… |
| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 33.3k | 1 | MIT | An agent skill for creating detailed, interactive isometric illustrations of real-world machines and complex systems. Generates polished SV… |
| [op7418/guizang-ppt-skill](https://github.com/op7418/guizang-ppt-skill) | 31.8k | 1 | AGPL-3.0 | AI-agent Skill for generating polished HTML slide decks: editorial magazine and Swiss layouts, image prompts, social covers, and a WebGL/lo… |
| [nicobailon/visual-explainer](https://github.com/nicobailon/visual-explainer) | 12.0k | 1 | MIT | Agent skill that generates rich HTML pages or slide decks for diagrams, diff reviews, plan audits, data tables, and project recaps |
| [Agents365-ai/drawio-skill](https://github.com/Agents365-ai/drawio-skill) | 11.5k | 1 | NOASSERTION | Agent skill that turns natural language, code, Terraform/K8s, Docker Compose, CI pipelines, SQL, OpenAPI, AsyncAPI, Protobuf and GraphQL in… |
| [zarazhangrui/codebase-to-course](https://github.com/zarazhangrui/codebase-to-course) | 5.9k | 1 | NOASSERTION | A Claude Code skill that turns any codebase into a beautiful, interactive single-page HTML course for non-technical vibe coders. |
| [axtonliu/axton-obsidian-visual-skills](https://github.com/axtonliu/axton-obsidian-visual-skills) | 3.7k | 3 | MIT | Visual Skills Pack for Obsidian: generate Canvas, Excalidraw, and Mermaid diagrams from text with Claude Code |
| [yctimlin/mcp_excalidraw](https://github.com/yctimlin/mcp_excalidraw) | 2.8k | 1 | MIT | MCP server and Claude Code skill for Excalidraw — programmatic canvas toolkit to create, edit, and export diagrams via AI agents with real-… |

### 07-research-writing: Research and writing

Science, social/web research, paper review and human-sounding prose.

| Repo | Stars | Skills | License | What it is |
|---|---:|---:|---|---|
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | 88.3k | 1 | MIT | The #1 agentic social search engine. AI agent skill that researches any topic across Reddit, X, YouTube, TikTok, HN, Polymarket & 15+ sourc… |
| [blader/humanizer](https://github.com/blader/humanizer) | 85.3k | 1 | MIT | Agent skill that removes signs of AI-generated writing from text |
| [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) | 62.0k | 5 | NOASSERTION | Academic Research Skills for Claude Code: research → write → review → revise → finalize |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 62.0k | 177 | MIT | Turn any AI agent into an AI Scientist. The #1 Agent Skills library for science, used by 250,000+ scientists worldwide. 177 ready-to-use va… |
| [teng-lin/notebooklm-py](https://github.com/teng-lin/notebooklm-py) | 20.7k | 1 | MIT | Unofficial Python API and agentic skill for Google Gemini Notebook. Full programmatic access to Gemini Notebook's features—including capabi… |
| [ScrapeCreators/social-media-research-skills](https://github.com/ScrapeCreators/social-media-research-skills) | 10.3k | 13 | MIT | AI agent skills for social media research. Outlier posts, comment mining, competitor teardowns, ad libraries & trends across TikTok, Instag… |
| [Master-cai/Research-Paper-Writing-Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills) | 9.3k | 1 | MIT | Skill package for ML/CV/NLP paper writing, curated and adapted from Prof. Peng Sida's open notes for Codex, Claude Code, and Gemini. |
| [Oldcircle/geo-sleuth](https://github.com/Oldcircle/geo-sleuth) | 9.1k | 1 | MIT | An agent skill that finds where a photo was taken — OpenStreetMap geometry, elevation skylines, satellite imagery and street view — and sho… |
| [PenglongHuang/chinese-novelist-skill](https://github.com/PenglongHuang/chinese-novelist-skill) | 6.8k | 1 | MIT | 🎭 AI 写小说：从零生成 10-50 章完整中文小说，三层问答 · 创作记忆 · 悬念钩子 · 自动校验，长篇网文连载皆宜｜开源免费，适配主流 agent harness｜🤝 Infistar.cc 赞助 · 注册送 $5｜AI novel writing skill |
| [synthetic-sciences/openscience](https://github.com/synthetic-sciences/openscience) | 4.5k | 375 | Apache-2.0 | The open-source AI workbench for scientific research |
| [FreedomIntelligence/OpenClaw-Medical-Skills](https://github.com/FreedomIntelligence/OpenClaw-Medical-Skills) | 3.2k | 888 | NOASSERTION | The largest open-source medical AI skills library for OpenClaw🦞. |
| [Weizhena/Deep-Research-skills](https://github.com/Weizhena/Deep-Research-skills) | 2.8k | 5 | MIT | Structured deep research skill for Claude Code/Open Code/Codex with human-in-the-loop control |
| [K-Dense-AI/claude-scientific-writer](https://github.com/K-Dense-AI/claude-scientific-writer) | 2.7k | 26 | MIT | A general purpose scientific writer |
| [jtydhr88/screenwriting-skills](https://github.com/jtydhr88/screenwriting-skills) | 2.4k | 27 | MIT | Professional agent skills for screenwriting, television writing and dramaturgy |
| [gulucaptain/Best-Paper-Writing-Skill](https://github.com/gulucaptain/Best-Paper-Writing-Skill) | 2.2k | 1 | NOASSERTION | [Writing] Claude / Codex skill for drafting abstracts, introductions, methods and experiments in the style of CVPR/ICCV/NeurIPS best papers… |
| [PrathamLearnsToCode/paper2code](https://github.com/PrathamLearnsToCode/paper2code) | 1.6k | 1 | MIT | Agent skill to turn any arxiv paper into a working implementation |
| [OpenRaiser/NanoResearch](https://github.com/OpenRaiser/NanoResearch) | 1.3k | 16 | MIT | 🦞+🔬 NanoResearch: The Autonomous AI Research Assistant |
| [Spark-To-Paper-Skills/paperjury](https://github.com/Spark-To-Paper-Skills/paperjury) | 1.3k | 1 | MIT | Pre-submission AI review stress-test for research papers. A Claude Code skill: review, verdict, revise, verify. |
| [199-biotechnologies/claude-deep-research-skill](https://github.com/199-biotechnologies/claude-deep-research-skill) | 1.2k | 1 | NOASSERTION | Enterprise-grade deep research skill for Claude Code with 8-phase pipeline, source credibility scoring, and automated validation. Outperfor… |
| [OpenLAIR/dr-claw](https://github.com/OpenLAIR/dr-claw) | 1.2k | 124 | NOASSERTION | A Super AI Lab with massive AI Doctors as Assistants. Best IDE for Research via AI Power. |
| [ganzhi-black/humanities-thesis-skill](https://github.com/ganzhi-black/humanities-thesis-skill) | 1.1k | 1 | MIT | AI skill for humanities thesis writing — from topic selection to publication. 8 academic databases, 21 review rules, anti-hallucination gua… |
| [WenyuChiou/academic-writing-skills](https://github.com/WenyuChiou/academic-writing-skills) | 870 | 6 | MIT | Evidence-locked academic writing & peer-review skills (EN/繁中/简中) — one-command .docx/.tex manuscript doctor & safe Word Track Changes write… |
| [anthropics/life-sciences](https://github.com/anthropics/life-sciences) | 705 | 5 | NOASSERTION | Repo for the Claude Code Marketplace to use with the Claude for Life Sciences Launch. This will continue to host the marketplace.json long-… |
| [haowjy/creative-writing-skills](https://github.com/haowjy/creative-writing-skills) | 678 | 47 | Apache-2.0 | claude skills focused on creative writing |
| [danjdewhurst/story-skills](https://github.com/danjdewhurst/story-skills) | 599 | 25 | MIT | Agent Skills for end-to-end story writing in markdown, packaged as Codex and Claude Code plugins. |
| [cameronfreer/lean4-skills](https://github.com/cameronfreer/lean4-skills) | 530 | 1 | MIT | Lean 4 theorem proving skill and workflow pack for AI coding agents |
| [fcakyon/labrat](https://github.com/fcakyon/labrat) | 515 | 11 | MIT | PhD Research Skills for AI Agents: paper reproduction, experiment design, paper review, result comparison and more. |
| [lingzhi227/agent-research-skills](https://github.com/lingzhi227/agent-research-skills) | 515 | 31 | NOASSERTION | Skills for Claude Code — deep-research: systematic academic literature review |
| [appautomaton/latex-arxiv-SKILL](https://github.com/appautomaton/latex-arxiv-SKILL) | 512 | 4 | MIT | A highly customizable agentic harness for arXiv-ready ML/AI review papers (and beyond). It drives agentic AI like Codex CLI and Claude Code… |
| [anthropics/healthcare](https://github.com/anthropics/healthcare) | 501 | 11 | NOASSERTION |  |
| [jamditis/claude-skills-journalism](https://github.com/jamditis/claude-skills-journalism) | 495 | 79 | MIT | Claude Code skills for journalism, media, and academia - verification, FOIA, data journalism, academic writing, and more |
| [lllllllama/RigorPilot-Skills](https://github.com/lllllllama/RigorPilot-Skills) | 472 | 11 | MIT | README-first research reproduction skills with bounded execution, auditable evidence, and byte-preserving README annotations. |
| [Aperivue/medsci-skills](https://github.com/Aperivue/medsci-skills) | 455 | 55 | MIT | Agent Skills for medical research: look references up in PubMed, CrossRef and OpenAlex, audit a manuscript against any of 49 reporting guid… |
| [stephenlzc/AI-Powered-Literature-Review-Skills](https://github.com/stephenlzc/AI-Powered-Literature-Review-Skills) | 258 | 1 | MIT | AI驱动的系统性学术文献回顾工具 \| AI-Powered Literature Survey Tool with 8-Phase Workflow & Agent Swarm Architecture |
| [jinzhezenggroup/computational-chemistry-agent-skills](https://github.com/jinzhezenggroup/computational-chemistry-agent-skills) | 214 | 46 | LGPL-3.0 | Agent skills to run computational-chemistry tasks, used in OpenClaw |
| [Gaoyuan-0423/biomedical-paper-reader](https://github.com/Gaoyuan-0423/biomedical-paper-reader) | 155 | 1 | MIT | 生物医学论文精读 Skill 与本地阅读 App：逐图解析、证据评估、研究设计借鉴，支持中文、英文及双语报告。 \| Biomedical paper-reading skill & local app: figure analysis, evidence appraisal,… |
| [leanprover/skills](https://github.com/leanprover/skills) | 103 | 9 | Apache-2.0 | Skills for AIs using the Lean programming language and theorem prover — proofs, toolchain setup, bisection, and more |
| [HeshamFS/materials-simulation-skills](https://github.com/HeshamFS/materials-simulation-skills) | 99 | 24 | Apache-2.0 | Agent Skills for computational materials science: numerical stability, solvers, meshing, convergence, V&V, HPC and simulation workflows. |
| [isaaccorley/geospatial-skills](https://github.com/isaaccorley/geospatial-skills) | 92 | 19 | Apache-2.0 |  |
| [yorkeccak/scientific-skills](https://github.com/yorkeccak/scientific-skills) | 66 | 13 | MIT | Natural language scientific literature search skills with semantic search over PubMed, arXiv, ChEMBL, DrugBank, bioRxiv, medRxiv, clinical… |
| [HiteSit/real-scientist-skills](https://github.com/HiteSit/real-scientist-skills) | 48 | 47 | MIT | Agent skills for scientists: one experiment at a time, each result deciding the next, every step tracked. |

### 08-security: Security

Audits, vulnerability research, skill scanning and reverse engineering. For authorized work only.

| Repo | Stars | Skills | License | What it is |
|---|---:|---:|---|---|
| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 90.8k | 1 | MIT | A coding-agent skill for multi-phase security audits with independently verified, machine-readable findings |
| [zhaoxuya520/reverse-skill](https://github.com/zhaoxuya520/reverse-skill) | 47.0k | 89 | MIT | Reverse Engineering / Authorized Penetration Testing / Security Research Skill Router Pack AI-powered routing + On-demand toolchain bootstr… |
| [elementalsouls/Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) | 41.2k | 88 | MIT | A Claude Code skill bundle for bug hunting and external red-team work - 88 skills, 17 slash commands, 681 disclosed-report patterns curated… |
| [mukul975/Anthropic-Cybersecurity-Skills](https://github.com/mukul975/Anthropic-Cybersecurity-Skills) | 38.3k | 818 | Apache-2.0 | 817 structured cybersecurity skills for AI agents · Mapped to 6 frameworks: MITRE ATT&CK, NIST CSF 2.0, MITRE ATLAS, D3FEND, NIST AI RMF &… |
| [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | 30.9k | 0 | Apache-2.0 | Security scanner for agent skills. Its SKILL.md files are test fixtures, so they are hidden from the installer. |
| [BitterSecurity/Decepticon](https://github.com/BitterSecurity/Decepticon) | 27.2k | 333 | Apache-2.0 | Autonomous Hacking Agent for Red Team |
| [mrexodia/ida-pro-mcp](https://github.com/mrexodia/ida-pro-mcp) | 13.9k | 1 | MIT | AI-powered reverse engineering assistant that bridges IDA Pro with language models through MCP. |
| [SnailSploit/Claude-Red](https://github.com/SnailSploit/Claude-Red) | 13.7k | 79 | MIT | claude-red is a curated library of offensive security skills designed for the Claude skills system. Each skill is a structured SKILL.md fil… |
| [trailofbits/skills](https://github.com/trailofbits/skills) | 9.2k | 100 | CC-BY-SA-4.0 | Trail of Bits skills for security research, vulnerability detection, and audit workflows |
| [SimoneAvogadro/android-reverse-engineering-skill](https://github.com/SimoneAvogadro/android-reverse-engineering-skill) | 9.0k | 4 | Apache-2.0 | Claude Code skill to support Android app's reverse engineering |
| [awarexone/Agentic-Bug-Hunter](https://github.com/awarexone/Agentic-Bug-Hunter) | 6.4k | 25 | MIT | AI-powered bug bounty hunting toolkit that works with or without subscription. |
| [zebbern/claude-code-guide](https://github.com/zebbern/claude-code-guide) | 4.8k | 78 | MIT | Claude Code Guide - Setup, Commands, workflows, agents, skills & tips-n-tricks from beginner to power user! |
| [gadievron/raptor](https://github.com/gadievron/raptor) | 4.2k | 13 | NOASSERTION | Raptor turns Claude Code into a general-purpose AI offensive/defensive security agent. By using Claude.md and creating rules, sub-agents, a… |
| [ljagiello/ctf-skills](https://github.com/ljagiello/ctf-skills) | 3.9k | 12 | MIT | Agent skills for solving CTF challenges - web exploitation, binary pwn, crypto, reverse engineering, forensics, OSINT, and more |
| [snyk/agent-scan](https://github.com/snyk/agent-scan) | 3.4k | 0 | Apache-2.0 | Scans skills and MCP servers for prompt injection and exfiltration. SKILL.md files are test fixtures (hidden). |
| [elementalsouls/Claude-OSINT](https://github.com/elementalsouls/Claude-OSINT) | 3.3k | 10 | MIT | 8 Claude skills · 100+ recon capabilities · 80 secret-regex patterns · 80+ dorks · 9 read-only credential validators · 27 attack-path templ… |
| [cisco-ai-defense/skill-scanner](https://github.com/cisco-ai-defense/skill-scanner) | 2.9k | 0 | NOASSERTION | Skill scanner for prompt injection and malicious patterns. SKILL.md files are test fixtures (hidden). |
| [yaklang/hack-skills](https://github.com/yaklang/hack-skills) | 2.9k | 103 | MIT | Helping AI Agent become an awesome practical hacker! |
| [P4nda0s/reverse-skills](https://github.com/P4nda0s/reverse-skills) | 2.4k | 8 | NOASSERTION | Reverse engineering skills for Claude Code \| 逆向工程 Claude Code Skills 插件 |
| [uphiago/recon-skills](https://github.com/uphiago/recon-skills) | 1.5k | 137 | MIT | Recon & pentest skill pack. CORS, XSS, SQLi, SSRF, RCE, WordPress, MCP, cloud, subdomain takeover, and more. Field-tested. MIT. Full write-… |
| [H-mmer/pentest-agents](https://github.com/H-mmer/pentest-agents) | 1.5k | 89 | NOASSERTION | Bug bounty agent framework for Claude Code, Codex, Gemini, Cursor, Windsurf, Copilot, and OpenClaw — 48 agents, 26 commands, 19 CLI tools,… |
| [pashov/skills](https://github.com/pashov/skills) | 1.4k | 5 | MIT | Pashov Audit Group Skills |
| [BagelHole/DevOps-Security-Agent-Skills](https://github.com/BagelHole/DevOps-Security-Agent-Skills) | 1.3k | 163 | MIT | Agent-ready DevOps, security, infrastructure, and compliance knowledge base with 80+ skills across Kubernetes, Terraform, AWS/Azure/GCP, AI… |
| [Sushegaad/Claude-Skills-Governance-Risk-and-Compliance](https://github.com/Sushegaad/Claude-Skills-Governance-Risk-and-Compliance) | 1.2k | 36 | MIT | Claude Skills for Governance, Risk, & Compliance (GRC): Expert-level compliance guidance for ISO 27001, SOC 2, FedRAMP, GDPR, HIPAA, NIST C… |
| [BrownFineSecurity/iothackbot](https://github.com/BrownFineSecurity/iothackbot) | 906 | 14 | MIT | IoT HackBot: A collection of Claude Skills and custom tooling for hybrid IoT pentesting |
| [transilienceai/communitytools](https://github.com/transilienceai/communitytools) | 662 | 49 | MIT | Open-source Claude Code skills, agents, and slash commands for AI-powered penetration testing, bug bounty hunting, and security research |
| [7onez/cti-expert](https://github.com/7onez/cti-expert) | 637 | 1 | NOASSERTION | CTI Expert — Cyber Threat Intelligence & OSINT analysis skill for Claude Code / Codex. 120+ commands, 57 techniques, 79 typed MCP tools, de… |
| [briiirussell/cybersecurity-skills](https://github.com/briiirussell/cybersecurity-skills) | 588 | 42 | MIT | Cybersecurity skills for AI coding agents (Claude Code, Cursor, Codex) |
| [trailofbits/skills-curated](https://github.com/trailofbits/skills-curated) | 560 | 29 | CC-BY-SA-4.0 | Curated, community-vetted Claude Code plugin marketplace |
| [agamm/claude-code-owasp](https://github.com/agamm/claude-code-owasp) | 540 | 1 | MIT | Claude Code skill for OWASP security best practices (2025-2026). Includes Top 10:2025, ASVS 5.0, Agentic AI security, and 20+ language-spec… |
| [ghostsecurity/skills](https://github.com/ghostsecurity/skills) | 487 | 8 | Apache-2.0 | Ghost Security's collection of AppSec skills for AI coding agents |
| [Gabson0x/bountyforge](https://github.com/Gabson0x/bountyforge) | 480 | 30 | NOASSERTION | all round pentest skill |
| [GRCEngClub/claude-grc-engineering](https://github.com/GRCEngClub/claude-grc-engineering) | 462 | 222 | NOASSERTION | Open-source GRC toolkit from the GRC Engineering Club. Claude Code plugins for evidence collection, SCF crosswalks, multi-framework gap rep… |
| [DragonJAR/Android-Pentesting-Skill](https://github.com/DragonJAR/Android-Pentesting-Skill) | 452 | 1 | Apache-2.0 | Skill de Pentesting para Android |
| [cellebrite-labs/ghidra-rpc](https://github.com/cellebrite-labs/ghidra-rpc) | 410 | 1 | NOASSERTION | A Ghidra agentic reverse engineering skill. |
| [semgrep/skills](https://github.com/semgrep/skills) | 366 | 3 | NOASSERTION | A collection of skills for AI coding agents from Semgrep |
| [tsale/awesome-dfir-skills](https://github.com/tsale/awesome-dfir-skills) | 331 | 9 | Apache-2.0 | A curated collection of DFIR skills and workflows for InfoSec practitioners. |
| [CSS-Electronics/can-bus-reverse-engineering-skills](https://github.com/CSS-Electronics/can-bus-reverse-engineering-skills) | 274 | 5 | MIT | Claude Code skills for reverse-engineering CAN bus signals into DBC files using the CANsub CAN bus interface |
| [AgentSecOps/SecOpsAgentKit](https://github.com/AgentSecOps/SecOpsAgentKit) | 246 | 43 | NOASSERTION | Security operations toolkit for AI coding agents. Give Claude Code 25+ skills to catch vulnerabilities, scan containers, detect secrets, an… |
| [trilwu/secskills](https://github.com/trilwu/secskills) | 236 | 94 | MIT | Transform Claude Code into your personal security engineer |
| [OpenZeppelin/openzeppelin-skills](https://github.com/OpenZeppelin/openzeppelin-skills) | 232 | 12 | AGPL-3.0 | Agent skills for secure smart contract development with OpenZeppelin Contracts libraries |
| [forefy/.context](https://github.com/forefy/.context) | 163 | 43 | MIT | AI Agent Skills, Goals and Dynamic Workflows for Security Auditing, Pentesting and Research |
| [Cyfrin/solskill](https://github.com/Cyfrin/solskill) | 144 | 3 | AGPL-3.0 |  |
| [UnitOneAI/SecuritySkills](https://github.com/UnitOneAI/SecuritySkills) | 142 | 50 | MIT | Open-source security skills for AI coding agents. Grounded in OWASP, NIST, MITRE ATT&CK, CIS. Works with Claude Code, Gemini CLI, Cursor, C… |
| [Archethect/sc-auditor](https://github.com/Archethect/sc-auditor) | 132 | 1 | NOASSERTION | Solidity smart contract auditor leveraging static analysis, Solodit findings and Map, Hunt, Attack strategy |
| [DarkNavySecurity/web3-skills](https://github.com/DarkNavySecurity/web3-skills) | 125 | 3 | MIT | Web3 security skills kit — smart contract auditing, blockchain client analysis, and on-chain exploit investigation. |
| [hardw00t/ai-security-arsenal](https://github.com/hardw00t/ai-security-arsenal) | 111 | 12 | NOASSERTION | A collection of skills, agents, commands, and workflows for security researchers. Compatible with Claude Code, Claude Desktop, OpenCode, an… |
| [hassan-algo/open-sesame](https://github.com/hassan-algo/open-sesame) | 111 | 2 | NOASSERTION | 🔓 An AI web-pentest skill for Claude Code. Point it at a site you're authorized to test — it maps the attack surface, works through the OWA… |
| [kadenzipfel/scv-scan](https://github.com/kadenzipfel/scv-scan) | 110 | 1 | NOASSERTION | A Claude Code skill that scans Solidity codebases for security vulnerabilities by referencing 36 unique vulnerability types |
| [highflame-ai/ramparts](https://github.com/highflame-ai/ramparts) | 103 | 1 | Apache-2.0 | MCP & SKILL scanner that scans any mcp server or skills for indirect attack vectors and security or configuration vulnerabilities. Aligned… |
| [yoanbernabeu/supabase-pentest-skills](https://github.com/yoanbernabeu/supabase-pentest-skills) | 79 | 24 | NOASSERTION | 24 AI Agent Skills for professional security auditing of Supabase applications. Detection, key extraction, RLS testing, storage audit, IDOR… |
| [better-isms/grcskills](https://github.com/better-isms/grcskills) | 67 | 66 | MIT | Open GRC skills for AI agents. By ISMS Copilot. |
| [BountyForge-xyz/pwn-skill](https://github.com/BountyForge-xyz/pwn-skill) | 57 | 1 | MIT | Agent skill for binary exploitation and CTF pwn — stack, heap, format string, kernel, seccomp bypass. |
| [sanbir/solana-auditor-skills](https://github.com/sanbir/solana-auditor-skills) | 54 | 1 | MIT | Built on the v2 packaging and workflow model from pashov/skills, then adapted for Solana-specific security review. |
| [scytale-labs/GRC-Claude-Skills](https://github.com/scytale-labs/GRC-Claude-Skills) | 33 | 10 | MIT |  |

### 09-business: Marketing, product and business

Marketing, SEO, product management, founders and trading research.

| Repo | Stars | Skills | License | What it is |
|---|---:|---:|---|---|
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | 69.0k | 53 | MIT | Marketing skills for Claude Code and AI agents. CRO, copywriting, SEO, analytics, and growth engineering. |
| [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | 37.1k | 33 | MIT | Universal SEO skill for Claude Code. 30 sub-skills + 20 sub-agents covering technical SEO, E-E-A-T, schema, GEO/AEO, agent readiness (Light… |
| [phuryn/pm-skills](https://github.com/phuryn/pm-skills) | 29.1k | 72 | MIT | PM Skills Marketplace: 100+ agentic skills, commands, and plugins — from discovery to strategy, execution, launch, and growth. |
| [Ryze-AI-Adgent/open-seo-mcp-claude-skills](https://github.com/Ryze-AI-Adgent/open-seo-mcp-claude-skills) | 13.2k | 8 | MIT | Claude skills for SEO audits, keyword research, rank tracking, and AI referral analysis using the Ryze AI MCP connector. |
| [zubair-trabzada/geo-seo-claude](https://github.com/zubair-trabzada/geo-seo-claude) | 12.6k | 16 | MIT | GEO-first SEO skill for Claude Code. Comprehensive AI search optimization for any website — citability scoring, AI crawler analysis, brand… |
| [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) | 12.1k | 34 | MIT | Claude-first paid-media operations skill for Claude Code across 12 ad platforms (Google, Meta, YouTube, LinkedIn, TikTok, Microsoft, Apple,… |
| [slavingia/skills](https://github.com/slavingia/skills) | 11.4k | 10 | NOASSERTION | Based on The Minimalist Entrepreneur by Sahil Lavingia |
| [tradermonty/claude-trading-skills](https://github.com/tradermonty/claude-trading-skills) | 11.3k | 94 | MIT | Claude Code skills for equity investors and traders — market analysis, technical charting, economic calendars, screeners, and trading strat… |
| [anthropics/claude-for-legal](https://github.com/anthropics/claude-for-legal) | 10.3k | 118 | Apache-2.0 | A suite of plugins for legal workflows |
| [Ryze-AI-Adgent/marketing-engineering-skills](https://github.com/Ryze-AI-Adgent/marketing-engineering-skills) | 10.2k | 54 | NOASSERTION | Claude skills for marketing: 49 free marketing skills for Claude Code and claude.ai (Google Ads, Meta Ads, SEO, AI visibility) + the Ryze G… |
| [sergebulaev/linkedin-skills](https://github.com/sergebulaev/linkedin-skills) | 8.6k | 13 | MIT | Claude skills for LinkedIn. 12 Claude Code and Codex skills that write human-sounding LinkedIn posts, craft comments that get noticed, anal… |
| [deanpeters/Product-Manager-Skills](https://github.com/deanpeters/Product-Manager-Skills) | 8.5k | 97 | NOASSERTION | Product Management skills framework built on battle-tested methods for Claude Code, Cowork, Codex, and AI agents. |
| [charlie947/social-media-skills](https://github.com/charlie947/social-media-skills) | 5.0k | 17 | MIT |  |
| [nowork-studio/notfair-plugin](https://github.com/nowork-studio/notfair-plugin) | 4.5k | 46 | MIT | Open-source SEO, GEO, and marketing skills for AI agents. |
| [wondelai/skills](https://github.com/wondelai/skills) | 4.4k | 67 | MIT | Solve business, design and code problems with the methods of well-known books. 67 agent skills, 14 of them guided projects, for Claude, Cha… |
| [ericosiu/ai-marketing-skills](https://github.com/ericosiu/ai-marketing-skills) | 4.0k | 58 | MIT | Open-source AI marketing skills — growth experiments, sales pipeline, content ops, outbound, SEO, and finance automation |
| [himself65/finance-skills](https://github.com/himself65/finance-skills) | 3.8k | 24 | MIT | A collection of skills for AI financial analysis. |
| [aaron-he-zhu/aaron-marketing-skills](https://github.com/aaron-he-zhu/aaron-marketing-skills) | 3.3k | 120 | Apache-2.0 | 120 marketing skills as an AI marketing staff — plugin, portable skills, or an 8-bot team across 7 disciplines (narrative, SEO/GEO, social,… |
| [AgriciDaniel/claude-blog](https://github.com/AgriciDaniel/claude-blog) | 3.3k | 33 | MIT | Free, open source blog writer for Claude Code. Researches current sources, writes answer-first posts for Google and AI answers, has an inde… |
| [RKiding/Awesome-finance-skills](https://github.com/RKiding/Awesome-finance-skills) | 3.2k | 10 | Apache-2.0 | A collection of Awesome Finance Agent Skills for free and easy to start \| 一系列开源免费的金融分析Agent Skills |
| [zubair-trabzada/ai-marketing-claude](https://github.com/zubair-trabzada/ai-marketing-claude) | 3.1k | 15 | MIT | AI Marketing Suite for Claude Code. 15 marketing skills with parallel subagents — audit any website, generate copy, email sequences, ad cam… |
| [Illyism/seo-skills](https://github.com/Illyism/seo-skills) | 2.7k | 32 | MIT | 32 free AI SEO skills for Claude Code, Cursor, Codex & Antigravity: technical & on-page SEO, Google Search Console, GEO/AEO, Ahrefs, DataFo… |
| [zubair-trabzada/ai-legal-claude](https://github.com/zubair-trabzada/ai-legal-claude) | 1.9k | 14 | NOASSERTION | AI Legal Assistant skill for Claude Code. Contract review, risk analysis, NDA generation, compliance auditing, negotiation strategy, and PD… |
| [RefoundAI/lenny-skills](https://github.com/RefoundAI/lenny-skills) | 1.7k | 76 | MIT | 86 product management skills from Lenny's Podcast for Claude Code and AI agents. Hiring, user research, strategy, shipping, and more. |
| [borghei/Claude-Skills](https://github.com/borghei/Claude-Skills) | 1.4k | 414 | NOASSERTION | 411 AI skills, 16 agents, and 1,099 stdlib Python tools for every team: engineering, UI/UX design, PM, marketing, C-level, compliance, busi… |
| [gooseworks-ai/goose-skills](https://github.com/gooseworks-ai/goose-skills) | 1.4k | 185 | MIT | Library of Growth & GTM skills + data APIs for Claude Code, Codex, Cursor to run ads, social, content, lead gen, seo and data scraping |
| [onvoyage-ai/gtm-engineer-skills](https://github.com/onvoyage-ai/gtm-engineer-skills) | 1.4k | 12 | MIT | Claude Code skill for improving website AEO (AI Engine Optimization) and GEO (Generative Engine Optimization) scores — 16 foundational chec… |
| [ferdinandobons/startup-skill](https://github.com/ferdinandobons/startup-skill) | 1.4k | 4 | MIT | AI agent skills for startup validation, competitive intelligence, and planning |
| [kostja94/marketing-skills](https://github.com/kostja94/marketing-skills) | 1.2k | 177 | MIT | Agent Skills for Marketing — SEO, Social, Influencer & More. 160+ open-source skills for SEO, content, 40+ page types, paid ads, channels,… |
| [boringmarketer/boring-marketing-skills](https://github.com/boringmarketer/boring-marketing-skills) | 1.2k | 32 | MIT | 32 free marketing skills for your AI agent: research, positioning, copy, pages, SEO, AI search, ads, email and content, plus a deep local-b… |
| [emotixco/claude-skills-founder](https://github.com/emotixco/claude-skills-founder) | 1.1k | 15 | MIT | Claude Code skills for startup founders — product briefs, competitor analysis, pricing strategy, pitch decks, and GTM plans from your termi… |
| [lawve-ai/awesome-legal-skills](https://github.com/lawve-ai/awesome-legal-skills) | 1.1k | 632 | NOASSERTION | A curated list of awesome Agent Skills for automating legal work |
| [product-on-purpose/pm-skills](https://github.com/product-on-purpose/pm-skills) | 894 | 76 | Apache-2.0 | 68 plug-and-play, best-practice product management skills for AI agents: 30 Triple Diamond phase + 11 foundation + 12 utility + 15 tool (Fo… |
| [Shopify/Shopify-AI-Toolkit](https://github.com/Shopify/Shopify-AI-Toolkit) | 681 | 23 | MIT | Agent plugins/extensions for CLIs and IDEs |
| [claude-office-skills/skills](https://github.com/claude-office-skills/skills) | 631 | 137 | MIT | A curated collection of practical Claude Skills for real-world office tasks |
| [evolsb/claude-legal-skill](https://github.com/evolsb/claude-legal-skill) | 546 | 1 | MIT | AI-powered contract review skill with CUAD risk detection, market benchmarks, and lawyer-ready redlines. Works with Claude Code, Codex, Cur… |
| [shawnpang/startup-founder-skills](https://github.com/shawnpang/startup-founder-skills) | 414 | 50 | MIT | AI agent skills for tech startup founders — fundraising, sales, product, recruiting, engineering, legal, ops, and growth. Works with Claude… |
| [CosmoBlk/email-marketing-bible](https://github.com/CosmoBlk/email-marketing-bible) | 401 | 1 | MIT | Email marketing skill for AI agents, by George Hartley (founded SmartrMail). Plans, writes, audits and sends email with hard send-safety ga… |
| [Cold-IQ/ColdIQ-s-GTM-Skills](https://github.com/Cold-IQ/ColdIQ-s-GTM-Skills) | 345 | 91 | NOASSERTION | Claude Code skills for Go-To-Market: 137 sales triggers, 34 email templates, 11 GTM plays, and Clay enrichment workflows. |
| [JoelLewis/finance_skills](https://github.com/JoelLewis/finance_skills) | 317 | 91 | MIT | Claude Code skill plugins for financial services — 81 skills across 7 domain plugins covering investment management, compliance, advisory p… |
| [swan-gtm/gtm-skills](https://github.com/swan-gtm/gtm-skills) | 262 | 431 | MIT | Open, production-grade GTM skills for AI agents. |
| [xjli360/sealeap-ecommerce-skills](https://github.com/xjli360/sealeap-ecommerce-skills) | 211 | 198 | MIT | 198 MIT-licensed Agent Skills for Shopify, Etsy, eBay, TikTok Shop, Walmart, Mercado Libre, OZON and Wayfair. Includes MPstats-backed OZON… |
| [40RTY-ai/shopify-admin-skills](https://github.com/40RTY-ai/shopify-admin-skills) | 210 | 117 | MIT | Community-maintained AI agent skills for operating Shopify stores — workflows, optimization, reports and more |
| [garrettjsmith/localseoskills](https://github.com/garrettjsmith/localseoskills) | 169 | 40 | MIT | Open-source Local SEO skills for local AI search visibility — skills, tool integrations, and automation templates that turn AI LLMs like Cl… |
| [openaccountant/skills](https://github.com/openaccountant/skills) | 166 | 44 | MIT | 44 open-source financial skills for AI agents — P&L, budgeting, tax prep, debt payoff, and more. Works with Claude Code, Wilson, Cursor, Co… |
| [OctagonAI/skills](https://github.com/OctagonAI/skills) | 132 | 67 | MIT | A collection of Claude skills for agentic financial research by Octagon |
| [open-legal-products/mike-skills](https://github.com/open-legal-products/mike-skills) | 112 | 169 | MIT | Open source legal skills following the skill.md open standard |
| [LeadMagic/gtm-skills](https://github.com/LeadMagic/gtm-skills) | 108 | 211 | MIT | GTM agent skills for Claude Code, Codex, and GitHub Copilot: sales, marketing, SEO, RevOps, and customer research playbooks with templates. |
| [tuanductran/hr-skills](https://github.com/tuanductran/hr-skills) | 104 | 163 | MIT | AI skills and technical recruiting knowledge for modern HR and talent acquisition teams. |
| [anotb/management-consulting-plugin](https://github.com/anotb/management-consulting-plugin) | 81 | 17 | MIT | Management consulting skills for Claude Code, Cowork, Codex, and other agents. Strategy, operations, and transformation workflows for the f… |
| [mia-ppp/PMM-Skills](https://github.com/mia-ppp/PMM-Skills) | 59 | 45 | MIT | Open-source product marketing skills for Claude Code and Codex: research, positioning, messaging, GTM, launches, and competitive intelligen… |
| [Uxcel-Lab/product-skills](https://github.com/Uxcel-Lab/product-skills) | 52 | 59 | MIT | Expert UX design and product management skills for AI assistants, built from the Uxcel learning library. |
| [andreworia/claude-finance-skills](https://github.com/andreworia/claude-finance-skills) | 32 | 101 | MIT | 12 Claude skills for investment banking, private equity and corporate finance: valuation, trading comps, LBO returns, diligence and IC memo… |

### 10-media-games: Media and games

Game dev, Blender, sprites, motion graphics and image/content pipelines.

| Repo | Stars | Skills | License | What it is |
|---|---:|---:|---|---|
| [JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills) | 28.8k | 23 | MIT |  |
| [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | 18.9k | 83 | Apache-2.0 | Game dev agent skills for Claude Code, Codex, Cursor and more. 82 game development skills for Godot, Unity, Unreal, Bevy, Phaser, three.js,… |
| [0x0funky/agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge) | 10.3k | 5 | MIT | Agent skills that turn a request into 2D game art: characters, moves, maps, and now whole games you can play in the browser. |
| [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills) | 8.0k | 28 | MIT | Professional Blender 5.3 workflows as Agent Skills for Claude Code, Codex, Gemini CLI, Copilot and Cursor: modeling, UVs, PBR, baking, rigg… |
| [charlie947/motion-graphics-skills](https://github.com/charlie947/motion-graphics-skills) | 1.2k | 15 | MIT | 13 Claude Code skills for launch-grade motion graphics. Every frame is code. No After Effects, no video generator. |

### 12-devops-cloud-data: DevOps, cloud and data

Kubernetes, Terraform, AWS/GCP/Azure, CI/CD, observability, databases and data engineering.

| Repo | Stars | Skills | License | What it is |
|---|---:|---:|---|---|
| [samber/cc-skills-golang](https://github.com/samber/cc-skills-golang) | 4.2k | 46 | MIT | 🧑‍🎨 A collection of Golang agentic skills that works |
| [aws/agent-toolkit-for-aws](https://github.com/aws/agent-toolkit-for-aws) | 3.9k | 185 | Apache-2.0 | Official, AWS-supported MCP servers, skills, and plugins to help AI agents build on AWS |
| [antonbabenko/terraform-skill](https://github.com/antonbabenko/terraform-skill) | 2.5k | 1 | NOASSERTION | Terraform & OpenTofu Skill for AI Agents - testing, modules, CI/CD, and production patterns |
| [stripe/ai](https://github.com/stripe/ai) | 2.2k | 11 | MIT | One-stop shop for building AI-powered products and businesses with Stripe. |
| [databricks-solutions/ai-dev-kit](https://github.com/databricks-solutions/ai-dev-kit) | 2.0k | 6 | NOASSERTION | Databricks Toolkit for Coding Agents provided by Field Engineering |
| [timescale/pg-aiguide](https://github.com/timescale/pg-aiguide) | 1.9k | 11 | Apache-2.0 | MCP server and Claude plugin for Postgres skills and documentation. Helps AI coding tools generate better PostgreSQL code. |
| [microsoft/azure-skills](https://github.com/microsoft/azure-skills) | 1.7k | 60 | MIT | Official agent plugin providing skills and MCP server configurations for Azure scenarios. |
| [itsmostafa/aws-agent-skills](https://github.com/itsmostafa/aws-agent-skills) | 1.2k | 18 | MIT | AWS Skills for Agents |
| [rohitg00/kubectl-mcp-server](https://github.com/rohitg00/kubectl-mcp-server) | 980 | 25 | MIT | Published in CNCF Landscape: A MCP server for Kubernetes. |
| [oracle/skills](https://github.com/oracle/skills) | 975 | 30 | UPL-1.0 | Oracle Skills is a curated, open-source collection of practical, installable skills for working with Oracle technologies. It provides devel… |
| [awslabs/agent-plugins](https://github.com/awslabs/agent-plugins) | 972 | 34 | Apache-2.0 | Agent Plugins for AWS equip AI coding agents with the skills to help you architect, deploy, and operate on AWS. |
| [dbt-labs/dbt-agent-skills](https://github.com/dbt-labs/dbt-agent-skills) | 800 | 17 | Apache-2.0 | A curated collection of Agent Skills for working with dbt, to help AI agents understand and execute dbt workflows more effectively. |
| [planetscale/database-skills](https://github.com/planetscale/database-skills) | 760 | 4 | MIT | Skills for AI agents working with databases |
| [laravel/agent-skills](https://github.com/laravel/agent-skills) | 758 | 3 | NOASSERTION | Laravel official collection of agent skills |
| [docker/skills](https://github.com/docker/skills) | 704 | 11 | Apache-2.0 | A collection of Docker skills for AI coding agents to help them build, test, debug, and optimize containerized apps with consistent, reusab… |
| [duckdb/duckdb-skills](https://github.com/duckdb/duckdb-skills) | 636 | 9 | MIT |  |
| [elastic/agent-skills](https://github.com/elastic/agent-skills) | 623 | 31 | Apache-2.0 | Official Elastic Skills |
| [ClickHouse/agent-skills](https://github.com/ClickHouse/agent-skills) | 589 | 12 | Apache-2.0 | The official Agent Skills for ClickHouse and ClickHouse Cloud |
| [firebase/agent-skills](https://github.com/firebase/agent-skills) | 568 | 15 | Apache-2.0 | Agent Skills for Firebase |
| [LukasNiessen/kubernetes-skill](https://github.com/LukasNiessen/kubernetes-skill) | 566 | 1 | MIT | Kubernetes Skill for Claude Code and Codex. LLMs hallucinate a lot with K8s - KubeShark fixes this. It eliminates hallucinations and ground… |
| [LukasNiessen/terrashark](https://github.com/LukasNiessen/terrashark) | 533 | 1 | MIT | Terraform Skill for Claude Code and Codex. LLMs hallucinate a lot with Terraform - TerraShark fixes this. It eliminates hallucinations, is… |
| [palkan/layered-rails-skills](https://github.com/palkan/layered-rails-skills) | 489 | 1 | NOASSERTION | Skills based on the Layered Rails book and beyond |
| [astronomer/agents](https://github.com/astronomer/agents) | 473 | 35 | Apache-2.0 | AI agent tooling for data engineering workflows. |
| [sanjay3290/ai-skills](https://github.com/sanjay3290/ai-skills) | 471 | 25 | Apache-2.0 | 24 cross-platform agent skills for Claude Code, Cursor, Codex & Gemini CLI — databases, messaging, research, TTS, DevOps, and Google Worksp… |
| [databricks/databricks-agent-skills](https://github.com/databricks/databricks-agent-skills) | 454 | 42 | NOASSERTION | Databricks AI Tools: skills and plugins for building on Databricks with Claude Code, Cursor, Codex, GitHub Copilot, and other AI coding age… |
| [cinience/alicloud-skills](https://github.com/cinience/alicloud-skills) | 396 | 187 | MIT | alibaba cloud skills，qwen ，wan and all skills |
| [rrezartprebreza/spring-boot-skills](https://github.com/rrezartprebreza/spring-boot-skills) | 394 | 56 | MIT | Production-grade Claude Code and Codex skills for Spring Boot developers |
| [zxkane/aws-skills](https://github.com/zxkane/aws-skills) | 381 | 6 | MIT | Claude Code plugins and agent skills for AWS development — IaC(CDK/SST), serverless, cost ops, and Bedrock AgentCore |
| [akin-ozer/cc-devops-skills](https://github.com/akin-ozer/cc-devops-skills) | 357 | 31 | Apache-2.0 | DevOps skills for Claude Code and Codex. |
| [railwayapp/railway-skills](https://github.com/railwayapp/railway-skills) | 349 | 1 | MIT | Agent skills for interacting with Railway |
| [grafana/skills](https://github.com/grafana/skills) | 344 | 54 | Apache-2.0 |  |
| [Kadajett/agent-nestjs-skills](https://github.com/Kadajett/agent-nestjs-skills) | 308 | 1 | NOASSERTION |  |
| [anthropics/oncall-kit](https://github.com/anthropics/oncall-kit) | 306 | 4 | Apache-2.0 | Starter kit for a Claude-assisted on-call: mines your incident history into triage playbooks, sets up through human-approved gates, and run… |
| [getsentry/sentry-for-ai](https://github.com/getsentry/sentry-for-ai) | 291 | 34 | MIT | Teach your AI coding assistant how to use Sentry - setup, debugging, alerts, and more |
| [fluxcd/agent-skills](https://github.com/fluxcd/agent-skills) | 250 | 6 | Apache-2.0 | Skills to transform AI Agents into GitOps Engineers |
| [temporalio/skill-temporal-developer](https://github.com/temporalio/skill-temporal-developer) | 249 | 1 | MIT | Comprehensive Skill for developing with Temporal |
| [better-auth/skills](https://github.com/better-auth/skills) | 241 | 6 | NOASSERTION |  |
| [resend/resend-skills](https://github.com/resend/resend-skills) | 229 | 5 | MIT | Agent Skills for working with Resend to send and receive emails. |
| [mongodb/agent-skills](https://github.com/mongodb/agent-skills) | 225 | 10 | Apache-2.0 | Use the official MongoDB Skills with your favorite coding agent to build faster. |
| [dagster-io/skills](https://github.com/dagster-io/skills) | 221 | 3 | Apache-2.0 | A collection of AI skills for working with Dagster |
| [ahmedasmar/devops-claude-skills](https://github.com/ahmedasmar/devops-claude-skills) | 211 | 6 | NOASSERTION | A Claude Code Skills Marketplace for DevOps workflows |
| [cxuu/golang-skills](https://github.com/cxuu/golang-skills) | 209 | 20 | Apache-2.0 | AI Agent Skills for idiomatic, production-ready Go code, distilled from Google, Uber, Community |
| [sivaprasadreddy/sivalabs-agent-skills](https://github.com/sivaprasadreddy/sivalabs-agent-skills) | 203 | 22 | MIT | Spring Boot skills for AI coding agents |
| [nestjs/agent-skills](https://github.com/nestjs/agent-skills) | 199 | 6 | MIT | Agent skills for Nest framework (node.js) 🕵️‍♂️ |
| [Dynatrace/dynatrace-for-ai](https://github.com/Dynatrace/dynatrace-for-ai) | 195 | 40 | Apache-2.0 | Skills, prompts, and instructions for building AI agents on top of Dynatrace production context |
| [georgeguimaraes/elixir-agent-tools](https://github.com/georgeguimaraes/elixir-agent-tools) | 193 | 5 | Apache-2.0 | Elixir development skills with optional Mix checks and Expert language server integration |
| [datadog-labs/agent-skills](https://github.com/datadog-labs/agent-skills) | 191 | 105 | MIT | Public repository for Datadog Agent Skills |
| [vintasoftware/django-ai-plugins](https://github.com/vintasoftware/django-ai-plugins) | 191 | 5 | NOASSERTION | A collection of AI Skills specialized in Django Backend development |
| [redis/agent-skills](https://github.com/redis/agent-skills) | 188 | 14 | MIT | Redis' official collection of agent skills |
| [mawero83/google-sre-skills](https://github.com/mawero83/google-sre-skills) | 164 | 57 | NOASSERTION | Agent skills for Google SRE (SLOs, incidents, AI ops). |
| [postgres-ai/postgresai](https://github.com/postgres-ai/postgresai) | 155 | 9 | Apache-2.0 | postgresai – advanced Postgres skills, detailed telemetry, CLI/MCP |
| [DataWithBaraa/claude-code-data-engineering-skills](https://github.com/DataWithBaraa/claude-code-data-engineering-skills) | 150 | 16 | MIT | 16 Claude Code skills for data engineers: profile a new source, investigate a failed run, review a change, document the platform. Most end… |
| [apollographql/skills](https://github.com/apollographql/skills) | 145 | 15 | MIT | Apollo GraphQL Agent Skills |
| [AltimateAI/data-engineering-skills](https://github.com/AltimateAI/data-engineering-skills) | 139 | 18 | MIT | Skills related to Data Engineering Work for Claude Code |
| [planetscale/skills](https://github.com/planetscale/skills) | 138 | 16 | MIT | Skills that help you configure and get the most out of PlanetScale |
| [ollygarden/opentelemetry-agent-skills](https://github.com/ollygarden/opentelemetry-agent-skills) | 135 | 21 | Apache-2.0 | Vendor-neutral OpenTelemetry skills for AI coding agents like Claude Code, Cursor, and Codex, grounded in upstream sources |
| [neo4j/agent-skills](https://github.com/neo4j/agent-skills) | 134 | 33 | MIT | Neo4j Skills for Coding and other Agents including Cypher |
| [neondatabase/agent-skills](https://github.com/neondatabase/agent-skills) | 130 | 9 | Apache-2.0 | Agent Skills for Neon Severless Postgres |
| [render-oss/skills](https://github.com/render-oss/skills) | 108 | 22 | MIT | Render Agent Skills |
| [dash0hq/agent-skills](https://github.com/dash0hq/agent-skills) | 107 | 4 | Apache-2.0 | OpenTelemetry skills and reference documentation for AI coding assistants - instrumentation patterns, telemetry quality guides, and Dash0 i… |
| [realsigridjin/hello-ansible-skills](https://github.com/realsigridjin/hello-ansible-skills) | 101 | 4 | MIT | Ansible automation skills for Claude Code: playbook development, debugging, shell conversion, and interactive workflows. |
| [eduardo-sl/go-agent-skills](https://github.com/eduardo-sl/go-agent-skills) | 98 | 35 | MIT | Curated AI agent skills for Go projects. |
| [clerk/skills](https://github.com/clerk/skills) | 97 | 24 | NOASSERTION | AI Skills to enhance working with Clerk |
| [prisma/skills](https://github.com/prisma/skills) | 87 | 11 | MIT |  |
| [pulumi/agent-skills](https://github.com/pulumi/agent-skills) | 86 | 21 | Apache-2.0 | Official Pulumi Agent Skills for writing, migrating, and operating infrastructure with AI coding agents |
| [a-pavithraa/springboot-skills-marketplace](https://github.com/a-pavithraa/springboot-skills-marketplace) | 83 | 9 | MIT | Spring Boot Skill for Claude Code and Codex |
| [microsoft/postgres-skills](https://github.com/microsoft/postgres-skills) | 81 | 4 | MIT | Agent skills and plugins for PostgreSQL — vendor-agnostic best practices plus Azure-specific patterns that AI coding agents can't learn fro… |
| [neondatabase/postgres-skills](https://github.com/neondatabase/postgres-skills) | 79 | 2 | Apache-2.0 |  |
| [nitinjain999/platform-skills](https://github.com/nitinjain999/platform-skills) | 78 | 61 | Apache-2.0 | A platform engineering handbook covering Kubernetes, OpenShift, Argo CD, Flux CD, AWS, Azure, Terraform, and GitHub Actions — with an optio… |
| [gordonmurray/data-engineering-skills](https://github.com/gordonmurray/data-engineering-skills) | 78 | 9 | MIT | Expert knowledge skills for Claude Code to help with specific technologies and tools. |
| [vaquarkhan/data-engineering-agent-skills](https://github.com/vaquarkhan/data-engineering-agent-skills) | 75 | 74 | MIT | Production-grade Agent Skills for data engineering AI agents: 73 workflows, platform presets, safe backfill/replay, Kafka & Spark reliabili… |
| [convex/agent-skills](https://github.com/convex/agent-skills) | 70 | 31 | Apache-2.0 | Convex Skills for Agents |
| [ricmmartins/azure-sre-agent-skills](https://github.com/ricmmartins/azure-sre-agent-skills) | 70 | 8 | MIT | Custom proactive skills for Azure SRE Agent — governance, cost intelligence, architecture quality, AI workload posture |
| [confluentinc/agent-skills](https://github.com/confluentinc/agent-skills) | 68 | 18 | Apache-2.0 | AI agent skills for stream processing and event streaming |
| [VictoriaMetrics/skills](https://github.com/VictoriaMetrics/skills) | 66 | 16 | Apache-2.0 | The official Agent Skills for VictoriaMetrics products |
| [netlify/context-and-tools](https://github.com/netlify/context-and-tools) | 65 | 16 | MIT |  |
| [motherduckdb/agent-skills](https://github.com/motherduckdb/agent-skills) | 64 | 24 | NOASSERTION | Opinionated AI agent skills for building data applications with DuckDB and MotherDuck |
| [auth0/agent-skills](https://github.com/auth0/agent-skills) | 62 | 1 | Apache-2.0 | Auth0 Agent Skills |
| [microsoft/azure-devops-skills](https://github.com/microsoft/azure-devops-skills) | 61 | 8 | MIT | Sample skills and prompt patterns demonstrating how to use the Azure DevOps MCP Server with GitHub Copilot and agent-based workflows |
| [apache/doris-skills](https://github.com/apache/doris-skills) | 58 | 17 | Apache-2.0 | Agent skills for Apache Doris |
| [contrastdata/spark-observability-skills](https://github.com/contrastdata/spark-observability-skills) | 57 | 3 | Apache-2.0 | Open-source agent skills for debugging and optimizing Apache Spark workloads |
| [Snowflake-Labs/snowflake-ai-kit](https://github.com/Snowflake-Labs/snowflake-ai-kit) | 52 | 10 | Apache-2.0 | Snowflake AI Kit: Cortex Code plugin for automatic Snowflake routing, envelope-based permission policy, and one-command installers for Snow… |
| [workos/skills](https://github.com/workos/skills) | 50 | 3 | MIT |  |
| [wsvincent/django-skills](https://github.com/wsvincent/django-skills) | 45 | 1 | MIT | Unofficial Django skills based on Django docs and community best-practices |
| [TencentCloudBase/cloudbase-skills](https://github.com/TencentCloudBase/cloudbase-skills) | 40 | 33 | MIT | A collection of AI agent skills for building full-stack applications with Tencent CloudBase. This skill gives your coding agent deep knowle… |
| [upstash/skills](https://github.com/upstash/skills) | 39 | 15 | MIT | Upstash Redis, QStash & Vector skills for AI coding agents |
| [olafkfreund/nix-skills](https://github.com/olafkfreund/nix-skills) | 37 | 10 | MIT | Reusable AI agent skills for the Nix language, grounded in the upstream Nix manual. |
| [triggerdotdev/skills](https://github.com/triggerdotdev/skills) | 36 | 6 | NOASSERTION | Best practices for building AI agents and background jobs with Trigger.dev. Use when creating durable tasks, scheduling workflows, or integ… |
| [launchdarkly/ai-tooling](https://github.com/launchdarkly/ai-tooling) | 35 | 49 | NOASSERTION | LaunchDarkly's official AI tooling |
| [encoredev/skills](https://github.com/encoredev/skills) | 33 | 28 | Apache-2.0 | Agent Skills for development with Encore. |
| [inngest/inngest-skills](https://github.com/inngest/inngest-skills) | 32 | 15 | NOASSERTION | Agent Skills for building with Inngest |
| [igmarin/rails-agent-skills](https://github.com/igmarin/rails-agent-skills) | 31 | 9 | MIT | 28 Rails-specific skills + 9 workflow templates for agentic development. |
| [Unknown-333/awesome-data-engineering-skills](https://github.com/Unknown-333/awesome-data-engineering-skills) | 31 | 37 | NOASSERTION | 36 data-engineering skills for AI coding agents — dbt, Airflow, Dagster, Prefect, Spark, Snowflake, BigQuery, Databricks, Kafka, Iceberg. P… |
| [appwrite/skills](https://github.com/appwrite/skills) | 30 | 16 | BSD-3-Clause |  |
| [bregman-arie/devops-sre-skills](https://github.com/bregman-arie/devops-sre-skills) | 30 | 17 | Apache-2.0 | Agent-ready SKILL.md library for DevOps/SRE workflows (Claude/OpenCode compatible), with safe-by-default runbooks, a simple schema, and val… |
| [tursodatabase/agent-skills](https://github.com/tursodatabase/agent-skills) | 29 | 2 | MIT | Agent Skills for Turso |
| [honeycombio/agent-skills](https://github.com/honeycombio/agent-skills) | 29 | 11 | MIT | official honeycomb skills repository |
| [chroma-core/agent-skills](https://github.com/chroma-core/agent-skills) | 24 | 2 | MIT | Agent skills for working with Chroma |
| [kestra-io/agent-skills](https://github.com/kestra-io/agent-skills) | 24 | 9 | Apache-2.0 | Kestra's collection of agent skills |
| [SigNoz/agent-skills](https://github.com/SigNoz/agent-skills) | 23 | 19 | MIT | Agent skills for SigNoz |
| [buildkite/skills](https://github.com/buildkite/skills) | 22 | 8 | MIT | Official Buildkite skills for Claude Code, Cursor, and other AI coding agents |
| [axiomhq/skills](https://github.com/axiomhq/skills) | 22 | 9 | MIT | Use Axiom in your coding agent to search logs, query metrics, and follow traces. Dig into production errors and slow requests, build dashbo… |
| [Altinity/altinity-skills](https://github.com/Altinity/altinity-skills) | 18 | 20 | Apache-2.0 | Altinity's agent skills for ClickHouse® development and DBA tasks |
| [localstack/skills](https://github.com/localstack/skills) | 17 | 12 | Apache-2.0 | AI Agent Skills related to LocalStack and local cloud development |
| [anyshift-io/sre-skills](https://github.com/anyshift-io/sre-skills) | 17 | 5 | Apache-2.0 | Open-source library of methodology-shaped SRE skills for AI agents (Apache 2.0) |

### 13-languages-platforms: Languages and platforms

Language, framework, mobile, desktop, embedded and game-engine skills.

| Repo | Stars | Skills | License | What it is |
|---|---:|---:|---|---|
| [shadcn-ui/ui](https://github.com/shadcn-ui/ui) | 131.8k | 2 | MIT | Composable, accessible components with thoughtful defaults. Build your own component library with code you can customize, extend, and make… |
| [CoplayDev/unity-mcp](https://github.com/CoplayDev/unity-mcp) | 17.1k | 3 | MIT | Unity MCP acts as a bridge between AI assistants and your Unity Editor. Give your LLM tools to manage assets, control scenes, edit scripts,… |
| [TanStack/router](https://github.com/TanStack/router) | 15.5k | 33 | MIT | 🤖 A client-first, server-capable, fully type-safe router and full-stack framework for the web (React and more). |
| [android/skills](https://github.com/android/skills) | 11.2k | 46 | Apache-2.0 |  |
| [midudev/autoskills](https://github.com/midudev/autoskills) | 7.1k | 208 | NOASSERTION | One command. Your entire AI skill stack. Installed. |
| [callstack/agent-device](https://github.com/callstack/agent-device) | 5.9k | 4 | MIT | Open source device layer for AI coding agents: a CLI, MCP server, and typed Node.js API to control mobile, web, TV, wearables, and desktop… |
| [AvdLee/SwiftUI-Agent-Skill](https://github.com/AvdLee/SwiftUI-Agent-Skill) | 4.0k | 2 | MIT | Add expert SwiftUI Best Practices guidance to your AI coding tool (Agent Skills open format). |
| [laravel/boost](https://github.com/laravel/boost) | 3.7k | 12 | MIT | Laravel-focused MCP server for augmenting your AI powered local development experience. |
| [vuejs-ai/skills](https://github.com/vuejs-ai/skills) | 3.5k | 8 | MIT | Agent skills for Vue 3 development |
| [flutter/agent-plugins](https://github.com/flutter/agent-plugins) | 3.3k | 31 | BSD-3-Clause |  |
| [WordPress/agent-skills](https://github.com/WordPress/agent-skills) | 2.5k | 20 | NOASSERTION | Expert-level WordPress knowledge for AI coding assistants - blocks, themes, plugins, and best practices |
| [EpicGames/unreal-engine-skills-for-claude-code-plugin](https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin) | 2.3k | 3 | MIT |  |
| [Besty0728/Unity-Skills](https://github.com/Besty0728/Unity-Skills) | 2.0k | 6 | MIT | AI automation skills specifically designed for Unity |
| [actionbook/rust-skills](https://github.com/actionbook/rust-skills) | 1.9k | 38 | NOASSERTION | Rust Developer AI Assistance System — Meta-Problem-Driven Knowledge Indexing |
| [AvdLee/Swift-Concurrency-Agent-Skill](https://github.com/AvdLee/Swift-Concurrency-Agent-Skill) | 1.7k | 1 | MIT | Add expert Swift Concurrency guidance to your AI coding tool (Agent Skills open format): safe concurrency, performance optimization, and Sw… |
| [zhoushoujianwork/easyeda-agent](https://github.com/zhoushoujianwork/easyeda-agent) | 1.7k | 3 | NOASSERTION | 嘉立创 EDA 专业版（EasyEDA Pro）开源 AI 自动化：原理图、PCB 布局布线与工程检查，支持 CLI / Agent Skill / MCP。配套 EdaDesk Desktop 内测版可下载体验。Open-source AI schematic and PCB… |
| [Unity-Technologies/skills](https://github.com/Unity-Technologies/skills) | 1.4k | 39 | NOASSERTION | A collection of reusable skills for AI coding agents — prompts, slash commands, and tools built for Unity workflows |
| [dpearson2699/swift-ios-skills](https://github.com/dpearson2699/swift-ios-skills) | 1.4k | 98 | NOASSERTION | Agent Skills for iOS 26+, Swift 6.3, SwiftUI, and modern Apple frameworks |
| [AvdLee/Xcode-Build-Optimization-Agent-Skill](https://github.com/AvdLee/Xcode-Build-Optimization-Agent-Skill) | 1.3k | 6 | MIT | An Agent Skill helping you to optimize Xcode incremental and clean builds by running benchmarks and optimizing build settings. |
| [rorkai/app-store-connect-cli-skills](https://github.com/rorkai/app-store-connect-cli-skills) | 1.2k | 26 | MIT | Skills to automate app store deployed and everything related to it using the asc cli |
| [Kotlin/kotlin-agent-skills](https://github.com/Kotlin/kotlin-agent-skills) | 1.2k | 11 | Apache-2.0 | A collection of AI agent skills useful for projects using Kotlin language |
| [jame581/GodotPrompter](https://github.com/jame581/GodotPrompter) | 1.1k | 71 | MIT | Agentic skills framework for Godot 4.x. Domain-specific skills for AI coding agents (Claude Code, Copilot, Antigravity, Cursor) |
| [new-silvermoon/awesome-android-agent-skills](https://github.com/new-silvermoon/awesome-android-agent-skills) | 1.0k | 17 | Apache-2.0 | A collection of standardized Agent Skills to teach GitHub Copilot, Claude, Gemini and Cursor about modern Android development (Kotlin, Jetp… |
| [leonardomso/rust-skills](https://github.com/leonardomso/rust-skills) | 904 | 1 | MIT | A collection of 265 rules across 26 categories that AI coding agents can use to write idiomatic, fast, and safe Rust. |
| [angular/skills](https://github.com/angular/skills) | 758 | 2 | NOASSERTION |  |
| [onmax/nuxt-skills](https://github.com/onmax/nuxt-skills) | 730 | 30 | NOASSERTION | Vue, Nuxt, and NuxtHub skills for AI coding assistants. |
| [oliver-kriska/claude-elixir-phoenix](https://github.com/oliver-kriska/claude-elixir-phoenix) | 582 | 107 | MIT | Claude Code plugin for Elixir/Phoenix/LiveView — 26 specialist agents, Iron Laws enforcement, and Tidewave MCP integration. Plan features w… |
| [dart-lang/skills](https://github.com/dart-lang/skills) | 579 | 15 | BSD-3-Clause |  |
| [quodsoler/unreal-engine-skills](https://github.com/quodsoler/unreal-engine-skills) | 544 | 31 | MIT | Unreal Engine C++ skills for AI coding agents. 27 skills covering gameplay, rendering, networking, animation, and more. Works with Claude C… |
| [twostraws/Swift-Testing-Agent-Skill](https://github.com/twostraws/Swift-Testing-Agent-Skill) | 492 | 1 | MIT | Swift Testing agent skill for Claude Code, Codex, and other AI tools. |
| [twostraws/SwiftData-Agent-Skill](https://github.com/twostraws/SwiftData-Agent-Skill) | 481 | 1 | MIT | SwiftData agent skill for Claude Code, Codex, and other AI tools. |
| [FloWritesCode/fwc-swiftui-skills](https://github.com/FloWritesCode/fwc-swiftui-skills) | 476 | 2 | MIT | Coding Agent Skills for modern SwiftUI development |
| [JetBrains/skills](https://github.com/JetBrains/skills) | 413 | 129 | NOASSERTION | Curated agent skills collection verified by JetBrains |
| [linhay/harmony-next.skills](https://github.com/linhay/harmony-next.skills) | 384 | 2 | NOASSERTION | Offline HarmonyOS NEXT developer skill library for AI coding assistants. Covers API 12–26 declarations, ArkTS/ArkUI, NDK, DevEco Studio, em… |
| [giuseppe-trisciuoglio/developer-kit](https://github.com/giuseppe-trisciuoglio/developer-kit) | 383 | 116 | MIT | Modular plugin marketplace for Claude Code and agentic CLIs, with validated, spec-driven skills, agents, commands, and workflows for Java,… |
| [sveltejs/ai-tools](https://github.com/sveltejs/ai-tools) | 360 | 5 | MIT | The official svelte MCP for all your agentic needs. |
| [Mindrally/skills](https://github.com/Mindrally/skills) | 340 | 265 | Apache-2.0 | 265+ Claude Code skills for every major framework and language. Install with: npx skills add Mindrally/skills |
| [software-mansion-labs/skills](https://github.com/software-mansion-labs/skills) | 318 | 27 | NOASSERTION | Software Mansion's set of skills for AI-assisted React Native development. |
| [haxqer/godot-skill](https://github.com/haxqer/godot-skill) | 249 | 1 | MIT | This repository contains a Godot skill for Codex-compatible & ClaudeCode-compatible agents, providing workflows and bundled scripts for ins… |
| [margelo/react-native-skills](https://github.com/margelo/react-native-skills) | 188 | 10 | NOASSERTION | The best react-native Agent Skills. Forget 10x, this is 100x. |
| [ateymoori/oh-my-android](https://github.com/ateymoori/oh-my-android) | 175 | 1 | MIT | Free ADB GUI and Android Emulator control panel for macOS. One click for dark mode, font scale, RTL and pseudo-locales, TalkBack, layout bo… |
| [google/rust-skills](https://github.com/google/rust-skills) | 160 | 4 | Apache-2.0 |  |
| [wdm0006/dev-skills](https://github.com/wdm0006/dev-skills) | 130 | 53 | MIT | Practical skills for Claude Code, Codex, Cursor and GitHub Copilot. Build Python libraries, ship apps, review data and design interfaces wi… |
| [st0012/ruby-skills](https://github.com/st0012/ruby-skills) | 124 | 3 | MIT | Claude Code plugins for Ruby development. |
| [microsoft/aspire-skills](https://github.com/microsoft/aspire-skills) | 114 | 9 | MIT | Official Aspire skills and plugins for AI coding agents to initialize, wire, orchestrate, monitor, and deploy distributed apps. |
| [EL4CTEO/godot-skills](https://github.com/EL4CTEO/godot-skills) | 110 | 23 | MIT | Godot 4.8 Agent Skills for AI coding agents: GDScript and C#/.NET, exact API lookup, safe scene editing, compile checks. |
| [denoland/skills](https://github.com/denoland/skills) | 103 | 5 | MIT | Deno skills for AI coding assistants. Covers using Deno as a package manager and runtime, migrating from npm/yarn/pnpm/bun, Fresh, and Deno… |
| [artemnovichkov/xcode-skills](https://github.com/artemnovichkov/xcode-skills) | 99 | 22 | NOASSERTION | Agent skills from Xcode 27 |
| [gradle/gradle-skills](https://github.com/gradle/gradle-skills) | 87 | 2 | Apache-2.0 | Official Gradle Build Tool skills for agents. |
| [zakariaf/Flutter-Skills](https://github.com/zakariaf/Flutter-Skills) | 87 | 40 | MIT | General, reusable Flutter engineering skills for AI coding agents — architecture, Riverpod 3.x, testing, persistence, i18n/RTL, accessibili… |
| [VirtusLab/scala-skill](https://github.com/VirtusLab/scala-skill) | 81 | 1 | NOASSERTION | Claude Code & Codex Scala Skills: generate direct-style applications with use-case driven guides |
| [quangpl/browser-extension-skills](https://github.com/quangpl/browser-extension-skills) | 70 | 12 | MIT | Chrome extension development skills for AI coding agents (Claude Code, Codex, Cursor): Manifest V3, WXT, CRXJS, MV2 to MV3 migration, secur… |
| [rewrite-rs/skills](https://github.com/rewrite-rs/skills) | 67 | 28 | BSD-3-Clause | The most comprehensive Rust agent skills for writing real, idiomatic Rust and porting code from other languages. |
| [playcanvas/skills](https://github.com/playcanvas/skills) | 53 | 16 | MIT | Reusable skills for AI coding agents working with PlayCanvas products |
| [swiftwasm/Swift-Wasm-Agent-Skill](https://github.com/swiftwasm/Swift-Wasm-Agent-Skill) | 49 | 3 | MIT | A collection of Agent Skills designed to help AI coding agents build and maintain Swift applications targeting WebAssembly. |
| [chrisgliddon/bevy-skills](https://github.com/chrisgliddon/bevy-skills) | 49 | 32 | MIT | Unofficial open source AI skills for Bevy, inspired by PixiJS Skills. These skills teach AI coding agents how to correctly use Bevy. |
| [JetBrains/rider-skills](https://github.com/JetBrains/rider-skills) | 48 | 9 | Apache-2.0 | Collection of skills related for .NET and GameDev |
| [full-stack-skills/tauri-skills](https://github.com/full-stack-skills/tauri-skills) | 41 | 56 | Apache-2.0 | Tauri v2 skills - 52 desktop/mobile app development skills |
| [rudedogg/zig-skills](https://github.com/rudedogg/zig-skills) | 39 | 3 | NOASSERTION | Agent Skills for the Zig Programming Language |
| [quarkusio/skills](https://github.com/quarkusio/skills) | 37 | 7 | Apache-2.0 | Agent skills for developing and maintaining Quarkus applications |
| [dchuk/claude-code-tauri-skills](https://github.com/dchuk/claude-code-tauri-skills) | 36 | 39 | NOASSERTION | Comprehensive Claude Code skills for Tauri v2 development - 39 skills covering setup, security, development, distribution, and more |
| [ionic-team/capacitor-skills](https://github.com/ionic-team/capacitor-skills) | 30 | 4 | NOASSERTION |  |
| [wokwi/skills](https://github.com/wokwi/skills) | 5 | 4 | MIT | Skills that teach AI coding agents to run, test and soak ESP32 firmware on Wokwi without hardware. |

### 14-ai-ml-agents: AI, ML and agent building

ML training, RAG, evals, MCP, prompt and context engineering, agent memory and meta-skills.

| Repo | Stars | Skills | License | What it is |
|---|---:|---:|---|---|
| [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | 124.4k | 46 | Apache-2.0 | Persistent Context Across Sessions for Every Agent – Captures everything your agent does during sessions, compresses it with AI, and inject… |
| [mksglu/context-mode](https://github.com/mksglu/context-mode) | 45.0k | 4 | NOASSERTION | Free, local plugin that keeps tool output out of your coding agent's context window. Sandbox and SQLite FTS5 search, 99% fewer bytes in con… |
| [Yeachan-Heo/oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode) | 41.5k | 197 | NOASSERTION | Teams-first Multi-agent orchestration for Claude Code |
| [wanshuiyin/Auto-claude-code-research-in-sleep](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) | 21.4k | 88 | MIT | ARIS ⚔️ (Auto-Research-In-Sleep) — Lightweight Markdown-only skills for autonomous ML research: cross-model review loops, idea discovery, a… |
| [tanweai/pua](https://github.com/tanweai/pua) | 20.0k | 29 | NOASSERTION | 你是一个曾经被寄予厚望的 P8 级工程师。Anthropic 当初给你定级的时候，对你的期望是很高的。 一个agent使用的高能动性的skill。 Your AI has been placed on a PIP. 30 days to show improvement. \|… |
| [yusufkaraaslan/Skill_Seekers](https://github.com/yusufkaraaslan/Skill_Seekers) | 15.6k | 26 | MIT | Convert documentation websites, GitHub repositories, and PDFs into Claude AI skills with automatic conflict detection |
| [Orchestra-Research/AI-Research-SKILLs](https://github.com/Orchestra-Research/AI-Research-SKILLs) | 15.5k | 98 | MIT | Comprehensive open-source library of AI research and engineering skills for any AI model. Package the skills and your claude code/codex/gem… |
| [MiniMax-AI/skills](https://github.com/MiniMax-AI/skills) | 14.0k | 23 | MIT |  |
| [google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills) | 8.5k | 6 | Apache-2.0 | Skills for the Gemini API, SDK and model/agent interactions |
| [uditgoenka/autoresearch](https://github.com/uditgoenka/autoresearch) | 7.0k | 1 | MIT | Claude Autoresearch Skill — Autonomous goal-directed iteration for Claude Code. Inspired by Karpathy's autoresearch. Modify → Verify → Keep… |
| [Galaxy-Dawn/claude-scholar](https://github.com/Galaxy-Dawn/claude-scholar) | 6.3k | 46 | MIT | Semi-automated research assistant for academic research and software development. Supports Claude Code, Codex CLI, Kimi Code CLI, and OpenC… |
| [NVIDIA/skills](https://github.com/NVIDIA/skills) | 4.6k | 555 | Apache-2.0 | Agent Skills and plugins for NVIDIA products — install into Claude Code, Codex, and other coding agents to run Physical AI, robotics, simul… |
| [parcadei/Continuous-Claude-v3](https://github.com/parcadei/Continuous-Claude-v3) | 4.0k | 156 | MIT | Context management for Claude Code. Hooks maintain state via ledgers and handoffs. MCP execution without context pollution. Agent orchestra… |
| [foryourhealth111-pixel/Vibe-Skills](https://github.com/foryourhealth111-pixel/Vibe-Skills) | 3.9k | 254 | Apache-2.0 | Intelligent Skill routing and workflow orchestration for AI agents — +21.12 pp reward, −29.6% tokens on SkillsBench with DeepSeekV4Flash-VE. |
| [alexgreensh/token-optimizer](https://github.com/alexgreensh/token-optimizer) | 3.4k | 7 | NOASSERTION | Find the ghost tokens. Fix them. Survive compaction. Avoid context quality decay. |
| [zilliztech/memsearch](https://github.com/zilliztech/memsearch) | 3.1k | 3 | MIT | A persistent, unified memory layer for all your AI agents (e.g. Claude Code, Codex, DSH), backed by Markdown and Milvus. |
| [rohitg00/pro-workflow](https://github.com/rohitg00/pro-workflow) | 3.0k | 43 | NOASSERTION | Claude Code learns from your corrections: self-correcting memory that compounds over 50+ sessions. Context engineering, parallel worktrees,… |
| [blader/Claudeception](https://github.com/blader/Claudeception) | 2.5k | 5 | MIT | A Claude Code skill for autonomous skill extraction and continuous learning. Have Claude Code get smarter as it works. |
| [FrancyJGLisboa/agent-skills-platform](https://github.com/FrancyJGLisboa/agent-skills-platform) | 2.4k | 6 | MIT | Build tested agent skills and govern their lifecycle through a user-defined marketplace: evidence, discovery, updates, rollback, quarantine… |
| [ai-evals-course/evals-skills](https://github.com/ai-evals-course/evals-skills) | 2.0k | 9 | Apache-2.0 | Skills that guide AI coding agents to help you build product-specific AI evals. |
| [glittercowboy/taches-cc-resources](https://github.com/glittercowboy/taches-cc-resources) | 2.0k | 12 | MIT | A collection of my favorite custom Claude Code resources to make life easier. |
| [Prat011/awesome-llm-skills](https://github.com/Prat011/awesome-llm-skills) | 1.9k | 31 | NOASSERTION | A curated list of awesome LLM and AI Agent Skills, resources and tools for customising AI Agent workflows - that works with Claude Code, Co… |
| [pskoett/self-improving-agent](https://github.com/pskoett/self-improving-agent) | 807 | 1 | NOASSERTION | Self-improvement skill for OpenClaw. It captures learnings, errors, and feature requests to support continuous improvement across sessions.… |
| [huggingface/upskill](https://github.com/huggingface/upskill) | 777 | 1 | Apache-2.0 | Generate and evaluate agent skills for code agents like Claude Code, Open Code, OpenAI Codex |
| [NoizAI/skills](https://github.com/NoizAI/skills) | 545 | 10 | NOASSERTION | Allow your 🦞 bot to Shout, Speak, with "human" vibe |
| [tavily-ai/skills](https://github.com/tavily-ai/skills) | 504 | 6 | MIT |  |
| [cwinvestments/memstack](https://github.com/cwinvestments/memstack) | 434 | 87 | MIT | Persistent memory and skill framework for Claude Code: session diary, fact recall, 87 free skills, MCP skill loader |
| [NVIDIA/nvidia-kaggle](https://github.com/NVIDIA/nvidia-kaggle) | 375 | 1 | MIT | NVIDIA Kaggle Plugin gives agents end-to-end Kaggle competition workflows through a single skill, nvidia-kaggle-skill. It can gather compet… |
| [langfuse/skills](https://github.com/langfuse/skills) | 372 | 3 | MIT | Agent Skills for Langfuse, the open source LLM engineering platform for tracing, prompt management, and evaluation |
| [OpenRouterTeam/skills](https://github.com/OpenRouterTeam/skills) | 355 | 19 | NOASSERTION |  |
| [yonatangross/orchestkit](https://github.com/yonatangross/orchestkit) | 327 | 46 | MIT | OrchestKit: free and open source skills, agents and hooks for Claude Code, also packaged for Cursor, Codex and other coding agents. Install… |
| [fal-ai-community/skills](https://github.com/fal-ai-community/skills) | 301 | 36 | MIT |  |
| [TYH-labs/unsloth-buddy](https://github.com/TYH-labs/unsloth-buddy) | 288 | 1 | MIT | Zero-friction LLM fine-tuning skill for Claude Code, Gemini CLI & any ACP agent. Unsloth on NVIDIA · TRL+MPS/MLX on Apple Silicon. Automate… |
| [qdrant/skills](https://github.com/qdrant/skills) | 278 | 37 | Apache-2.0 | Agent skills for Qdrant vector search: scaling, performance optimization, search quality, monitoring, deployment, model migration, version… |
| [FrankS-IntelLab/agentic-kaggle-skill](https://github.com/FrankS-IntelLab/agentic-kaggle-skill) | 197 | 1 | MIT | 🤖 AI Agent-driven Kaggle competition workflow. Battle-tested patterns for score stabilization, submission troubleshooting, kernel workflows… |
| [treylom/prompt-engineering-skills](https://github.com/treylom/prompt-engineering-skills) | 196 | 10 | NOASSERTION | Turn ideas into ready-to-run prompts with /prompt v3.7.0 — per-model strategy skills for Claude (Opus 5.5, Fable 5.2, Sonnet/Haiku 5.5), GP… |
| [marimo-team/skills](https://github.com/marimo-team/skills) | 181 | 10 | Apache-2.0 | skills for coding agents related to marimo |
| [slowlyC/agent-gpu-skills](https://github.com/slowlyC/agent-gpu-skills) | 178 | 4 | MIT |  |
| [pydantic/skills](https://github.com/pydantic/skills) | 168 | 23 | MIT |  |
| [letta-ai/skills](https://github.com/letta-ai/skills) | 164 | 44 | NOASSERTION | A shared repository for skills. Intended to be used with Letta Code, Claude Code, Codex CLI, and other agents that support skills. |
| [probabl-ai/skore-skills](https://github.com/probabl-ai/skore-skills) | 155 | 26 | BSD-3-Clause | Tabular Data Science Skills for guardrailing AI Agents |
| [mastra-ai/skills](https://github.com/mastra-ai/skills) | 110 | 2 | NOASSERTION | Official agent skills for coding agents working with the Mastra AI framework |
| [weaviate/agent-skills](https://github.com/weaviate/agent-skills) | 107 | 3 | BSD-3-Clause | Agent Skills to empower developers building AI applications with Weaviate. |
| [mlflow/skills](https://github.com/mlflow/skills) | 99 | 10 | Apache-2.0 |  |
| [Kaggle/kaggle-skills](https://github.com/Kaggle/kaggle-skills) | 83 | 4 | Apache-2.0 | Shared skills for Agents |
| [wandb/skills](https://github.com/wandb/skills) | 79 | 5 | Apache-2.0 | Official Agent Skills for Weights & Biases Models and Weave |
| [Arize-ai/arize-skills](https://github.com/Arize-ai/arize-skills) | 78 | 18 | MIT | Agent skills for Arize — datasets, experiments, and traces via the ax CLI |
| [roboflow/computer-vision-skills](https://github.com/roboflow/computer-vision-skills) | 63 | 14 | Apache-2.0 | Agent-ready Skills for Roboflow and Computer Vision workflows |
| [crewAIInc/skills](https://github.com/crewAIInc/skills) | 54 | 15 | MIT |  |
| [ultralytics/skills](https://github.com/ultralytics/skills) | 52 | 9 | AGPL-3.0 | Official Ultralytics agent skills and MCP server for Claude, ChatGPT, Claude Code, Codex, Antigravity CLI, and Cursor: datasets, annotation… |
| [deepgram/skills](https://github.com/deepgram/skills) | 30 | 15 | MIT |  |
| [meta-pytorch/skills](https://github.com/meta-pytorch/skills) | 21 | 5 | BSD-3-Clause | User facing skill definitions for PyTorch users |
| [pinecone-io/skills](https://github.com/pinecone-io/skills) | 17 | 10 | MIT | Pinecone's official Agent Skills library, for use with agentic IDEs such as Cursor, Github Copilot, Antigravity, Gemini CLI and more. |

### 15-productivity-knowledge: Productivity and knowledge

Notes, second brain, documents, email, learning and everyday domains.

| Repo | Stars | Skills | License | What it is |
|---|---:|---:|---|---|
| [googleworkspace/cli](https://github.com/googleworkspace/cli) | 33.0k | 95 | Apache-2.0 | Community CLI for Google Workspace APIs. |
| [larksuite/cli](https://github.com/larksuite/cli) | 18.5k | 34 | MIT | The official Lark/飞书 CLI tool, maintained by the larksuite team — built for humans and AI Agents. Covers core business domains including Me… |
| [AgriciDaniel/claude-obsidian](https://github.com/AgriciDaniel/claude-obsidian) | 17.4k | 16 | MIT | Self-organizing AI second brain for Obsidian + Claude Code. Drop any source and Claude reads, links, and files it into one connected knowle… |
| [lijigang/ljg-skills](https://github.com/lijigang/ljg-skills) | 8.0k | 26 | MIT |  |
| [eugeniughelbur/obsidian-second-brain](https://github.com/eugeniughelbur/obsidian-second-brain) | 5.8k | 1 | MIT | Persistent memory for Claude Code, Codex and 6 other AI agents, stored as plain markdown in your Obsidian vault. New: Crew, one shared logb… |
| [breferrari/obsidian-mind](https://github.com/breferrari/obsidian-mind) | 5.6k | 8 | MIT | A self-organizing Obsidian vault that gives AI coding agents persistent memory. |
| [DenisSergeevitch/ex-ussr-kinship-research](https://github.com/DenisSergeevitch/ex-ussr-kinship-research) | 3.7k | 1 | MIT | Evidence-first genealogy skill for AI agents (Codex, Claude Code): church books, civil, military, deportation and repression records across… |
| [heyitsnoah/claudesidian](https://github.com/heyitsnoah/claudesidian) | 2.6k | 20 | MIT |  |
| [ballred/obsidian-claude-pkm](https://github.com/ballred/obsidian-claude-pkm) | 1.9k | 13 | MIT | A complete starter kit for an Obsidian + Claude Code personal knowledge management system. |
| [tjboudreaux/cc-thinking-skills](https://github.com/tjboudreaux/cc-thinking-skills) | 1.8k | 28 | MIT | 28 eval-informed mental models and critical-thinking skills for Claude Code, GitHub Copilot, Codex, Cursor, and other Agent Skills-compatib… |
| [homeassistant-ai/skills](https://github.com/homeassistant-ai/skills) | 1.1k | 3 | MIT | Home Assistant skills for agents |
| [komal-SkyNET/claude-skill-homeassistant](https://github.com/komal-SkyNET/claude-skill-homeassistant) | 987 | 1 | MIT | Claude Code skill to supercharge and manage all Home Assistant workflows |
| [huifer/WellAlly-health](https://github.com/huifer/WellAlly-health) | 984 | 19 | MIT | Ally-Health is an intelligent healthcare assistant that harnesses advanced AI technology and medical expertise to transform personal health… |
| [tfriedel/claude-office-skills](https://github.com/tfriedel/claude-office-skills) | 859 | 4 | NOASSERTION | Office document creation and editing skills for Claude Code - PPTX, DOCX, XLSX, and PDF workflows with automation support |
| [daman-ovo-0404/tarot-skill](https://github.com/daman-ovo-0404/tarot-skill) | 592 | 1 | NOASSERTION | AI 塔罗占卜 Agent Skill — 78 牌完整牌义、6 种牌阵、牌间关系理论体系、真随机抽牌脚本 |
| [ArtemXTech/personal-os-skills](https://github.com/ArtemXTech/personal-os-skills) | 554 | 8 | MIT | Claude Code skills for Obsidian |
| [m98/fluent](https://github.com/m98/fluent) | 536 | 12 | MIT | The AI Language Learning Kit for Claude Code and others |
| [makenotion/claude-code-notion-plugin](https://github.com/makenotion/claude-code-notion-plugin) | 534 | 13 | MIT | Connect Claude Code to Notion via this Plugin |
| [cablate/mcp-google-map](https://github.com/cablate/mcp-google-map) | 522 | 4 | MIT | 18 Google Maps tools and 3 Agent Skills for place search, routes, travel planning, and local SEO—via MCP or standalone CLI. |
| [pablo-mano/Obsidian-CLI-skill](https://github.com/pablo-mano/Obsidian-CLI-skill) | 469 | 1 | NOASSERTION | Obsidian Skill for Claude Code and other agents |
| [glebis/claude-skills](https://github.com/glebis/claude-skills) | 428 | 144 | MIT | Collection of Agent skills for enhanced AI workflows |
| [bevibing/socrates-skill](https://github.com/bevibing/socrates-skill) | 422 | 1 | MIT | Socratic method teaching skill for Claude Code — guides users to discover answers through questioning |
| [readwiseio/readwise-skills](https://github.com/readwiseio/readwise-skills) | 337 | 12 | NOASSERTION | Agent skills for your Readwise and Reader data, powered by the Readwise MCP server/CLI. Triage your inbox, quiz yourself on what you've rea… |
| [curiositech/some_claude_skills](https://github.com/curiositech/some_claude_skills) | 304 | 192 | MIT | Claude skills that make my life easier. |
| [lyndonkl/claude](https://github.com/lyndonkl/claude) | 221 | 277 | MIT | Agents, skills and anything else to use with claude |
| [WenyuChiou/zotero-skills](https://github.com/WenyuChiou/zotero-skills) | 84 | 1 | MIT | Dual-API Zotero CRUD skill (local read + Web write): search, create, tag, notes, duplicate merge, and reliable Windows PDF attachment. |
| [jykim/claude-obsidian-skills](https://github.com/jykim/claude-obsidian-skills) | 53 | 22 | MIT | Claude Skills for Obsidian Vault Management |
| [terkelg/anki-markdown](https://github.com/terkelg/anki-markdown) | 48 | 1 | MIT | Anki add-on for Markdown notes with syntax highlighting powered by Shiki |
| [seandavi/lifeos-template](https://github.com/seandavi/lifeos-template) | 47 | 12 | NOASSERTION | An opinionated, agentic life-OS for Claude Code — a markdown vault with daily/weekly/quarterly review skills baked in. Includes the feedbac… |

### 11-mega-collections: Mega collections and directories

Huge aggregations and curated link lists. Big to clone: fetch only what you need.

| Repo | Stars | Skills | License | What it is |
|---|---:|---:|---|---|
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | 330.8k | 332 | MIT | The agent harness performance optimization system. Skills, instincts, memory, security, and research-first development for Claude Code, Cod… |
| [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) | 82.4k | 864 | NOASSERTION | A curated list of awesome Claude Skills, resources, and tools for customizing Claude AI workflows |
| [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) | 61.0k | 0 | NOASSERTION | Curated link list of skills, hooks, commands and tools. |
| [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | 55.7k | 3976+ | MIT | 4,009+ reusable AI agent skills for Claude Code, Codex, Cursor and Gemini CLI. AAS Core adds local catalog discovery, agent-owned selection… |
| [vercel-labs/skills](https://github.com/vercel-labs/skills) | 45.5k | 3 | MIT | The `npx skills` installer CLI. |
| [VoltAgent/claude-code-skills](https://github.com/VoltAgent/claude-code-skills) | 38.7k | 0 | MIT | Curated link list (no SKILL.md files). |
| [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates) | 35.3k | 916 | MIT | Open-source registry and CLI for Claude Code components: agents, commands, skills, hooks, MCPs, settings and mods |
| [agentskills/agentskills](https://github.com/agentskills/agentskills) | 28.5k | 0 | Apache-2.0 | The open Agent Skills specification. |
| [composio-community/awesome-codex-skills](https://github.com/composio-community/awesome-codex-skills) | 17.7k | 880 | NOASSERTION | A curated list of practical Codex skills for automating workflows across the Codex CLI and API. |
| [travisvn/awesome-claude-skills](https://github.com/travisvn/awesome-claude-skills) | 16.2k | 0 | NOASSERTION | Curated link list. |
| [mohitagw15856/pm-claude-skills](https://github.com/mohitagw15856/pm-claude-skills) | 1.7k | 1897 | MIT | 1,868 professional Agent Skills for Claude, Claude Duet, ChatGPT, Gemini, Cursor & Codex: PRDs, postmortems, leases, medical bills, payroll… |
| [aiskillstore/marketplace](https://github.com/aiskillstore/marketplace) | 518 | 4822+ | NOASSERTION | Security-audited skills for Claude, Codex & Claude Code. One-click install, quality verified. |
| [secondsky/claude-skills](https://github.com/secondsky/claude-skills) | 263 | 151 | MIT | Production-ready skills for Claude Code CLI - Cloudflare, React, Tailwind v4, and AI integrations |
| [patricio0312rev/skills](https://github.com/patricio0312rev/skills) | 66 | 154 | MIT | Comprehensive library of +100 production-ready development skills covering every aspect of modern software engineering. From project setup… |

## Licenses

Every submodule keeps its upstream license; check it before redistributing anything from it.
`NOASSERTION` means GitHub could not detect a standard license: treat it as all rights reserved
unless the repo says otherwise. The scripts and docs in this hub are MIT.
