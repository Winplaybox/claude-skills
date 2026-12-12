# Free AI Animation Stack

A Claude Code plugin by [WinPlayBox](https://winplaybox.in).

A zero-budget pipeline for Shorts and Reels that look like real 2D or 3D animation. It walks through consistent characters, moving scenes, voice cloning, lip-sync and the final edit, using only free tools whose terms allow use on a monetized channel. It tells you which tool to use at each step, what the free limits are, and where a watermark or licence term could hurt a channel, so you can plan a full video before spending anything.

## Install

In Claude Code:

```
/plugin marketplace add Winplaybox/claude-skills
/plugin install free-ai-animation-stack@winplaybox-skills
```

Other agents (Codex, Cursor, Gemini CLI, Antigravity) can install the same skills from the [repository README](https://github.com/Winplaybox/claude-skills#install).

## What it runs and sends

This plugin contains only skill instructions. It has no hooks, no MCP servers and no background processes, it does not send data anywhere on its own, and it does not change Claude's permission settings. Anything it looks up or creates happens through the tools you already allow in your session.

## License

MIT, see [LICENSE](LICENSE).

Source of truth: the skills are edited in [`skills/`](../../skills) at the repository root and copied here by `scripts/sync-plugins.py`.
