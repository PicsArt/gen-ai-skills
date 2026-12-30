# Something built has to change

## Contents

- One line: camera, scene or look
- What to do with each
- A change of the 3D
- Built again for another reason
- Marks
- Again with another place

## One line: camera, scene or look

The user has one line under the pictures for every change. You decide what it means, do it, and say in one plain sentence what is
different now. They write short, fast and with mistakes: read what they mean, not what is spelled. Only a document with `act` isn't
sorted: "An action", below.

- **Camera:** how it is filmed. Nearer, farther, higher, lower, round, from the other side, over a shoulder, what somebody sees,
  follow, look at, start with, end on, hold, slower, shake. Nobody and nothing in the scene moves for it.
- **Scene:** who and what is there and what they do. Somebody stands, sits, walks, turns, comes in, goes out, or does it earlier,
  later or not at all. Something is there, is gone, stands elsewhere, is bigger.
- **Look:** what the plain 3D can't show: night, rain, fog, light, colours, clothes, faces, mood, sound.

How to tell:

1. Who has to do something? A character or a thing: scene ("the nurse sits down first", "the lamp is gone"). The camera, or nobody
   named: camera ("look at the door", "a bit higher", "go with him").
2. Somebody who is only where the camera goes, or whom it follows, is no change of the scene. But look whether they do in the 3D
   what the line says: "go with her when she leaves", and she never leaves, is both.
3. "Make it …": foggy, colder, sadder is look; nearer, wider is camera.
4. Left and right are those of the picture they see now. "He", "she", "it": who fits, first the one in the picture at that moment.
   "Here" and "now": the moment on the screen.
5. One line can be several things. Do all of them, the scene first, because the camera has to fit the changed scene.

When it isn't said:

- Camera or scene would both do ("something is in the way"): take the camera, it leaves the rest alone.
- Somebody walks or stands differently: they keep the places and the moments of what comes later, so that nothing else jumps.
- "Slower" for a camera: the clip keeps its length, the move takes longer. What somebody sees: for the whole clip.
- Two of the same thing: take the nearer one and say which ("the car on the right").
- The camera is the selected one, or the one on the screen. Always name it.
- It could be either: do the likelier one and say which it was, since Undo takes it back. When nothing sensible can be done ("not this
  one", with nothing marked), change nothing and answer with one short question.

## What to do with each

The board's document is `edits/w…`: `on` is the 3D, `line` the words, `refs` what they point at, `cams` the cameras as they
stand now and `camera` the selected one, 1 for Camera 1, `repair` when it comes from "Something is off".

| Sorted as | Do | Goes into `answer` |
|---|---|---|
| camera | a camera plan, as the use case says | `cams` |
| scene | the next number of the 3D, below; the cameras stay as they are | `scene` |
| look | add it to `wishes/<clip>`, `{"text": "…", "at": <ms>}`, after what stands there; the 3D stays | — |

Answer with `{"state": "ready", "sorted": ["scene"], "answer": {"say": "The nurse sits down first now, the camera stays.", "scene": "c2-2"},
"doneAt": <ms>}`. `say` is what they see now: "Camera 3 now goes round the old man." "The fog is kept for the AI video, the 3D looks the
same." When a camera no longer shows somebody because of a scene change, `lost` says it in one more sentence; that camera isn't touched.
Whatever the user has to know (a hand isn't shown, which of two you took) goes into `say` too: a change has no `note`, that is only for `failed`.

**When it counts.** A changed scene counts only when the user saves it, so put its file into `files` of `builds/<clip>` (a `merge` with only the new one keeps those that are there) and leave
`scene` and `uses` there as they are. Did it take away or change something the picture of the place shows: `stillThere` there too, for the new number (SKILL.md, section 5). With `repair` it counts at once, for every version of that clip: set both there too.

**An action.** With `act` the user wrote a row of "What happens" themselves, so it is always a scene: `act.who` (a character, or the place) does what
`line` says, from second `act.from` to `act.to` of the 3D. `act.id` is the text in that 3D it takes the place of; without it the row is new. Build it at
exactly these seconds, where `refs` point, and give it its line in the texts with the same seconds. What the plain figure can't show (a wave, a smile) has its line all the same,
and in the 3D they only turn if that helps: always a new 3D, never only a wish. A row of the same character that is there already ends when the new one begins, and goes on after it if it was longer: write
all these lines, so that nothing of it is dropped, but what they say in only one of them. Words the user typed go whole into one line; `look` says which. Everybody else keeps their places and their moments; who notices it gets a line on how they take it, as always. It doesn't fit into
that time, or somebody is somewhere else then: do what comes nearest and say so in `say`.

**A wish may change how long the clip is** ("let her wait three seconds longer", or what they want needs more time): put the new seconds, 1 to 20, into `ask.long` of `job.json`
and build with `clip(<the new seconds>)`. The save has the clip too, `{"long": <the new seconds>}` for `clips/<clip>`, together with the file and the answer, and
nothing else for the length: the server writes it into `builds/<clip>`, and Undo brings back both. `say` names the new length.

**Other clips stay as they are**, also one that goes on from this one. When it now begins differently, `say` adds it: "Clip 2 is still
without her." Build it again only when the user asks.

## A change of the 3D

Go on from the list of the 3D it is about (`on`), and build the next number:

- Change what the line says and nothing else. In `job.json`, `on` is the 3D it is about, also when a newer one is there, `off` is
  their line, `from` has all bundles of the clip, and `edits` the documents of the texts they changed (`edits/t…`,
  `want: "jobs"` brings them): what they wrote themselves stays word for word.
- **`camera(same='c2-1')`**, so that they see it from where they saw it. Only when `look` says that somebody is out of the
  picture now, a new one.
- **Something the room was missing** (a stove): a block above `clip(…)`, and `keep('<place>')` at the end. Then the clips built there later have it too. What only this clip needs is a `thing(…)`.
- Can the words mean how it is now, or how it should be? What they want to see decides. What they took out stays out in all later
  versions.
- A hand is asked for (waves, points, strokes): turn them or bring them closer, and say so in `say`. Do they want to see the arm or the hand itself: a thing of its own in
  the character's colour, `thing("Lena's arm", […], color='…')`, never a part of what it holds.
- **The texts:** lines only for whom something is different now, also in how they take it, and for who is `quiet`, and only for that time; they take the place of the old ones, which go
  on before and after them, and `-` instead of words takes one away. Nobody's action is another one: the word `same` instead of
  lines. The clip was asked for again with other words: the first line is `new`, then `what:` and everybody's. The user's own lines stay also then, and `look` names them.
- **Somebody new comes into the story** ("Add a new character: a fox"): a character of their own, `cast/<key>`, saved with the answer, as the
  use case writes characters: a key that is a word (`fox`), the name, what it is (`being`), color, height and look. No word on where: a free
  spot the camera that is open sees. `camera` says which of `cams` that is, 1 for the first: `around` is how many degrees it stands round the 3D's own camera,
  `cm` how far away. The sheet shows only that one, so put them close to those who are already in the picture, beside and not behind. No word on what they do: they just stand, sit or lie there, and their line says how they take what happens.
  How they look stands there and not in the look too, or the video model reads it twice.
- **Somebody who has a card already comes in** ("Add @Rex, an old dog.", `refs` has `{"is": "who", "key": "p1"}`): build them in the list
  under exactly that key, `animal('p1', …)`, and write no new `cast/…`, also when the name or the words look new. Where they stand: as
  above. Their look still waits in `lines`: save its sentence on that same card, with what they are, and build them as that.
- `added` are characters the user put in by hand: they stay where they are, and nobody else walks through them.
- Without the list of the version before: write it anew from that bundle's place and the texts, begin with `place('<key>')`, and keep
  its camera.

## Built again for another reason

The user changed the clip and asks for the 3D again. `ask.was` says what is another now, with how it was before: `words`, `who`, `where`, `long`,
`look` (these are another figure now), `placeLook` (the place looks different). Go on from the list of the 3D that plays now, and change only what is new and what doesn't match the words of the clip:

- **What they changed with the line since still counts**, also when the new job doesn't say it: every `edits/w…` of this clip that is
  `ready`, whose `answer.scene` led to the 3D that plays now, and that they didn't undo. The new words say something else: the new words win.
- **Who is not in `ask.who` any more is out**, with all they did, and with what the others did with them. Somebody the line had brought
  in is out too, once the user takes them out of the clip.

## Marks

In the line stands "(1) is too tall, (2) is missing its roof"; `refs` says where each one points and what lies under it. Change all of
them in one build. The mark lies somewhere else than the words say: do what the words say, and tell where the mark is. "Too big" without a
number: about a third less, and say so.

## Again with another place

Nothing is wrong with who is there and what they do, only the room is another one: `ask.place.room`, or `ask.where`. The same list with
`place('<room>')` in its first line, or the room made new as [places.md](places.md) says. The characters, their ways and the camera stay as they are, as far as
the room allows it. With another place or other words, **read every line of that clip against them, the sounds too**:

- **Your own lines** that name or need the old place ("leans on the counter", waves by the pier) you write anew, or take away.
- **The user's own**, `mine` in `acts`, stay word for word. One no longer fits: name its words in one sentence in the chat, and ask nothing.
