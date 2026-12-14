---
name: assets
description: Open the Picsart Assets panel on what the user made - videos, images, audio, characters and places from films and cartoons, saved cartoon scenes, film props and projects, newest first. Use for "show my assets", "my film characters" or the assets panel. Not for Drive folders or choosing a film's references.
metadata:
  title: Browse assets
  short-description: See your videos, images, audio, characters and films
  argument-hint: '[videos | images | audio | characters | scenes | props | a film]'
  starter-prompt: Show my Picsart assets.
---

# Browse assets

Read picsart-video-rules first. One job: open the Assets panel on what the user asked to see.
Nothing here charges credits.

| Stage | Gate | Skills |
|---|---|---|
| 1. Open the panel | ASK | — |
| 2. One line | — | — |

## 1. Open the panel

Call `picsart_asset_show`, read-only and free:

- **While a film or a series is being made here:** call it with that film's project folder uid
  (its `projectFolderUid`) as `projectUid`, with no `type`, unless they name another film or ask
  for all their assets. The panel
  opens on the film: a tab named after it, with the film's characters, videos, locations, props
  and audio under it, and every other kind one press away.
- **Nothing named:** call it with `{}`. Every kind opens, one tab per kind.
- **One kind named:** call it with `type`: `video`, `image`, `audio`, `character`, `prop`, or
  `project` for their films or projects. Characters are the film's and the cartoon's together.
  For places, a film's or a cartoon's, call it with `type: "location"`: they are not in the
  panel that opens with `{}`. For their saved cartoon scenes and episodes, call it with
  `type: "scene"` and never a `projectUid`, even when they name a film: scenes belong to no film,
  and they are not in the `{}` panel either.
- **A film named:** call it with `{ "type": "project", "pageSize": 128 }` first. Find the film by
  its name among the projects it returns; while none fits and the reply says `hasNext`, call it
  again with the next `page`. Then call it with that project's `uid` as `projectUid`, and with
  `type` too when they asked for one kind of that film ("the characters of the garage film").
  When two films fit the name, ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) which one, with their names as the options. When no page
  has it, say in one line that no film has that name, and stop.

Give a `projectUid` only as a `type: "project"` reply gave it, or as the project folder of the
film being made: the panel refuses any other folder.
When the tool says the user is not signed in, or that Drive is unavailable, say so in one line.

This panel is for looking. A saved cartoon character, place or scene the user picks here comes back
with its `library:<id>`, to place it in a scene. Browsing Drive folders is `picsart_drive_list`, reading a film's
assets for a generation is `picsart_asset_list`, and reading the user's other saved scene
documents (templates, looks…) is `picsart_scene_library_list`, which shows nothing: each item's
`libraryId` and `sceneUrl` open with the scene tools or go to `picsart_scene_apply_preset`
(`library:<id>`) or `picsart_scene_apply_template`.

## 2. One line

The panel already shows every file. Say in one short sentence what is open ("Your film characters
are open."), and never list the files back, by name or by count.

## Skills inside this plugin
This plugin keeps its supporting skills inside its folder, not as separate skills. When these instructions say to load, read or follow a supporting skill, read its guide at the path listed below (GUIDE.md, never SKILL.md; the path is relative to this file's folder) and use the files beside it as that skill's own; each guide's own map works the same way. Never search the skill list for them.

