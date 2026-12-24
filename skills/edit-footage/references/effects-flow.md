# The effects job

Effects or motion graphics added to the user's own finished video, which stays whole: its length,
order, pace and shape. It is the job when the user asks for effects on their video and not for it to
be edited, cut, shortened or recut, or asks for a reel but to keep the whole video uncut. Never ask
whether to cut. Otherwise a reel or any editing asked for is a cut job, with the effects added at its
build.
After a reel delivered here, the video is that delivered cut (its scene or its export), never a recut
of the raw footage, unless the user gives a new video to put the effects on; a reel sent as an example
only guides them.

The effects job keeps no project record: it runs intake, build, check, review and deliver in one go,
and delivers the draft the user approved.

1. **Intake.** Probe the video, and transcribe its speech only when an effect's place or text depends
   on the words, or it must avoid speech, as slow motion does, since that charges credits, as the
   footage-analysis skill says: for a
   delivered reel's scene, its rendered export, while the build uses the scene. A video on this
   computer goes up as a proxy, as the edit-on-your-computer skill says, and only on the user's yes
   its full-resolution copy, swapped in for the export as that skill's export says; never a conform,
   which would drop the effects. Say the job
   back in one line, with the effects and where each goes.
   ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) for what only the user has, all in one question: the video, and any comment, handle, name,
   song or figure an effect shows that the video does not say. With no answer, leave the part empty or
   put a plain stand-in (`@yourname`, `Song title`) and say so in that line; never one that looks real.
2. **Build.** The video goes in whole, never reframed to 9:16 unless the user asks. Each effect goes at a
   time or on an action the user gives; else on the words it matches, else on the on-screen action it
   matches, else on a shot change (`picsart_media_segment_shots`), else spread evenly through the
   video. Design them as the motion-design-craft skill says. Animate them
   as the motion-pattern-library skill says. A reel sent along only shows which effects to use and
   when: none of its length, cut, layout or pace.
   Place every template as a `scene_ref` with `fit: "none"`: its `anchor` the template point its command
   gives, else the centre of what it draws, its `position` where that point goes in the frame. Brought in
   inline, a template of another size is fitted to the frame and centred, often on the face.
   To keep off the face, read its box from a contact sheet of the effect's window; where the person or
   the camera moves, follow that box with `picsart_media_track_motion`.
   For a filmed hand touching a graphic, use motion-tracking-from-video's **Hand contact**
   on the uncut take. Bring forward only the parts that cross the graphic.
   A label's arrow, an editing timeline, chat bubbles and a checklist are layers from
   `scripts/effect_layers.py` (`arrow`, `timeline`, `bubbles`, `checklist`; `--help` lists the options):
   an arrow's `--until` is its still's end, a timeline's `--arrive` the second of its word, and a second
   one in a video takes its own `--id`.
   Where scripts cannot run, all four come from `references/effects-by-hand.md`.
   Anything behind the person goes under a cut-out of them, as motion-pattern-library's "Anything behind the person" reference says.
   That placement applies only when the whole person belongs in front.
3. **Check.** The independent check (QC in SKILL.md's flow) judges the effects only: on their words or
   times, legible, inside the safe zones, and the video otherwise unchanged.
   Include quality-review's **Contact and occlusion** check for each such action. Check frames with
   `picsart_scene_contact_sheet`, never an export, which can land in the user's Drive.
4. **Review and deliver**, as SKILL.md's 11 and 13 say, in the video's own shape, with no map or critic
   panel: deliver the draft the user approved, once the check passed.
