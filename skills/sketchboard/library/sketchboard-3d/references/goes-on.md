# A clip that goes on from the one before

A clip in the place of the clip before it starts with that clip's last moment: the same spots, the same poses, turned the same
way, and what has fallen lies on the ground. `clip_hints.py` names the clip and prints the line.

```text
walls(-200, 200, -200, 300)
clip(4)
ada = person('ada', at=(-60, 0), face=90)
jon = person('jon', at=(60, 0), face=-90)
jon.kneels(1, 2)
x = thing('phone', phone)
x.goes(ada, 'front')
camera()
keep('hall')
```

The next one, of the same characters:

```text
place('hall')
clip(5)
ada, jon = ends('c1', 'ada', 'jon')
x = it('phone')
jon.gets_up(0.6, 1.3)
jon.walk(1.3, 2.4, (10, 20), then=ada)
ada.gaze(0.4, 1, x)
x.goes(jon, 'front', 3.2)
camera()
keep('hall')
```

- Heads are as they were too, until the list turns them.
- One `ends(…)` for everybody who was there, instead of `person(…)`. Who was not there: `person(…)` as always. `it('phone')` is
  the thing they had or put down.
- **Whoever is there stays**, picked or not, and also when they lie on the ground. The printed line has them already. They do
  nothing, and may be outside the picture; each gets a text ("lies on the ground and does not move"), and `note` says it.
  Only the user's words, or time that has passed, take them out.
- **What somebody has with them comes along, also to another place.** The hint names it, with the line that makes it again:
  the same thing, the same colour, in the hand or set down beside them. It stays behind only when the words say so, or when it
  belongs to that place, like a cup of the bar. It isn't in the clip: `note` says "Her red suitcase is not in this clip."
  "What may be theirs too": the lists can't say whether it stayed, changed hands or is somebody else's. You know the story, so you decide.
- **In this clip something is different from the card** (the card has an open umbrella, here it is closed): the clip counts. Make the thing as it is
  here, and say it in a text of who has it: "comes in with her red umbrella closed". The card stays as it is.
- **The user's words win.** Time has passed, or somebody has to be elsewhere: `person(…)` for them and
  `new_start('an hour later')`. The things as they lie, without the characters: `ends('c1', people=False)`.
- **`goes` in the job is what the user chose.** `other`, "Another moment here": `person(…)` for everybody and
  `new_start('another moment')`. `on`: it goes on from there, whatever the words sound like.
  Not there: the clip has another place than the one before.
- **The room looks different now** (the light went out, the wall is broken: a place `from` the other): with `on` the hint has the `ends(…)`
  too, below `place(…)` of the new room. With `other`, time has passed.
- **Something moved in that clip, but not in the version that plays now:** `ends('c1', 'ada', 'jon', still=['water tower'])`. The
  tower stands as before, the characters are as at the end.
- **The clip before has no 3D yet:** the words decide where they stand. When the job says `goes: "on"`, that clip is built first.
- **The clip after it is built already and no time passes:** end where it begins. `a = starts('c3', 'ada')`, then
  `ada.walk(4, 5.6, a.at, then=a.face)`.

After the build, `look` may say that they do not start where the clip before left them: write that `ends(…)`, or say why with
`new_start(…)`. That the clip after begins elsewhere is only a hint.

**Built again only because its start changed:** `camera(same='c2-1')`, so that the user's saved cameras stay where they are.
