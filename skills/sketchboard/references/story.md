# From the user's words to clips, characters and places

## Contents

- What is saved
- The clips
- What goes to the video model
- The characters
- The places
- The look
- An example
- A wish in the chat, later
- A wish about the whole film

## What is saved

One document, `facts`, in the two steps of stage 2:

```json
{"id": "the-lost-dog", "name": "The lost dog", "title": "The lost dog", "story": "<the user's words, all of them, as they wrote them>",
 "length": 0, "scenes": [], "shots": [], "ai": true,
 "style": "real film, natural light, warm wood colours",
 "people": [{"key": "mara", "name": "Mara", "the": "Mara", "they": "She", "tall": 150, "paint": "#2c6fd1", "wears": "blue jacket",
             "part": "Mara, about 12, a girl who looks for her dog", "outfit": "a round face with freckles, light skin, brown hair in two braids, slim; a blue rain jacket, faded blue jeans, yellow rubber boots"}],
 "places": [{"key": "kitchen", "name": "Kitchen", "look": "a small kitchen in the morning: a table with two chairs, an old stove, one window, one door"},
            {"key": "evening", "name": "Evening kitchen", "from": "kitchen", "look": "a small kitchen in the evening, the lamp on: a table with two chairs, an old stove, one window, one door"}],
 "clips": [{"n": "c1", "after": 0, "at": 1, "long": 12, "words": "Mara opens the kitchen door and calls her dog. Nobody comes. She takes the leash and runs out.", "who": ["mara"], "where": "kitchen", "faces": [], "gone": false}]}
```

In every story `length` is 0, `scenes` and `shots` are `[]` and `ai` is true; in every clip `after` is 0, `faces` is `[]` and `gone` is false.
The order is `at`: 1, 2, 3.

## The clips

- **The words are the user's.** Add nothing: no event, no character, no place, no reason, no ending. Leave nothing out.
- A sentence that is only meant for you ("clip 3 has to start as this one ends") isn't part of the film: do it, and leave it out of `words`.
- **One clip is one scene: everything that happens in one place and goes on without a break**, however many actions it has. A new clip begins
  only where the place changes or time passes, or where the user wants one. The next action, somebody who comes in or speaks, another angle, a
  cut, a camera that moves on: all of that stays in the same clip. Between two clips there is always a hard cut, and no camera goes from one into the next.
  The next room is another place, and so is the inside of a house after its outside.
- `words`: all that happens in the scene, in the story's order, as close to the user's words as possible. "He" at the start becomes the
  name. What somebody says stays word for word, in quotes.
- **A length the user writes counts first**, exactly: "for 12 seconds" is `long: 12`, and it doesn't go into `words`. From 1 to 30, in
  half seconds. Lengths of single actions in one scene are added up. A length of the whole story is shared out over its clips.
- No length written: 4 seconds for each action, which is mostly one sentence, up to 6 for one that needs its time, added up. What is said must fit: letters divided
  by 14 are seconds, and one second around it. Never longer to fill.
- A scene longer than 30 seconds: as many clips in the same place as it takes, each up to 30, parted where something new happens that a
  cut can stand on, together as long as the scene is. One steady action: one clip of 30. Say which in one sentence.
- `who`: everybody who is in that place at any moment of the clip, also who only stands there, comes in or leaves. Nobody: `[]`.
- `goes`: `"other"` when time passes between a clip and the one before it in the same place ("an hour later"). Without it the clip goes
  on where that one ends, with the same characters in the same spots. **In a place made `from` that of the clip before it is the other way round:** by itself
  time has passed, and `"on"` says that the story goes straight on (the power fails, and the next clip is the same kitchen in the dark).
- A story in one place is one clip. A film has as many clips as it has scenes, up to 24. More: take the first part up to a good end, and
  say so in one sentence.

## What goes to the video model

`style`, `part` and `outfit` go into every AI video. The picture of a character is made from its `part`, `outfit` and `being`, in the film's `style`, and from nothing else. The `look` of a place goes into its 3D and into the pictures to choose from. Write each in clear English with the user's meaning, whatever language they
write in: nothing they said is left out, and nothing goes in as typed. Only what somebody says stays word for word.

**Each one stands alone.** The video model and the picture model read one description and no other, so each says the age and all that is
seen. Never "the same room as before", "Ada's coat" or "as in clip 2": that two of them are the same is said by `from`.

## The characters

Everybody in the story is a character, and a character can be anything. In the document they stand under `people`.

- `key`: one short word in small letters, the same for ever. `name`: what stands on the buttons, in the user's language,
  at most 16 letters. `the`: the name in the middle of an English sentence ("the boy"). `they`: He, She or They, as the story says it; an animal or a thing
  is They, unless the story says he or she.
- `paint` is all one sees of a character in the 3D, the colour of their main clothes or of what they are, `wears`, at most three words; of an animal or a thing what one sees: "brown fur". Far apart from each
  other, not very dark, and not the yellow of things: red `#d2472f`, blue `#2c6fd1`, green `#3c9a5f`, purple `#8a45c0`, brown
  `#835638`, pink `#e58fb4`, teal `#25b0b0`, cream `#e6dcc0`, black `#5c6069`.
- `tall` in cm: a man 180, a woman 168, a child of ten 140, of five 110; others as big as they are, at least 30.
  **Everybody in the story is a small thing or animal** (a fork and a spoon in a drawer): their world is built at people's size. The tallest is
  160, the others in proportion, and `"small": true` says how small they are in life.
  Small ones beside people keep their size: under 70 their `body` is `simple` or `four-legs`, never `upright`, which would be a head without a body.
- `part`: the name, then what they are with the age ("Mara, a girl of about 12"), who they are in the story **and to the others** ("Tom's neighbour"),
  one or two words of character, and a habit one sees when the story has one ("always turns her ring"). From the story, or what clearly follows from it.
  `outfit`: all one sees of them. **Their one picture is made from it, nobody chooses from four, so nothing may be missing:**
  - A person: first face, skin, hair, beard or none, and build; then, after a semicolon, what they wear, item by item with color and material, down to
    the shoes. Commas between them, and never face and clothes in one piece: "a narrow face, light skin, short grey hair, a full grey beard, stout; a dark blue wool coat, grey trousers, black leather shoes".
  - An animal, or somebody else who wears nothing: shape, coat or material, colors, markings, eyes.
  - All the user says about them is in it, and counts first. The rest is plain and likely, and everybody clearly somebody else than the others. What they hold only in one clip belongs into the words of that clip.
- **A state that lasts over several clips** (sauce on Fork's face from clip 2 to 5) goes into `wishes/<clip>` of each of these clips,
  `{"text": "There is sauce on @fork's face.", "told": {"text": "There is sauce on @fork's face.", "of": "There is sauce on @fork's face."}, "at": <ms>}`, the same
  line twice, or the board asks you for its sentence: every AI video is made alone and knows only its own clip. The clip's words stay the user's.
- Every character is there once and is used again in all clips. Only **the same person at another age** is a character of its own, with
  `from`: the key of the one they are made from, the age with the most clips.
  `{"key": "littleada", "name": "Little Ada", "from": "ada", "tall": 120, "part": "Little Ada, a girl of about 7, curious", "outfit": "black hair in two braids, small for her age; a red knitted sweater, blue cotton trousers, white sneakers", …}`.
  The board then makes her picture from the one of Ada, so face and skin come from there, and her words say what is her own at that
  age. **Is this age much younger than the lead's, name the hair in `outfit` too**, with the color from before it turned grey: "thick red
  hair", though the old woman's is white. A brother, a daughter, a twin or a double is somebody else: no `from`, and what is alike stands in their words. Other clothes or a
  wet coat are no new character. No question to the user about it when the story says who it is.
- Who isn't a person has `being`: `{"group": "animal", "words": "a brown dog", "body": "four-legs", "coat": "fur"}`. `group` is `person`, `animal` or `other`;
  a dragon or a monster is an `animal`, a robot or a thing `other`;
  `words` say freely what it is, the thing itself first ("a spoon with a smile"); `body` is how it stands: `upright`, `four-legs`, or `simple` for anything else; `coat`, only of an animal, is what covers it: `fur`, `feathers`, `scales`;
  `"small": true` for a thing or an animal that is small in real life and is meant that small in the story, whatever its `tall` (a fork on a table). Without `being`: a
  person, upright. In the 3D `simple` is one plain block that moves as one piece; what it does beyond that stays in the words for the AI video.
- **A thing that talks or acts** (a spoon) is `other`, and its `outfit` says the material, the colour, the size in life, and the face it talks with:
  `"tall": 30, "being": {"group": "other", "words": "a silver teaspoon with a face", "body": "simple", "small": true}`, `"outfit": "polished silver, about 14 cm long, two round eyes and a wide mouth in the bowl"`.
  In a film made by hand leave the film's own material out here: it comes by itself.
- **Somebody drawn or made by hand in a real film** (a baker of wool): `part` says so in a piece of its own, "Bram, a knitted wool puppet, a baker of about 50", else a real person comes.
- **A thing that comes back in several clips and has to look the same** (the red suitcase) gets a card like characters and places:
  `cast/<key>` `{"key": "suitcase", "kind": "thing", "name": "Suitcase", "look": "an old red leather suitcase", "at": <ms>}`.

## The places

- `look`: what it is, how big, and the three to six big things that must be there. **Not where they stand:** the user chooses that from
  pictures. Only what the story itself says ("the door on the left opens") stays. What only comes in one clip, a bus, belongs into the
  words of that clip.
- One place is one place at one time of day, and is there once. **The same room at another time** (the next evening, in winter, years later) is
  a place of its own with `from`, the key of the one nearest to it in time and look, between equals the one with the most clips: the board makes its
  pictures from that one's, so walls and furniture stay. Its `look` names them again, and what is different now. An hour later on the same evening is the same place, with `goes` in the clip. **But the place itself is
  different for the rest of a clip** (the big mirror is gone, the wall is broken, the room is full of snow): also a place of its own with `from`, even a minute later, and its `look`
  says what is there instead: "an empty hook where the mirror was". The AI video follows the picture of the place, not the words. Another
  room of the same house, or one that is only like it: no `from`.
- `from` names somebody or a place that is in the project, a character for a character and a place for a place, and never leads back to itself.
- `style`: only when this place is made differently from the rest of the film (a cardboard stage set in a real film, a dream that is drawn): its
  whole look in one line, in place of the film's. An evening or bad weather is no `style`, that stands in `look`.

## The look

- `style`: the look of the whole film in one line: material, light, colours. It goes into every AI video, so **a time of day or a light
  stands in it only when every clip has it**; else it goes into the `look` of its place. The user says nothing about it: "real film", with the
  colours the story has. No feeling ("moody") and nothing about the camera. What the user says about the look counts first.
- `speaks`: only when what they say isn't English: the language.
- A film that is drawn or made by hand: `style` names the medium in words, "flat 2D cartoon, thick dark outlines, bright colors" or "stop motion, everything made of knitted wool".
  Of a film made by hand name the materials too: "stop-motion puppet film, everything of felt and painted wood". The board puts them into every picture of a character and a place and
  into every AI video by itself: `part` and `outfit` say who it is and what one sees, as in any film. When the look changes later, change `film/look` ("A wish in the chat, later") and no character's words; pictures
  that are there stay as they are, and the user makes them again on the board.
- Everything is upright, 9:16. The story or a wish asks for wide: say so at once, in one sentence before you make the clips.

## An example

*Early in the morning Mara opens the kitchen door and calls her dog. Her father sits at the table and says "The gate was open all
night." She takes the leash and runs out. In the park an old man on a bench looks up. "He went to the bridge," he says. In the evening
Mara and the dog come back into the kitchen, and her father laughs.*

| Clip | Words | Who | Where | Seconds |
|---|---|---|---|---|
| 1 | Early in the morning Mara opens the kitchen door and calls her dog. Her father sits at the table and says "The gate was open all night." Mara takes the leash and runs out. | mara, father | morning | 12 |
| 2 | In the park an old man on a bench looks up. "He went to the bridge," he says. | oldman, mara | park | 6 |
| 3 | In the evening Mara and the dog come back into the kitchen, and her father laughs. | mara, dog, father | evening | 6 |

The morning is one clip with three actions: it stays in the kitchen and goes on. The dog isn't in it, she only calls it. The kitchen is there twice, `morning` and
`evening`, which has `"from": "morning"` and names the same things. The way to the park is not told, so there is no clip of it.

## A wish in the chat, later

Read the project first: a document `clips/c2` counts before the clip in `facts`, `cast/<key>` before the character or place there, and one
with `gone` is out. Save what changed, and say in one sentence what is new.

- **Another clip** ("between 2 and 3 she drops the flowers"): `set` `clips/c<next free number>`, `at` between its neighbours, 2.5, at the end
  the last plus 1. Say its new name: "It is Clip 3 now, the ones after it moved up by one."
- **Another text, length, character or place of a clip:** `set` that clip whole, with what changed.
- **A change of a clip that has its 3D** ("Camera 2 closer", "she sits down first"): begin it yourself, first as `asked`, `set` with `ifRev` 0. Then claim it as
  `working` and go on as stage 4 says. `on` is the 3D of the version that plays (`cameras/<id>`, its `scene`), without one the `scene` of `builds/c1`. `cams` stays
  empty: the server takes those of the version that plays. The user then sees the change at the clip and saves it with "Update version 2" or "Save as new":

  ```json
  {"path": "edits/w<ms>", "op": "set", "ifRev": 0, "data": {"kind": "change", "on": "c1-1", "clip": "c1", "line": "<their words>", "state": "asked", "cam": 0, "cams": [], "askedAt": <ms>}}
  ```

- **A camera that is in the story already** ("Close on Ada and the kettle"): not in the clip's `words`. Build the clip's first 3D with it at once, `camera(closer=1.4, also='kettle')`,
  and say it in its `note`: "The camera is close on Ada and the kettle, as your story says." So before each first 3D look in `facts.story` for what it says about the camera there.
  What one `camera(…)` can't do (it moves, it glides past them, "first over her shoulder, then his face"): a change of that clip with it in the same turn, right after its 3D,
  the line as they wrote it. Until then `camera()` stands still and shows everybody, and the 3D's `note` says nothing about the camera.
- **"Build the 3D of Clip 1":** the board does it with a tap. Asked for in the chat, begin the job yourself, always as `asked`, and then go on
  with it as stage 3 says. `set` `builds/c1` with `ifRev` 0:

  ```json
  {"state": "asked", "clip": "c1", "video": "<id of the facts>", "part": {"from": 0, "to": 4}, "who": ["mara"], "text": "<the clip's words>", "past": [], "askedAt": <ms>,
   "ask": {"key": "[\"<the clip's words>\",[\"mara\"],\"kitchen\",4,[]]", "words": "<the clip's words>", "who": ["mara"], "faces": [], "where": "kitchen", "whereBy": "tap",
           "made": {"mara": 1}, "long": 4, "after": 0, "before": null}}
  ```

  `before` is the clip before it in the row; in the same place also `goes`, `on` or `other`, and `other` is then the last entry of `key` too; is one of the two places made from the other, only `on` is an entry there. After `on` that clip's 3D comes first.
  `key` has no spaces between its entries. Is there a `builds/c1` already, or is somebody or the place not in `facts`, or changed since: one sentence, where to tap.
- **Somebody new, a place or a thing:** `set` `cast/<key>`, whole. `kind` is `character`, `place` or `thing`; a place has only `key`, `kind`,
  `name`, `look`, `lookTold`, `from`, `style` with `styleTold`, and `at`. `from` as above; `""` in a card means that the user took it off, leave it so:

  ```json
  {"key": "lady", "kind": "character", "name": "Old lady", "the": "the old lady", "they": "She", "paint": "#8a45c0", "wears": "purple coat", "tall": 158,
   "being": {"group": "person"}, "look": "a woman of about 75, grey hair in a bun, a long purple coat",
   "lookTold": {"text": "a woman of about 75, grey hair in a bun, a long purple coat", "of": "a woman of about 75, grey hair in a bun, a long purple coat"}, "at": <ms>}
  ```
- **Somebody or a place looks different:** `cast/<key>` with the whole new line in `look`, in English, and the same line as its own sentence:
  `"lookTold": {"text": "<the line>", "of": "<the line>"}`. Without that the board takes it for typed and asks you for its sentence. For a
  character with it, always, the whole `being`, for a person `{"group": "person"}`: it replaces the old one. For a place, `room` one higher than it was: then its room is
  built anew when the user asks for a 3D again. **Places made `from` it** have the old room in their own `look`: is the change about something that stays (the stove is
  green now), change theirs in the same save, and say so in one sentence. A `name` with `named` is the user's own: keep it.
- **The look of the film** ("make it warmer"): `set` `film/look` `{"text": "<the whole new line, in English>",
  "told": {"text": "<the line>", "of": "<the line>"}, "at": <ms>}`. It counts from the next picture and the next AI video on.
- **Something comes back that was removed:** `merge` `{"gone": false}`. Never offer what the user removed.
- 3Ds that are there stay until the user asks for new ones.

## A wish about the whole film

"It is autumn now, not summer", when the 3Ds are there. Read the film, find every place that says it, and change them all in this turn:

- the words of the clips (`set` `clips/<n>`, whole), the `look` of the places with `lookTold`, `film/look` when it is in there;
- the lines "What happens" that name it, and what the 3D shows of it: a change of each such clip **with `"repair": true`**, so that it counts at once in
  every version and nobody has to save ten clips. A line the user typed there stays as they wrote it: tell them which;
- wishes and sounds: the user's own words stay, their sentence gets a new `text` (SKILL.md, stage 3, `told`).

`room` in a card stays as it is, unless the room itself is another one: else every 3D there is old.
Answer in a few short sentences: what is new, what stays (the cameras, what they typed), that nothing has to be saved, and which clips have an AI
video from before. Those stay until the user makes them again; what that costs is on the button there.

**Somebody becomes somebody else** (the uncle is an aunt now), in one save: their card `cast/<key>` with `the`, `they`, `look` and `being`; in `facts` the whole
`people`, with their own `part` and the `part` of everybody who names them ("the uncle's son"); and the words of the clips. Then the lines in the 3Ds that name them, with
`repair` as above. What somebody says to them ("Thank you, uncle") is changed too, and you say which spoken words are different now.
**Only another name:** nothing to do. The board and the text for the AI put it in everywhere by themselves. In everything you write from now on stands the new name.
