---
description: "A comment you answer pops up as a reply sticker"
argument-hint: "[your video, the comment and who wrote it]"
---

Load the `edit-footage` skill first and run its use case, starting from this preset: the comment the person answers shows as a reply sticker: a white card with `Reply to @name's comment` in small grey over the comment in dark. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from `scene://ui-card` drawn at its own size (`fit: "none"`), text only (`imageOpacity` 0, `textTop` about 66, `titleSize` about 30 in grey, `bodySize` about 44), about 700 by 200 on a 1080-wide frame, widened to fit the comment on its one line (about 20 px a character plus 96 for its padding) up to the frame's width less 80, a longer comment shortened with …, over the chest, never the face, from the start of the answer until its point is said, at least 2 to 3 s; the comment and the handle are the user's, never invented.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
