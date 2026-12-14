---
name: open-picsart-app
description: Open Picsart beside the conversation - the user's recent files, their Picsart Drive, the AI tools, and where to start a film or a motion design video - on a yes to one closed question, or straight away when a use case says so. Use when a use case opens Picsart or offers to open it, such as during setup.
---

# Open Picsart

Picsart opens beside the conversation: the user's recent files, their Picsart Drive, the AI tools,
and where to start a film or a motion design video. It opens on a yes to the question below, or
straight away when the use case says so.

ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says): "1. Open Picsart" / "2. Not now".

A use case that says to open Picsart straight away skips this question and goes to On 1.

- **On 1:** call `picsart_workspace_open` with `{}`. It takes no input and charges nothing. Say in
  one line what they can do there.
- **On 2:** go on with the use case.
- **The call fails:** say in one line that Picsart could not open right now, and go on. Never
  retry it in the same turn.

## Skills inside this plugin
This plugin keeps its supporting skills inside its folder, not as separate skills. When these instructions say to load, read or follow a supporting skill, read its guide at the path listed below (GUIDE.md, never SKILL.md; the path is relative to this file's folder) and use the files beside it as that skill's own; each guide's own map works the same way. Never search the skill list for them.

