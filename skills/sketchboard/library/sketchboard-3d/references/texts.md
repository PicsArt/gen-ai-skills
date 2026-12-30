# The texts: what each character does and says, and the place

## Contents

- What stands below the line
- How they take it
- The place plays along
- What they say
- A text the user changed

## What stands below the line

The texts stand beside the characters on the board while the 3D plays, and they go into the words for the video model. Write them from
the user's words and the times in `moves`, below the list after a line `---`. **In English, whatever language the user writes in:** `what:`
and every line. Only what somebody says stays in its own language, word for word.

```text
---
what: @ada sits on the bed and tells @jon to take the umbrella, and he walks away without it.
ada
0.2-2 says "Take the umbrella." | sits on the bed, leans towards @jon and says "Take the umbrella."
3.7-5 watches him go | watches @jon go, and her hands close in her lap
jon
1-3 looks at her, then down | looks at @ada, then down at the floor
3.2-5 walks away | turns and walks away from @ada
```

- **`what:`** is the user's words in clean English, and never missing: one sentence, in a scene with several actions one for each, all in this one line.
  Spelled right, nothing added, nothing left out, no quotes, at most 240 letters, in a clip longer than 10 seconds 25 for each second. Somebody speaks in them: "and tells @jon that the train is gone"; the words themselves stand only in the line of
  the one who says them. When they can't be told in other words without guessing ("Not yet."), "and speaks" is enough.
  A name isn't explained again ("winds up @tick", never "winds up the clock, @tick"): the board puts the name in itself, with
  its "the": "turns to @kettle", never "turns to the @kettle".
- **A line:** from-to in seconds of the clip, then two to five words, at most 28 letters, the verb first. Behind `|` the full
  text, only when there is more to say: one sentence, and it too begins with what they do ("turns their eyes to @father", never "their
  eyes go to @father"). Characters are `@key`.
- **How many:** everybody in the clip has a line, also who only listens, waits or looks on. Without one the video model hears that they
  stay where they are, and they stand there like wood. Up to 6 seconds: what they do and one reaction for each, at most. A longer scene:
  the same again for each further action, for whom it concerns. One at a time for each, a second or longer; shorter things go together.
- **What they do:** the user's words, in their order, and what the 3D shows for them, in the plainest word. Who sits, kneels or lies at
  the start says so in their first line, and on what. A small thing somebody takes or puts down is in their line too.
- **What changes in the clip** has its state before it in the first line of whoever it is ("stands still, eyes closed"), or of the place
  ("the lamp over the table is on"). Without it the video may begin with the change already there.
- **Nothing new happens.** No event, object, spoken word, touch or leaving that the user's words don't have, and no reasons. Not sure how,
  or with what: the plainer word.

What the lines leave out and the 3D shows (somebody lies, a door opens) the script adds and reports in `putIn`.

## How they take it

When somebody does or says something that concerns another one in the clip, one sees it on the other one.

- **First what causes it, then the reaction**, about half a second later, never before it. The cause is over when the reaction begins, and each
  has a line of its own, in this order: "the shelf comes down" ends at 2.4, "jumps back" begins at 2.9. **After a spoken line it needs a second
  or more:** begin the line early enough, or make the clip a second longer when the user gave no length.
- **Write what one sees, the verb first:** where they look, and one sign of the face, the hands or the body: "looks at @ada, then down at
  the floor", "smiles a little, eyes on @jon". Never only the name of a feeling ("is sad"), never what isn't there ("isn't angry"): the
  video model shows the word it reads. Plain words, no strong ones ("furious", "eyes blaze").
- **Seen from far away** one hardly sees a face: write the reaction for the head or the body there ("turns his head to @ada", "takes a step
  back"). Close up it may be the eyes or the brows.
- **Held in is the rule.** Open only when the user's words or the action open it. Or in the one clip the story builds up to: there
  the face shows it openly.
- **While somebody speaks, the others keep their mouths closed:** eyes, brows, hands or the body show how they take it, never an open
  mouth.
- **It comes from the story.** Before the first texts of a film read the whole `story` and everybody's `part` in `facts`, and for every clip
  the words of the clip before and after it: who they are to each other and what just happened decide how they take it. When the story
  leaves it open: attentive, eyes on the one who acts.
- **What the user says about it counts first**, and exactly.
- **In the list only the head or the body turns** (`gaze`, `turn`), at the same second. A face, a hand, a breath stay in the words.
- Animals and things react too: a dog's ears and tail, a spoon's eyes and mouth. A thing without a face leans, turns or stops.

## The place plays along

Two kinds, and only where it fits:

- **What somebody does lands on something.** It stands in the same line, as one event: "slams the door, and the picture on the wall
  shakes", "sets the cup down, and the spoon in it rattles". One thing, and only after something that has a force. Who only listens
  moves nothing.
- **What the place does by itself** has lines of its own: rain, wind, a light that goes out, people far behind. They stand
  under the key of the place this 3D shows, `place` in the answer without a number at its end:

```text
kitchen
0-4 rain on the window | rain runs down the window
0-2.4 the lamp is on | the lamp over the table is on
2.4-3.4 the lamp goes out | the lamp over the table goes out
```

- It comes from the user's words, the story or the place's `look`. They say nothing: no line, or one quiet thing that such a place
  always has (steam over a pot, guests far behind in a cafe). **Never weather, a light or an event that nobody told.**
- **A state needs no line** ("the lamp is on"): what only stays as it is belongs to the place's `look`,
  unless it changes in this clip.
- Each line names what it is about, "the lamp goes out", not "goes out". Two may go on at the same time. A place never speaks: no
  quotes, no words of somebody.
- The characters take it in like anything else that happens: first the lamp goes out, half a second later somebody looks up.
- **A thing of blocks that moves by itself** (a train, a door): the board says it with a plain sentence of its own, "The train moves
  away." A line of the place that names it, "the train rolls out of the station", and begins when it begins to move, takes that
  sentence's place.
- Nothing new is drawn for it in the 3D. A place needs no line, and `quiet` never names it.

## What they say

The 3D has no sound: the words stand over the character's head.

- In quotes, or as `Jon: Wait!`, the user's words are kept word for word, one line each, at the second somebody says them. Two
  characters speak one after the other. With something else: `0.4-3 runs up to @ada | runs up to @ada and says "Wait for me!"`.
  What is said stands at the end of its line.
- "They talk about the water tower", without words: two to four short lines of yours that fit the time, plain, with nothing new for
  the story, and `note` says that the lines are yours. The same when somebody reads aloud, sings or tells something: one or two lines. Nothing about talking: nobody says anything.
- **A line ends before the cut**, about half a second, and the picture shows who speaks. The cuts are `from` of the `cams` in the version that
  plays (`cameras/<id>`); a clip without a version has none. When it can't be so, the text says where the voice is: `is only heard from outside the picture and says
  "Wait!"`. Such a one is a character like the others, in `who`, and in the 3D stands behind the wall or far outside: `camera(without='boy')`
  makes the picture without them.
- Letters divided by 14 are the seconds it takes. More words than time: build it all the same, the first line begins at 0.
- Who talks to whom stand 80 to 110 cm apart, turned to each other, with both heads in the picture as long as they speak. Their
  faces count more than a thing they look at.

## A text the user changed

The board asks with a document `edits/t…`: who, from, to, and the new words. Does it say something the 3D shows, a figure that
stands, walks, turns, sits or lies: another place, way, time or order? (A row in `edits/w…` with `act` is always built: changes.md, "An action".)

- **No, only how** (with which hand, how hard, a feeling, what they say): the words are enough. Save it as
  `{"state": "ready", "only": "words", "say": "<two to five words, at most 28 letters>", "doneAt": <ms>}`. The line stands in `lines` too: its
  sentence goes with this save, as `told`. That is what the AI video gets, without it the change is missing there. Nothing but speech
  is not in `lines` and needs none.
- **Yes, or it has `show`:** claim it, change those seconds in the list and nothing else, and build the next number with the text's
  document in `edits` of the job and its `on` as `on`, so that their words stay word for word. Afterwards everybody
  is again where the list had them.
  It counts at once, for every version that plays the 3D it was changed in, and in the AI text too; Undo at the line takes it back.
  Then save, together: the file into `builds/<clip>`, its `told`, and here `{"state": "ready", "only": "3d", "now": "c2-2", "say": "…",
  "doneAt": <ms>}`. It needs another length: changes.md, "A wish may change how long the clip is".
- **It can't be shown** (a hand, a kick): the first answer.
