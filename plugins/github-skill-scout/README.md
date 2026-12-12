# GitHub Skill Scout

A Claude Code plugin by [WinPlayBox](https://winplaybox.in).

Finds, verifies and ranks the best AI agent skills, plugins and MCP servers on GitHub for the task you describe. It first asks whether you want free tools, paid tools or both, and which agent or platform you use. Then it searches GitHub, checks stars, recent activity, license and cost, and returns a ranked comparison table with install notes. It never installs anything for you, so you stay in control of what goes onto your machine.

Example prompt:

> Find me the best free skills for Flutter

## Install

In Claude Code:

```
/plugin marketplace add Winplaybox/claude-skills
/plugin install github-skill-scout@winplaybox-skills
```

Other agents (Codex, Cursor, Gemini CLI, Antigravity) can install the same skills from the [repository README](https://github.com/Winplaybox/claude-skills#install).

## What it runs and sends

This plugin contains only skill instructions. When it searches, it reads public GitHub pages and APIs through the search and fetch tools your session already has. It has no hooks, no MCP servers and no background processes, it does not send data anywhere on its own, and it does not change Claude's permission settings. Anything it looks up or creates happens through the tools you already allow in your session.

## License

MIT, see [LICENSE](LICENSE).

Source of truth: the skills are edited in [`skills/`](../../skills) at the repository root and copied here by `scripts/sync-plugins.py`.
