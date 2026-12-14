---
description: "Text messages pop up beside you as you tell the story"
argument-hint: "[your video and the messages]"
---

Load the `edit-footage` skill first and run its use case, starting from this preset: text messages pop up one by one beside the person as they tell the story. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from `scene://chat-bubble-stack` brought in inline with its backdrop and scrim layers removed, so the video shows, drawn at its own size (`fit: "none"`) with every bubble on one side of the person, never over the face, each message on the words it matches; `scene://message-thread`, or `scene://ai-chat-exchange` for a chat with an assistant, only as a full-screen cutaway.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
