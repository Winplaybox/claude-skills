# WinPlayBox Agent Skills

Agent skills by [WinPlayBox](https://winplaybox.in). Each skill is a standard `SKILL.md` folder under [`skills/`](skills/), so the same file works in Claude Code, Codex, Cursor, Gemini CLI, Antigravity, GitHub Copilot and any other agent that reads [Agent Skills](https://agentskills.io).

## Install

### Any agent (one command)

Uses the open [`skills`](https://skills.sh) CLI. It detects the agents on your machine and installs into each one.

```bash
npx skills add Winplaybox/claude-skills
```

Pick agents or install globally:

```bash
npx skills add Winplaybox/claude-skills -a codex -a cursor -a gemini-cli -g
```

Pick single skills:

```bash
npx skills add Winplaybox/claude-skills --skill yt-script --skill yt-package
```

### Claude Code

```
/plugin marketplace add Winplaybox/claude-skills
/plugin install github-skill-scout@winplaybox-skills
/plugin install youtube-creator@winplaybox-skills
/plugin install free-ai-animation-stack@winplaybox-skills
/plugin install apple-design@winplaybox-skills
/plugin install mobile-native@winplaybox-skills
```

Install only the plugins you want. `youtube-creator` bundles all 14 YouTube skills. On Claude Code 2.1.275 or later one line also works, for example `/plugin install youtube-creator --marketplace winplaybox/claude-skills`.

### Codex

```bash
codex plugin marketplace add Winplaybox/claude-skills
codex plugin add winplaybox-skills@winplaybox-skills
```

### Gemini CLI

```bash
gemini extensions install https://github.com/Winplaybox/claude-skills
```

### Cursor

```bash
npx skills add Winplaybox/claude-skills -a cursor
```

Or in Cursor: **Customize > From GitHub Repository** and paste `https://github.com/Winplaybox/claude-skills`.

### Antigravity

```bash
agy plugin install https://github.com/Winplaybox/claude-skills
```

Antigravity App and IDE: `npx skills add Winplaybox/claude-skills -a antigravity`.

### Manual

Copy any folder under `skills/` (for example `skills/yt-script/`, with its scripts) into your agent's skills folder, for example `~/.claude/skills/`, `~/.agents/skills/` (Codex, Gemini CLI, Cursor) or `.agents/skills/` in a project.

## Skills

18 skills in 5 Claude Code plugins. Codex, Gemini CLI, Cursor and Antigravity install all of them as one `winplaybox-skills` plugin.

### github-skill-scout

| Skill | What it does |
|---|---|
| **github-skill-scout** | Asks FREE or PAID, then searches GitHub for the best agent skills, plugins and MCP servers for your task, checks stars, updates, license and cost, and gives a ranked comparison table. It never installs anything. |

> Find me the best free skills for Flutter

### youtube-creator (14 skills)

| Skill | What it does |
|---|---|
| **yt-script** | Video script from a raw idea: hook options off 21 formulas, scored, then the full spoken script with retention beats. |
| **yt-package** | Title and thumbnail written and linted as one pairing (truncation, duplication, vagueness). |
| **yt-seo** | Description, tags and search text aimed at the query a real person types. |
| **yt-chapters** | Chapters from a transcript, validated against YouTube's rules so they render. |
| **yt-shorts** | Finds self-contained Shorts inside a long video and writes them. |
| **yt-retention** | Reads a Studio audience-retention export, finds where viewers leave, says what to change. |
| **yt-viral** | Ranks niche videos by how far each beat its own channel's median, then names the formula. |
| **yt-audit** | Channel audit (packaging, consistency, first 15 seconds) that ends in one fix. |
| **yt-plan** | Week or month upload plan sized to your real hours. |
| **yt-comment** | Triages comments and drafts replies in the creator's voice. |
| **yt-edit** | Edit decision list from a raw transcript: dead air, filler and retakes with timecodes. |
| **yt-create** | All-in-one writing skill: script, packaging, SEO, chapters and Shorts modes. |
| **yt-analyze** | All-in-one analysis skill: retention, viral research and audit modes. |
| **yt-workflow** | All-in-one operations skill: upload plan, comment replies and edit list modes. |

All of them answer in the user's language, including Hindi and Hinglish. The Python helpers (`hookscore.py`, `title.py`, `chapters.py`, `deadair.py`, `retention.py`, `swipe.py`) are plain Python 3 with no dependencies.

### free-ai-animation-stack

| Skill | What it does |
|---|---|
| **free-ai-animation-stack** | Zero-budget pipeline for Shorts and Reels that look like real 2D/3D animation: consistent characters, moving scenes, voice cloning, lip-sync, edit, using only free tools whose terms allow a monetized channel. |

### apple-design

| Skill | What it does |
|---|---|
| **apple-design** | Apple's interface and fluid-motion principles for the web: gestures, springs, sheets, translucent materials, typography, reduced motion. |

### mobile-native

| Skill | What it does |
|---|---|
| **mobile-native** | Makes a web app feel native on phones: sticky hover, tap flash, 100vh bug, input zoom, laggy taps, safe areas, carousels, theme-color. |

## Repo layout

| Path | Used by |
|---|---|
| `skills/<name>/SKILL.md` | Every agent (single source of truth) |
| `plugins/<plugin>/` | Claude Code plugins: one self-contained folder per plugin (`.claude-plugin/plugin.json`, README, LICENSE, icon, and copies of its skills). This is the folder to submit to the Claude plugin directory |
| `.claude-plugin/marketplace.json` | Claude Code marketplace (points at `plugins/<plugin>`) |
| `scripts/plugin-skills.json` | Which skills go into which Claude plugin |
| `plugin.json` | Agent Plugins standard (Codex, Cursor, Antigravity) |
| `.agents/plugins/marketplace.json` | Codex marketplace |
| `.cursor-plugin/` | Cursor plugin and marketplace |
| `gemini-extension.json` | Gemini CLI extension |

To change or add a skill:

1. Edit or create `skills/<name>/SKILL.md`.
2. For a new skill, add its name to a plugin in `scripts/plugin-skills.json` (for a new plugin, also add a `plugins/<plugin>/` folder with `.claude-plugin/plugin.json`, `README.md`, `LICENSE` and an entry in `.claude-plugin/marketplace.json`).
3. Run `python3 scripts/sync-plugins.py` and commit. CI fails if `plugins/` is out of date.

Codex, Gemini CLI, Cursor and Antigravity read `skills/` directly.

## Credits and license

MIT. Some skills are adapted from other MIT-licensed work, and each of those folders keeps its own `LICENSE` with the original copyright:

- `yt-*` skills: adapted from [Jakeschincariol/youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill), Copyright (c) 2026 Jake Schincariol
- `apple-design`, `mobile-native`: adapted from [emilkowalski/skills](https://github.com/emilkowalski/skills), Copyright (c) 2026 Emil Kowalski

Everything else: Copyright (c) 2026 WinPlayBox, see [LICENSE](LICENSE).
