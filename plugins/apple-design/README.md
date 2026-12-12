# Apple Design

A Claude Code plugin by [WinPlayBox](https://winplaybox.in).

Brings Apple's interface and fluid-motion principles to the web. Use it when you build or review gesture-driven UI, spring animations, sheets, translucent materials, Apple-style typography or reduced-motion support. It explains the principle behind each pattern and gives concrete CSS and JavaScript guidance, so pages feel responsive and calm rather than decorated. This plugin is independent and is not affiliated with or endorsed by Apple Inc.

## Install

In Claude Code:

```
/plugin marketplace add Winplaybox/claude-skills
/plugin install apple-design@winplaybox-skills
```

Other agents (Codex, Cursor, Gemini CLI, Antigravity) can install the same skills from the [repository README](https://github.com/Winplaybox/claude-skills#install).

## What it runs and sends

This plugin contains only skill instructions. It has no hooks, no MCP servers and no background processes, it does not send data anywhere on its own, and it does not change Claude's permission settings. Anything it looks up or creates happens through the tools you already allow in your session.

## License

MIT, see [LICENSE](LICENSE). Adapted from [emilkowalski/skills](https://github.com/emilkowalski/skills) (MIT License, Copyright (c) 2026 Emil Kowalski). The skill folder keeps the original `LICENSE`.

Source of truth: the skills are edited in [`skills/`](../../skills) at the repository root and copied here by `scripts/sync-plugins.py`.
