# Mobile Native

A Claude Code plugin by [WinPlayBox](https://winplaybox.in).

Makes a web app feel native on phones. It fixes the problems people notice first on mobile web: sticky hover states, the grey tap flash, the 100vh bug, inputs that zoom the page, laggy taps, notches and safe areas, swipe carousels and the browser theme colour. Each fix comes with the reason it happens and copy-ready CSS or JavaScript, so you can apply it to an existing site without a rewrite.

## Install

In Claude Code:

```
/plugin marketplace add Winplaybox/claude-skills
/plugin install mobile-native@winplaybox-skills
```

Other agents (Codex, Cursor, Gemini CLI, Antigravity) can install the same skills from the [repository README](https://github.com/Winplaybox/claude-skills#install).

## What it runs and sends

This plugin contains only skill instructions. It has no hooks, no MCP servers and no background processes, it does not send data anywhere on its own, and it does not change Claude's permission settings. Anything it looks up or creates happens through the tools you already allow in your session.

## License

MIT, see [LICENSE](LICENSE). Adapted from [emilkowalski/skills](https://github.com/emilkowalski/skills) (MIT License, Copyright (c) 2026 Emil Kowalski). The skill folder keeps the original `LICENSE`.

Source of truth: the skills are edited in [`skills/`](../../skills) at the repository root and copied here by `scripts/sync-plugins.py`.
