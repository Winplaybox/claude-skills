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

### Claude Code

```
/plugin marketplace add Winplaybox/claude-skills
/plugin install github-skill-scout@winplaybox-skills
```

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

Copy `skills/github-skill-scout/` into your agent's skills folder, for example `~/.claude/skills/`, `~/.agents/skills/` (Codex, Gemini CLI, Cursor) or `.agents/skills/` in a project.

## Skills

| Skill | What it does |
|---|---|
| **github-skill-scout** | Asks FREE or PAID, then searches GitHub for the best agent skills, plugins and MCP servers for your task, checks stars, updates, license and cost, and gives a ranked comparison table. It never installs anything. |

### Example

> Find me the best free skills for Flutter

It asks free or paid, the task and where you use it, then returns a top-10 table with score, "best for", install command and warnings.

## Repo layout

| Path | Used by |
|---|---|
| `skills/<name>/SKILL.md` | Every agent (single source of truth) |
| `.claude-plugin/marketplace.json` | Claude Code marketplace, `npx skills` |
| `plugin.json` | Agent Plugins standard (Codex, Cursor, Antigravity) |
| `.agents/plugins/marketplace.json` | Codex marketplace |
| `.cursor-plugin/` | Cursor plugin and marketplace |
| `gemini-extension.json` | Gemini CLI extension |

To add a skill: create `skills/<new-skill>/SKILL.md`, then add a matching entry to `.claude-plugin/marketplace.json`. The other agents pick it up from `skills/` automatically.

## License

MIT
