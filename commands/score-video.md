---
description: "Get a hook and retention read on your short: the stop, the drops, fixes"
argument-hint: "[your video or its link, and where it will be posted]"
---

Read the packaged guide `${CLAUDE_PLUGIN_ROOT}/skills/edit-footage/library/quality-review/GUIDE.md` first and work as it says, starting from this preset: a hook and retention read of the user's own finished short, as the skill's Scoring a video the user brings says, changing nothing in the video. Get the video (the link they gave, or picsart_drive_upload_ask for a file), picsart_media_probe it, take its frames every 0.5 s with picsart_media_video_stills (free; a window at fps 2 with labels, one call per 29.5 s at most (0-29.5 s, then 29.5-59 s), since 60 stills is the limit; they are also the source stills) and, when it has speech, its words with picsart_media_transcribe (charged per started minute, so quote it as picsart-video-rules's SPEND says, in the same go-ahead). Run only the growth critic (critic-growth, or its brief), never the whole panel. Return the first-second stop, each predicted drop with its time, what would make a viewer save or send it, its length against the destination (a 9:16 short for a feed unless the user names one), and two or three concrete fixes with their times. Say plainly it is a judgement from the frames and words, not a data-backed prediction: no score, percentage, view count or chance of going viral. If you have picsart_media_describe_video, it charges credits on every call with no quote in advance: run it only when the picture carries what the words do not, after saying so and getting the go-ahead as the skill's SPEND says.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
