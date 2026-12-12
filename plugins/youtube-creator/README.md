# YouTube Creator

A Claude Code plugin by [WinPlayBox](https://winplaybox.in).

Fourteen skills that cover a YouTube creator's weekly work: scripts with scored hooks, title and thumbnail packaging that is linted as one pair, description and tag SEO, chapters that follow YouTube's rules, Shorts found inside long videos, audience-retention analysis from a Studio export, viral research against a channel's own median, a full channel audit, an upload plan sized to your real hours, comment replies in your voice and an edit decision list from a raw transcript. Every skill answers in the user's language, including Hindi and Hinglish.

| Skill | What it does |
|---|---|
| yt-script | Script from a raw idea, with scored hook options |
| yt-package | Title and thumbnail written and linted together |
| yt-seo | Description, tags and search text |
| yt-chapters | Chapters validated against YouTube's rules |
| yt-shorts | Finds and writes Shorts inside a long video |
| yt-retention | Reads a retention export and says what to change |
| yt-viral | Ranks niche videos against their channel median |
| yt-audit | Channel audit that ends in one fix |
| yt-plan | Week or month upload plan |
| yt-comment | Comment triage and reply drafts |
| yt-edit | Edit decision list from a transcript |
| yt-create, yt-analyze, yt-workflow | All-in-one versions of the above |

## Install

In Claude Code:

```
/plugin marketplace add Winplaybox/claude-skills
/plugin install youtube-creator@winplaybox-skills
```

Other agents (Codex, Cursor, Gemini CLI, Antigravity) can install the same skills from the [repository README](https://github.com/Winplaybox/claude-skills#install).

## What it runs and sends

This plugin contains only skill instructions, plus small Python 3 helper scripts with no dependencies (`hookscore.py`, `title.py`, `chapters.py`, `deadair.py`, `retention.py`, `swipe.py`) that a skill may ask Claude to run on text or CSV files you provide. The scripts read local files only and make no network calls. It has no hooks, no MCP servers and no background processes, it does not send data anywhere on its own, and it does not change Claude's permission settings. Anything it looks up or creates happens through the tools you already allow in your session.

## License

MIT, see [LICENSE](LICENSE). Adapted from [Jakeschincariol/youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill) (MIT License, Copyright (c) 2026 Jake Schincariol). Each skill folder keeps the original `LICENSE`.

Source of truth: the skills are edited in [`skills/`](../../skills) at the repository root and copied here by `scripts/sync-plugins.py`.
