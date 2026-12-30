# How a list is written

## Contents

- The form
- Characters: a line for what they do most
- Things
- Which figure a character gets
- The camera
- What the 3D can't show
- Limits

## The form

One call per line: `x = call(…)`, `call(…)` or `x.call(…)`. Values are written out: numbers, texts in quotes, points and
colours like `'#b0302c'`. There are no sums, no loops and no imports; `#` begins a comment.

Everything is in cm and seconds. A character's point is `(x, z)`: x runs to the right, z towards the viewer. A thing's point is
`(x, y, z)`, y is up. `face=0` looks to the viewer, `90` along x to the right, `180` away, `-90` to the left.

```text
walls(-200, 200, -220, 320)
table((0, -60), w=140)
chair((0, -130))
clip(6)
son = person('son', at=(-150, 90), face=90)
boss = person('boss', at=(60, 40), face=-90)
son.walk(0.3, 2.2, (-30, 50), then=boss)
x = thing('flowers', flowers)
x.goes(son, 'front')
x.goes(boss, 'front', 4.5)
camera(yaw=20)
keep('office')
```

**A name left of `=` is a word of your own, never that of a call:** not `door`, `lamp`, `table`, `cup` or `crowd`. `d = loose('door')`, `x = thing('cup', cup)`.

The key in `person('son', …)` is that of the project; colour and height come from there by themselves. A part of the story
who is in no project gets a plain word for a key (`medic`, `second_medic`), never `person1`, and `color=` and `tall=`.

**Everybody is there from the first second to the last, and the first picture shows who acts.** Only who comes in, as the words say, starts
outside the picture and walks in; for the others the script sees to it by itself. **Nobody is in the clip:** no line for a character, `camera()` as always, and the
place has the texts. Words that aren't English: `camera(comes='jon')`. Who
goes walks out of it. A walk is about 100 cm a second. Those who talk stand 80 to 110 cm apart.

## Characters: a line for what they do most

`t0, t1` are the seconds from and to. Without times it is so from the beginning.

| The words | The line |
|---|---|
| walks to him, round the table | `her.walk(1.4, 4, [(-60, -60), (-50, 60)], then=him)`: a list of points goes round something; `then` is whom or what they turn to at the end, or degrees as in `face`. `face=False`: backwards or sideways, without turning |
| sits on the chair | `him.sit_on('chair')`: from the beginning, on any chair, sofa, bench or bed of the room |
| sits on an edge, the legs hanging down | `her = person('her', at=(0, 190), y=-52, sit=1, face=0)`: `at` is the feet, 20 to 25 cm beyond the edge (here it is at 170), `y` is 52 cm lower than its top, `face` looks out over it |
| sits down beside him | `her.sit_on('sofa', 0.3, 3.6, beside=him)`: sits from 3.6 on. `near=(-60, 40)`: the place nearest to that point |
| gets up and walks to the window | `him.stand(0.5, 1.4)`, then `him.walk(1.4, 4, (-50, -180))`. From stairs, or `look` says that they go into what they sat on: `him.gets_up(0.5, 1.4, to=(40, 60))`, `to` is a free spot in front of it |
| kneels and gets up again | `her.kneels(2, 2.6)`, `her.gets_up(5, 5.6)`. The same way `crouches`, `sits_on_floor`, `cross_legged` (on the bed they are on) |
| leans over him, leans to him to whisper | `her.leans_over(2, 2.6, him)`; `her.leans_to(4, 7, him)`: from 7 on as before, 2 s or longer, or one sees nothing; shorter: `her.lean(4, 4.4, 20)`, `her.lean(4.9, 5.3, 0)`, turned to him already. `him` can be a point too, and `deg=30` is further |
| lies in bed, gets up and runs | `her.lies(y=55, head=180, at=(0, -80))`, `her.gets_up(3, 4.2)`, `her.walk(4.2, 5.5, (80, 200))`. `y` is the height of the bed, `head=180` points away from the viewer, `on` is `'back'`, `'left'`, `'right'` or `'front'` |
| pulls the blanket up, over the head | after `lies`: `cover(her, 4.4, 5.3, to='head')`, or `'waist'`, `'chin'`, `'off'`. Never flat boxes of your own |
| turns to him; turns to the window for a moment | `her.turn(1, 1.8, him)`; `her.turns_to(4, 7, (150, -100))`: from 7 on as before |
| looks at something | `her.gaze(1, 1.6, x)`: only the head, to the side. Something low, on a table or the floor: `her.nod(1, 1.6, 25)` too. A character, a thing, a thing of the room by its name, `'lamp'`, or a point |
| looks down at the phone, then up at him | `her.looks_up(2, him)`: up from 2 s on. Down at a thing first: `first=letter`. Down only: `her.nod(1, 1.4, 25)` |
| nods, shakes her head | `her.yes(2, 3.2)`, `her.no(2, 3.2)` |
| they hug | walk both close to each other, about 55 cm |
| jumps | `him.jump(1, 1.6)` |

`person(…, sit=1)` starts them sitting: `at` is where the feet are, and where nothing is under them a chair comes by itself.

## Things

Ready ones: `flowers cup phone bag book pizza bottle umbrella headphones hat cap glasses backpack suitcase plate bowl tumbler candle vase roast`. Your own are
blocks: `slab(color, (w, h, d), (x, y, z))`, `box(w, h, d, color=…)`, `can(r, h, color=…)`, `ball(r, color=…)`, and
`repeat(block, times, (x, y, z))` for equal ones, each a step further. One thing is one `thing` or `stand` with one name, the word
one would say, however many blocks it has: the names go into the words for the AI video, which counts them.

| The words | The line |
|---|---|
| has flowers and gives them to him | `x = thing('flowers', flowers)`, `x.goes(her, 'front')`, `x.goes(him, 'front', 4.5)`: from 4.5 on he has them |
| where they have it | `'front'`, `'mouth'` (drinks), `'left ear'`, `'right ear'`, `'lap'`, `'over'` (an umbrella) |
| holds the umbrella over him too | `u.goes(her, 'over', 4, also=him)` |
| wears a hat, a backpack | `x.wear(her)`, `glasses` with `on='eyes'`, `backpack` with `on='back'`. Your own thing on a back has its blocks 20 cm behind its middle: `slab(color, (30, 42, 15), (0, 2, -20))` |
| a red suitcase beside her | `thing('suitcase', suitcase, (40, 0, 20), color='#b0302c')` |
| takes the cup from the table, puts it down | `x = thing('cup', cup, (0, 80, -60))`, `x.goes(her, 'front', 2.6)`, `x.put(3.2, 3.6, (0, 80, -60), (0, 0, 0))`. The height is the middle of the thing; the last value turns it, and without it a thing somebody held goes on turning with them |
| gives the dog a bread roll | an animal holds nothing: `x.goes(him, 'front')`, then `x.put(2.3, 2.9, (45, 45, 0), (0, 0, 0))`, right in front of its head: as far before its `at` as four fifths of its `tall`, and as high. It walks on: another `put` in the same seconds, to where its head is then. That it carries or eats it, the words say |
| cuts the melon in two | two things from the start, together one whole; at the cut `a.put(…)` and `b.put(…)` apart, the second one turned |
| gets into the car and drives away | `auto = loose('car')`, `tom.walk(1.5, 2.6, (15, -35))`, `tom.rides(auto, 3)`, `auto.put(3.2, 6, (1000, 0, 0))`. `sit=False` stands on it |
| a bus or a train comes | your own blocks far outside: `bus = thing('bus', […], (1650, 0, 368))`, `bus.put(0.2, 3.8, (640, 0, 368))` |
| falls over, sinks, is gone | `x.falls_over(2, 3)`, `deg=60` where something stops it, `x.sinks(2, 4)`, `x.gone(3)`; back again at 5 s: `x.gone(3, 5, (0, 80, -60))` |
| shines (a lit window, a screen, a lamp) | `glow=True` in its `slab(…)`: as bright from every side. It goes out at 5 s: the bright part is a thing of its own, `shine.gone(5)` |
| a thing of the room is not there, in this clip only | `loose('table').gone(0)`. Take nothing out of the room itself: it would be another room |
| a thing of the room is broken, dark or crooked, in this clip only | `loose('lamp').gone(0)`, and your own in its place: `thing('broken lamp', […], (x, y, z), turn=(0, 0, 20))` |

`loose('car')` takes a thing of the room so that it can move in this clip. In its `put(…)`, x and z are the place in the room, but the height is how far
above where it stood: 0 leaves a lamp on its table as high as it is. A bus is bigger than the picture: look along the
kerb, `camera(yaw=-75, down=4, fov=66)`, and leave it out of `also`.

## Which figure a character gets

A character can be anything. How it stands decides, and `being.body` in the project says it:

- **Upright** (`upright`, or nothing said): `person(…)`, from 70 cm. Smaller, it would be a head without a body, and the list is refused.
- **On four legs** (`four-legs`): `dog = animal('dog', at=(60, 120), face=90)`. It walks, turns, nods and looks as people do. Its own words:
  - sits, front up and back down: `dog.sit(2, 2.6)`; lies down: `dog.lies(2, 2.6)`, on its side: `dog.lies(2, 2.6, on='left')`; up again: `dog.stand(4, 4.6)`. From the start: `sit=1` or
    `lies=1`, `lies='left'` in `animal(…)`.
  - jumps, also during a walk: `dog.jump(1, 1.9, high=80)`.
  - `neck=1`: long legs and a neck, as a horse has; then `tall` is how high its back is. Without it the back is at three quarters of `tall`.
    `high=` sets the back, `long=` the length from chest to tail.
  - on something: `y=60` is the height of its top. Up onto it: the third number of `walk` is the height there,
    `cat.walk(3.6, 4.5, (80, -250, 60))`, `cat.jump(4, 4.5, high=22)`. A thing has it in the middle: `(x, height, z)`.
- **All of them are small things** (a fork and a spoon, the tallest 160 in the project): their world is at people's size too. The drawer is a
  room of 4 or 5 m, a cup beside them is as high as their chest. Never build it in real centimetres.
- **Somebody rides it:** `mia.rides(star, 1.2)`: up in the 0.6 s before 1.2; without a time from the start. Then only the horse moves:
  `star.walk(1.6, 5, (230, 140))`. To get on, she first stands beside it: `at=star.beside()` in `person`. Down again:
  `mia.gets_off(5.8, 6.4)`, beside it or `to=(x, z)`. The next clip brings both: `mia, star = ends('c1', 'mia', 'star')`.
- **Anything else that is somebody** (`simple`): `fork = character('fork', at=(-150, 40), face=90, tall=160, wide=34, deep=12)`: one plain
  block in its rough size, two eyes at the front. A fork is tall and narrow, a car long and low: `tall=120, wide=170, deep=380`. It moves
  as one piece: `walk turn gaze jump lies stand`. It hops with short jumps on its way: `fork.walk(0.3, 2.6, (-10, 40))`,
  `fork.jump(0.4, 1.05, high=35)`. It lies down backwards, or falls on its side with `fork.lies(2, 2.5, on='left')`, its own left; from the start `lies='left'`
  in `character(…)`. It is then as long as it was tall: nobody stands there. That it speaks does not
  show; its text says it.

A word such a character can't do is refused, with what to write instead. What the 3D then does not show stays in the words of the clip, and
`note` says it in half a sentence ("One doesn't see that the dog carries the letter"). Only one that stands upright can hold, carry or wear a thing, and a character is never held. **A small one that is carried** goes along beside
the hand, never inside the body: Ada walks along x from (0, 0) to (200, 0) and has the spoon with her, so
`spoon = character('spoon', at=(0, 45), y=75, face=90)`, `spoon.walk(1, 4, (200, 45, 75))`. A bird that is nobody is a small thing with `put(…)`.

## The camera

`camera()` finds its own side, so that everybody and what they have in front of them is in the picture.

- `yaw=20`: from which side, 0 is straight on. `closer=0.8` stands further away, `1.3` nearer.
- `down=4`: how far it looks down. `show='waist'`: `feet`, `knees` or `waist` is the lowest that must be in the picture.
  `see=(2, 6)`: the seconds everybody must fit in.
- `fov=75`: a wider lens, **the way out in a small room** when somebody falls out of the picture and a wall stops the camera. By itself it takes 40 to
  66; up to 80 looks right, more bends the room.
- `also='computer'`, or a list: a thing that must be in the picture too, because the words are about it.
- `without='boy'`: somebody who is only heard. Everybody else has to fit into the picture, they don't.
- She looks at the clock on the wall: hang it beside the heads as the camera sees them, turn and gaze her to it, and take
  `camera(yaw=-10, show='knees')`. One sees her from behind then, and what she looks at. That is right.
- `look` says that a wall stops it: put the characters closer together or further from the camera, or `down=8`. Not everything
  they pass has to be in the picture.
- A side the user named ("the door on the left") counts: `camera(yaw=0)`, up to 25 to one side.

## What the 3D can't show

No waving, pointing, stepping, smiling: the figures have no arms, legs or faces. Somebody turns to the other one or goes near
instead. Rain, smoke, light and clothes are not in it either. The words keep all of this for the video, and `note` needs no
word about it, unless the user asked for a hand in a correction. What an animal or a thing can't do is another case: that `note` says.

Somebody on a screen or in a mirror: `in_screen((x, z), w=26, h=20, y=140, wall=(60, 60), face=0)` is a hole in a wall, `y` its
lower edge; they stand 45 cm behind it and face the same way.

## Limits

A list is built in seconds, and the script refuses one that could not be: a clip is 1 to 30 seconds in half seconds, a room at
most 100 m to each side with lines at least 20 cm apart on its ground, 12 characters, 80 things, 30 lines for each of them, 200 m
of ways together. Many people in the back are `crowd(9, x0, x1, z0, z1)`, who only stand there, or sit with `sits=True`.
