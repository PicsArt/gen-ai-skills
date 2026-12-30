# Places

## Contents

- A place that is there, and a new one
- Where the clip plays
- All blocks
- Somebody comes in through a door
- Outside: a house with a door, a ground that ends
- A picture of the place

## A place that is there, and a new one

`place('kitchen')` takes the room as another clip made it: same walls, door, window and furniture. Never make it again
only for another clip. It is made anew only when the place itself changed, a new `look` or another picture (`ask.was` has `placeLook`). What
only these words need and isn't there comes on lines of its own below it.

**The same room at another time** (`from` in the project) is that room under its own key: `place('kitchen')`, below it only what is there now
and wasn't, and at the end `keep('evening')`. Night now, and the windows are bright: `place('kitchen', glass='#2b3550')`. The hint names the room, also when the evening was built first.

A new one is made in the first list that needs it, **instead of** the `place(…)` line:

```text
walls(-180, 180, -200, 320, '#d8d2c4', '#a58f78')
table((-60, -40), w=130)
chair((-60, -110))
chair((-60, 40), face=180)
counter((120, -165), w=100)
wall_window((-60, 150, -199), 0, w=110, h=100)
door((179, -60), -90)
clip(4)
mara = person('mara', at=(70, 120), face=-90)
mara.walk(0.4, 2.2, (20, 0), then=(-60, -40))
camera(yaw=0)
keep('kitchen')
```

- **Always end with `keep('<key>')`**, also when the place was there: the next clips stand in the same room. The key is
  `ask.place.room` when the job has it, exactly, else the key of the place.
- Inside: `walls(left, right, back, front, wall, ground)`. A street, a garden: `outdoors(ground, lines, sky, wide=700)`.
- Build what its `look` names, and the two or three big things such a place always has. Six things are plenty. What you add
  is a guess: plain, nothing that changes the story.
- Left, right, in front and behind in `look` are as the picture shows them, and "behind them" is the back wall. A `look`
  that names a side: `camera(yaw=0)`, or up to 25 to one side, in every clip there.
- A window or a door on a side wall goes into its back half: further to the front the camera doesn't see it.
- Evening and night: dark colours for walls and ground, `glass='#2b3550'` in `wall_window`. The characters stay easy to see.
- `ask.place.room` is another key than `ask.place.key`, with a number behind it (`kitchen-2` for `kitchen`): the user changed the place. A key such as
  `place2` is just another place that they added. A changed one is another room: make it new from `look`,
  with what the words of this clip need. The old one stays with the clips that have it.

## Where the clip plays

- `ask.whereBy` is `tap`, or not there: the user chose `where`. Build it there, whatever the words say.
- It is `start`: that is only the place of the clip before. When the words name another place ("she wakes up in the
  bedroom"), build it there: `place('bedroom')` when it is known, else a new room with `keep('<one plain word>')`, never with
  the key of `where`. When the words name none, `where` counts.

## All blocks

`at` is `(x, z)`, the middle on the floor. Every one takes `color=` and `name='front door'` (when there are two of a kind),
except where it says so.

| Block | Arguments |
|---|---|
| table, block | `table(at, w=120, d=75, h=75, face=0)`, `block(at, w=100, h=100, d=60, face=0, name='stove')`: anything else |
| chair, sofa, bench, bed | `chair(at, face=0)`, `sofa(at, face=0, w=180)`, `bench(at, face=0, w=150)`, `bed(at, face=0, w=150)`: its foot end is the front |
| counter, shelf | `counter(at, w=200, face=0, h=90)`, `shelf(at, w=90, face=0, h=190)`: also a cupboard, a fridge |
| lamp | `lamp(at, h=160, y=0)`; on a table `h=40, y=75` |
| plant, bushes, tree | `plant(at, h=130)`, `bushes(at, w=300, h=110)`, `tree(at, h=330)`, a tree without colour |
| curtain, door | `curtain(at, face=0, w=60, h=250)`, `door(at, face=0, w=90, h=210)` |
| window | `wall_window((x, y, z), face, w=110, h=120)`: `y` is its middle; no colour |
| screen, picture | `screen(at, w=120, h=70, face=0, y=90)`, `picture_(at, w=60, h=80, face=0, y=130)`: `y` is the lower edge |
| rail, glass | `rail(at, w=400, h=105, face=0)`, open with `pane=None`; `glass((x, y, z), w, h, face=0)`: only the frame |
| house, building | `house(at, w=900, h=800, face=0, rows=True)`: from outside, `rows=False` has single windows; `building(z, w=1600, h=700, x=0)`: a glass front, no colour |
| opening | `opening(z, x0, x1, (from, to), h)`: a wall with a gate or a passage |
| car, crowd | `car(at, face=0)`: 0 shows its front; `crowd(n, x0, x1, z0, z1)`: no colour |
| your own, any thing of several blocks | `stand('desk', [slab(color, (w, h, d), (x, y, z))], at=(x, z), face=0)`. Something on the wall: `y=230` lifts it |

**One thing is one `stand` with one name, the word one would say.** A drawer is `stand('drawer', [bottom, front, side, side], …)`, with
all its blocks in the one list, never a "drawer bottom" and a "drawer front": the words for the AI video count every name as a thing.
Only what moves by itself, a door, is a thing of its own, and so is each one that a camera goes past in a row: every lit window of a
long front with somebody behind it, `stand('second window', …)`.

Usual sizes: table 75 high, chair 90, counter 90, door 210, car 150 high and 430 long, plate 27, phone 15.

## Somebody comes in through a door

A door in the back wall needs a way through it: the room ends at the wall, and behind it is a bit of hall. `camera_stays` keeps
every camera in the room. They start behind the wall, and the door opens into the room.

```text
walls(-160, 160, -300, 280)
camera_stays(back=-132)
opening(-140, -160, 160, (20, 110), 208)
stand('door', [slab('#8fa3a8', (88, 206, 4), (0, 103, 0))], (65, -143))
clip(5)
him = person('him', at=(-50, 40), face=45, color='#2c6fd1')
her = person('her', at=(65, -215), face=0, color='#d2472f')
d = loose('door')
d.put(0.5, 1.3, (21, 0, -98), (-90, 0, 0))
her.walk(1.3, 3, (55, -20), then=him)
camera()
keep('office')
```

A door in a side wall, or in a room that is there already: leave its walls alone. A dark doorway on the wall, the door as a
thing before it, and they start behind the wall:

```text
place('office')
stand('doorway', [slab('#3a3030', (95, 208, 2), (0, 104, 0))], (157, -60), -90)
clip(5)
her = person('her', at=(190, -60), face=-90, color='#d2472f')
d = thing('door', [box(4, 206, 93, color='#8fa3a8')], (153, 103, -60))
d.put(0.4, 1.1, (107, 103, -107), (-90, 0, 0))
her.walk(1.1, 2.6, (40, -40))
camera(yaw=0)
keep('office')
```

**The room has a door there already:** `d = loose('door')` in place of the `thing('door', …)`, and 0 as the height in its `put(…)`. The `doorway` stands
right before the wall, so that the closed door hides it.

A door they go through is a little higher than they are. For this second way `look` says that they go into the room and the
doorway, and that the room hides them at the start: that is meant.

## Outside: a house with a door, a ground that ends

The house is flat pieces around the door, and a light wall behind it is the inside. `outdoors(…, front=160)` ends the ground, as
at a platform, a quay or a roof; what lies lower is a block below 0.

```text
outdoors('#5d636c', '#535962', sky='#27324a', wide=900, front=160)
stand('house', [slab('#918a7c', (465, 290, 10), (-187.5, 145, -205)), slab('#918a7c', (105, 290, 10), (187.5, 145, -205)), slab('#918a7c', (90, 82, 10), (90, 249, -205)), slab('#d9ab5e', (200, 290, 6), (90, 145, -345))])
stand('door', [slab('#7d3a2c', (88, 206, 5), (0, 103, 0))], (90, -205))
wall_window((-95, 165, -199), 0, w=110, h=100, glass='#f3cf6b')
stand('platform edge', [slab('#8f8f8c', (1800, 62, 22), (0, -30, 160))])
stand('track', [slab('#3f444b', (1800, 6, 420), (0, -68, 375))])
clip(6)
her = person('her', at=(-40, 60), face=20, color='#2c6fd1')
him = person('him', at=(90, -285), face=0, color='#835638')
d = loose('door')
d.put(0.1, 0.8, (46, 0, -161), (-90, 0, 0))
him.walk(0.6, 3.3, [(90, -190), (45, 30)], then=her)
camera(yaw=-12)
keep('platform')
```

`camera(yaw=-12)` looks from the side on which she does not hide the door. The house stays behind them up to 25 to either side.

## A picture of the place

The job may bring a picture (`ask.place.pic`): the user's own, or the one they chose of four. `want: "jobs"` shows it to you,
small, behind the data. Look at it before you write the list: which walls, where the door and the window are, the three to six
biggest things, two colours. What is left in it stands left in the 3D too, and the camera shows its biggest thing: when that
stands on the left `camera(yaw=30)`, on the right `yaw=-30`, along the back `yaw=0`.

- **The one they chose of four is the place as it is:** it counts before `look`. Go through it from left to right before you
  write the list, and compare with the sheet afterwards: the same things in the same order?
- **Their own picture:** `look` counts before it.
- People in a picture are not built. No faces, names, signs or writing from it go into the 3D or into `note`.
- It can't be opened: build from `look`. There is no `look` either: the job failed, "I could not open your picture. Say in one
  line what the place looks like."
