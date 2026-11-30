---
name: open-picsart-app
description: Open Picsart beside the conversation - the user's recent files, their Picsart Drive, the AI tools, and where to start a film or a motion design video - on a yes to one closed question, or straight away when a use case says so. Use when a use case opens Picsart or offers to open it, such as during setup.
user-invocable: false
---

# Open Picsart

Picsart opens beside the conversation: the user's recent files, their Picsart Drive, the AI tools,
and where to start a film or a motion design video. It opens on a yes to the question below, or
straight away when the use case says so.

ASK (with `picsart_ask`, found as picsart-video-rules says, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first; then your host's own question tool, such as AskUserQuestion; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says): "1. Open Picsart" / "2. Not now".

A use case that says to open Picsart straight away skips this question and goes to On 1.

- **On 1:** call `picsart_workspace_open` with `{}`. It takes no input and charges nothing. Say in
  one line what they can do there.
- **On 2:** go on with the use case.
- **The call fails:** say in one line that Picsart could not open right now, and go on. Never
  retry it in the same turn.
