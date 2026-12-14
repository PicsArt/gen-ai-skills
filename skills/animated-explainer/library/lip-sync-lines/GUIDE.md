---
name: lip-sync-lines
description: Make a rigged character's mouth move on its spoken lines - word timings for each line from the voice, one combined transcript per character per scene, one viseme lip-sync preset on that character's rig layer, and a rig without the viseme mouth set named to the user. Use when a character in a scene speaks on screen, in a story or an explainer with a host.
---

# Lip-sync a character's lines

Lip-sync comes after the picture is proven: the shots are timed silent from estimated line lengths, and the voice and the lip-sync are made only once the user accepts the first render. When the real line lengths arrive, the slot grows and you say so; a line is never cut to fit. A rigged scene's slot can always grow; only when its length is fixed (a length the user set) is the line shortened and its voice made again instead.

A speaking character has one voice.
Cast it as voice-over-generation says.

Get each line's word timings with `picsart_media_transcribe`, passing `text` the line you sent to text-to-speech: recognition mishears short lines ("Mine!" as "Nein!") and can return nothing for a one-word line, and with `text` the result is that script on the timing of the speech heard.

Combine all of one character's lines in a scene into one transcript at their scene-relative times, then apply `picsart_scene_apply_preset` once with `preset: "lipSync:visemes"` on that character's rig layer, for its own lines only (`speaker`), with the transcript and the rig's `visemes` in `params`. Applying it again replaces the mouth tracks, so a second line applied alone would erase the first.

A call for one line on a part-sheet rig: `scene` the shot it keys, `audio` its voice layer, `transcript` the `segments` exactly as `picsart_media_transcribe` returned them (never the bare text), and `visemes` the face's five vowels plus `speech` (a rig with mouth drawings instead takes `mouthShapes`). It has no `speaker`: that keeps only segments tagged `speaker:<name>`, and one line's transcript has no tag:
`{"scene":"<the shot's sceneUrl>","preset":"lipSync:visemes","layerId":"prince","params":{"audio":"line-1","visemes":["aa","ih","ou","ee","oh","speech"],"transcript":{"segments":[{"start":0,"end":1.2,"text":"Look, a rose!","words":[{"text":"Look","start":0,"end":0.3},{"text":"a","start":0.4,"end":0.5},{"text":"rose","start":0.6,"end":1.1}]}]}}}`

Apply it with `audio` naming the scene's voice layer. If the first call answers `status: "pending"` (the audio is still being analysed), call it again with `analysisJob` set to the id it returned.

A rig without the viseme mouth set is named to the user ("X can't lip-sync"), and its lines become narration.

A mouth that does not move on its line is a lip-sync that was not applied: apply it again.

## Skills inside this plugin
This plugin keeps its supporting skills inside its folder, not as separate skills. When these instructions say to load, read or follow a supporting skill, read its guide at the path listed below (GUIDE.md, never SKILL.md; the path is relative to this file's folder) and use the files beside it as that skill's own; each guide's own map works the same way. Never search the skill list for them.
- `voice-over-generation`: `../voice-over-generation/GUIDE.md`
