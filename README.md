# WinPlayBox Claude Skills

Claude Code plugins and skills by [WinPlayBox](https://winplaybox.in).

## Install

In Claude Code:

```
/plugin marketplace add Winplaybox/claude-skills
/plugin install github-skill-scout@winplaybox-skills
```

Or copy `plugins/github-skill-scout/skills/github-skill-scout/` into `~/.claude/skills/`.

## Skills

| Skill | What it does |
|---|---|
| **github-skill-scout** | Asks FREE or PAID, then searches GitHub for the best Claude skills, plugins and MCP servers for your task, checks stars, updates, license and cost, and gives a ranked comparison table. It never installs anything. |

### Example

> Find me the best free skills for Flutter

It asks free or paid, the task and where you use it, then returns a top-10 table with score, "best for", install command and warnings.

## License

MIT
