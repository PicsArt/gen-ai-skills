# Snowy Street

A busy winter street from a picture book, in soft shaded gouache: tall brick houses with rows of lit windows, thick snow
on every ledge, a hazy skyline, a huge decorated tree, and rosy-cheeked people in bobble hats and scarves.

## Look at the demo first

Before drawing, take stills of this style's `previewUrl` ([style index](style-index.md)) with
`picsart_media_video_stills`. Note the figure height, view, line weight, face detail, how full the street is and the
texture. Draw to them.

## Finish

`analog_film_finish` over the whole picture: grain 0.06, grainSize 1, paper 0.14, dust 0, vignette 0.08, tintAmount 0.

## Palette

- sky, top to bottom `#7694ab` `#a3b9c6` `#d9d2c9` `#ecd9bf`
- houses `#8c4a4f` `#b8864a` `#6b7f6d` `#6f8f94`, slate roofs `#4c5a68`, window frames `#f1e6d6`
- lit windows `#f8cb70` with `#fff0be`, on about a third of them
- snow `#eaf1f3`, its shadow `#8ea6c4`
- tree `#1f4a43` `#2b5c4c` `#3b7058` `#5b8d6a`
- people: skin `#f3c6a2`, cheek `#e2705f`, teal coat `#2f7a7c`, detail lines `#33303f`

**The accent is warm red**, `#c8403a`, on a hat, a scarf, a bow, a tram.

## Framing

Street level, with the ground in the lower quarter. The lead character is about 30% of the frame height, low and to one
side. Tall houses close both edges and the skyline shows in the gap between them.

## The medium

- **A painted form, top first:** thin detail lines, a dark tint on the shadow side, a light tint on the lit side, a light
  and a dark chalk coat (opacity 0.4 and 0.32, coverage 0.4, crossed by 50 degrees), then solid paint.
- **Edges and mottling on every layer:** `roughen_edges`, border 2 to 4, scale 12 to 24; `fractal_noise` with
  `replace: false`, scale 9 to 16, contrast 1.05, brightness 0.47.
- **Houses carry the detail:** window bars, sills, cornices, a shop front with an awning, chimneys. Give each house its
  own colour, roof and window rhythm.
- **Snow caps:** a lumpy drift, flat below, with a blue underside, on every roof, sill, awning, lamp and branch.
- **Distance:** mix each farther row toward the haze colour, and drop its detail. Never blur.
- **Warm light:** over dark things, a deep orange radial (`#b87a30`) on a layer with `blendMode: "screen"`. On snow, a
  pale cream pool (`#fdebcf`, opacity 0.4 to 0.7) in normal blend, placed behind whatever stands in it.

## The character

Drawn from shapes, about 3 heads tall, turned a little to one side: a big round head, two dark oval eyes with a white
glint, coral cheeks, a small smile, a knitted hat with a bobble, a scarf, a bell-shaped coat. Each part is its own layer,
parented, with its pivot at the joint. A small dog in a jumper is built the same way.

## Motion habits

- **A slow drift through depth:** five empty parents, far to near, move sideways 10, 26, 46, 74 and 120 px over the shot,
  under one push-in of 1 to 1.05.
- **The street is alive:** a tram or a car crosses behind the characters, windows glow, a scarf end swings.
- **Snow** falls at three sizes and speeds, the largest fastest and in front.
- **One warm change carries the shot:** the tree lights from the bottom up, a window comes on, someone waves.
- Characters blink, look toward the change, and give one small hop or wag.

## Type

No words in the picture unless the story needs them. Then Patrick Hand SC, about 72 px on a 1080 px wide frame, `#33303f`
on the pale sky.

## Frame checklist (on top of [FRAME.md](FRAME.md))

1. Next to a still of the demo, the frame matches in figure size, view, detail, texture and how full the street is.
2. Three depths read at once: hazy skyline, houses, characters.
3. Snow stays white and blue; no light pool on it looks like sand.
4. The lead's face stands clear of windows, tree lights and traffic.

## Build with the tools

Build one scene with `picsart_scene_patch`: sky, skyline, far houses, near houses, street, tree, traffic, lamp,
characters, snow. Make it 60 px larger than the frame and place it as a `scene_ref` with `fit: "none"` that carries only
the finish. Check full-size stills for texture, then a contact sheet for motion.

## Do / don't

- **Do** fill the street, then keep the ground around the lead quiet.
- **Don't** turn a character or a car round in one shot; cut to a new view instead.
- **Don't** use an ink outline round a form, neon, glossy light or the `watercolor` effect.
- Not [storybook dusk](storybook-dusk.md): that one is a quiet high place with open sky; this is a full street.
- Not [watercolour storybook](watercolour-storybook.md): that one is thin wash with an ink line; this is opaque.
- Not [snow globe](snow-globe.md): that one is a miniature in glass; here the viewer stands in the street.

## Originality guard

Invent the city, the people and the shop signs. Do not copy a named illustrator's characters or compositions.

## Proven on

The girl who lit the tree: a girl lifts a paper star and a street tree lights up (9 s, 1080×1920, reviewed on contact
sheets). Not proven: talking, walking, other seasons.
