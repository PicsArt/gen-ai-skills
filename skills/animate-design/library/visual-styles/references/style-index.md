# Style index

One row per style the picker offers. `id` is the recipe id: fetch it with `picsart_scene_recipe`
(`name: "visual-styles"`, `reference: "references/<id>.md"`). `previewUrl` is the video shown on the tile.
For Animate Design, `sceneUrl` links the editable example when available. An empty cell means use the
preview and recipe. The video may show only the opening seconds of the scene.

- `category`: one of fourteen names (Cartoon & TV, Anime & Manga, Paper, Clay & Craft, Ink & Sketch, Pop & Print, Retro & Neon,
  Explainers & Data, Toy, 3D & Technical, Screen & Broadcast, Lookbooks, Travel & Albums,
  Shop & Promo, Photo Effects, Video Collage), at most 40 characters, on every row. A style board passes it
  as the `category` of each card, and the picker groups the cards under chips.

The four columns `words`, `rows`, `cast` and `score` apply to film rows only, and say how a film in that style is
planned; an empty cell takes the defaults in [the film flow](animated-story-flow.md), and all other rows leave them empty.

- `words`: how the plan's words reach the viewer, comma-separated from `voice-over`, `lip-sync`, `captions`
  (which also covers speech balloons), `intertitles` and `sound-words` (drawn words for sounds); `none` is a style
  with no words.
- `rows`: what a row of the plan is: `shots`, `panels` or `drawing` (one drawing cut by bars).
- `cast`: `rig` builds a rig; `shapes` draws the figures without one; `pictures` cuts every character from
  generated pictures into a puppet; `poses` draws every key pose as its own whole picture and cuts from one to the
  next, with no puppet and no in-between.
- `score`: `first` plans the sound before the picture, `last` after it.

A recipe's character is the one its proof drew: it shows how a figure is built in that style, never who or how many
may appear. Draw every character the story asks for the same way.

| id | label | category | use | words | rows | cast | score | notes | previewUrl | sceneUrl |
|---|---|---|---|---|---|---|---|---|---|---|
| `classic-cartoon` (default) | Classic cartoon | Cartoon & TV | film |  |  |  |  | thick outlines, flat bright colour, bouncy friendly motion | https://pcdn.picsart.com/templates-cdn/d511fc64-1742-40e5-80e3-fbdca676fbdb.mp4 |  |
| `simple-shapes` | Simple shapes | Cartoon & TV | film |  |  | shapes |  | primitive shapes under one even slate line, flat colour, the shape-built rig acting | https://pcdn.picsart.com/templates-cdn/751654e5-6009-4edb-8183-3a5f407f91a0.mp4 |  |
| `lofi-room` | Lofi room | Cartoon & TV | film |  |  | shapes |  | a lamp-lit night room: a reader in an armchair, rain on the window, a steaming cup, swaying plants, a seamless slow loop | https://pcdn.picsart.com/templates-cdn/5a75dc5b-e962-49f0-848b-b16c60fb26c0.mp4 |  |
| `kid-show` | Kid show | Cartoon & TV | film |  |  | pictures |  | a cartoon for young children cut from pictures: thin coloured lines, soft cel shading, big friendly eyes, bright clear colour | https://pcdn.picsart.com/templates-cdn/6c9624e0-9171-4bd5-b630-11e10887cf39.mp4 |  |
| `cel-anime` | Cel anime | Anime & Manga | film |  |  |  |  | flat summer skies, two-tone clouds, wind in the grass | https://pcdn.picsart.com/templates-cdn/c890ad7b-5d8d-4908-9ca5-940e67c9e7ae.mp4 |  |
| `painted-anime` | Painted anime | Anime & Manga | film |  |  |  |  | hand-painted film backgrounds in depth, cel-shaded characters walking through them | https://pcdn.picsart.com/templates-cdn/a2b8e08c-9086-4a8d-83dd-69ba1063f6dd.mp4 |  |
| `retro-anime` | Retro 90s anime | Anime & Manga | film |  |  | pictures |  | hand-painted cels shot on film: muted warm colour, soft lines, glowing highlights, grain, a weaving 4:3 picture | https://pcdn.picsart.com/templates-cdn/6a7618bd-4935-4bcd-82d1-dade4fe9d4f8.mp4 |  |
| `pastel-anime` | Pastel anime | Anime & Manga | film |  |  | pictures |  | pastel anime characters cut from pictures, thin tinted lines, soft cel shading, star and sparkle magic | https://pcdn.picsart.com/templates-cdn/e0034196-8d54-4e7a-aab4-650f02f30c94.mp4 |  |
| `action-anime` | Action anime | Anime & Manga | film |  |  | poses |  | bold dark outlines, hard two-tone shading, drawn key poses held between fast moves, speed lines, impact frames and camera shake | https://pcdn.picsart.com/templates-cdn/2704f269-6a8d-4e1d-8d54-be421cad50f6.mp4 |  |
| `chibi-anime` | Chibi anime | Anime & Manga | film |  |  | pictures |  | tiny big-headed characters cut from pictures, a bold round line, snappy squash and stretch, reaction marks on a flat colour card | https://pcdn.picsart.com/templates-cdn/d5b5b301-5aac-436b-8f08-ee55c561aa5c.mp4 |  |
| `watercolour-anime` | Watercolour anime | Anime & Manga | film |  |  | pictures |  | anime characters and places in pale watercolour washes, soft pencil lines, paper showing, slow drifting motion | https://pcdn.picsart.com/templates-cdn/b4043214-ea8d-4a59-a1c1-d9df406c6989.mp4 |  |
| `night-city-anime` | Night-city anime | Anime & Manga | film |  |  | pictures |  | neon signs over a wet street, rain, picture characters graded for night with a coloured rim | https://pcdn.picsart.com/templates-cdn/f6b58545-7985-471c-92ee-4b15881370db.mp4 |  |
| `rubber-hose` | Rubber hose | Cartoon & TV | film |  |  | shapes |  | black-and-cream ink, tube limbs, everything bounces on the beat | https://pcdn.picsart.com/templates-cdn/47041f8c-be2c-4d51-b9f7-070bd974c8e8.mp4 |  |
| `cut-paper` | Cut paper | Paper, Clay & Craft | film |  |  | shapes |  | textured paper layers, stop-motion bounce | https://pcdn.picsart.com/templates-cdn/1c87d882-6d46-431b-a304-32b81806d2c7.mp4 |  |
| `paper-playhouse` | Paper playhouse | Paper, Clay & Craft | film |  |  | shapes |  | a snowy-night paper theatre: curtains part, flats slide in from the wings, a puppet fox on a rod crosses the stage in a warm pool of light, soft shadows and a slow push | https://pcdn.picsart.com/templates-cdn/f00abe4a-a854-4143-96c2-51d890f9b49c.mp4 |  |
| `watercolour-storybook` | Watercolour storybook | Paper, Clay & Craft | film | captions |  |  | first | dusk washes with soft bleeding edges, a wobbling ink line, added window light, lyric words filling on the beat | https://pcdn.picsart.com/templates-cdn/8b49356c-f3f9-4182-8bfa-7ea2e3e3a445.mp4 |  |
| `misty-watercolour` | Misty watercolour | Paper, Clay & Craft | film |  |  | shapes |  | thin washes slipping off a fine brown ink line, drifting sea mist, one slow push-in as the light goes from dawn to lamp-lit night | https://pcdn.picsart.com/templates-cdn/83d038fe-d8ba-47e5-ad77-bb03e718ef37.mp4 |  |
| `night-forest` | Night Forest | Paper, Clay & Craft | film | captions |  | shapes |  | a dense mottled forest at night in mossy greens, dark leaves framing the corners, one warm glow travelling with a big-eyed animal, short talk in paper balloons | https://pcdn.picsart.com/templates-cdn/bd3ee0bb-3b5e-457d-9150-d4d8adeb3d83.mp4 |  |
| `shadow-puppet` | Shadow puppet | Paper, Clay & Craft | film |  |  | shapes |  | black silhouettes against a warm lit screen | https://pcdn.picsart.com/templates-cdn/95c3089e-cd01-4ccf-9a03-6aac5b61a44d.mp4 |  |
| `manga-panels` | Manga panels | Anime & Manga | film | captions, sound-words | panels |  |  | black-and-white panels, screentone, speed lines, sound effects | https://pcdn.picsart.com/templates-cdn/e73a5447-9081-4091-89e2-fe3c2b292530.mp4 |  |
| `midcentury-toon` | Mid-century toon | Cartoon & TV | film |  |  | shapes |  | angular figures, flat retro shapes, mustard and teal | https://pcdn.picsart.com/templates-cdn/d6161282-641d-4359-bb56-efd3c5da20bb.mp4 |  |
| `silhouette-rhythm` | Silhouette rhythm | Paper, Clay & Craft | film | captions | drawing | shapes | first | black shapes on bold colour fields that switch with the beat | https://pcdn.picsart.com/templates-cdn/d543fba6-7887-4b87-97ba-1afc761b023c.mp4 |  |
| `retro-future-toon` | Retro-futurism | Cartoon & TV | film |  |  | shapes |  | dusk planet, atom-sign house, saucer and rocket in ink and flat colour | https://pcdn.picsart.com/templates-cdn/8cfb26e6-6588-4830-a28a-fcfc8afb2209.mp4 |  |
| `pop-up-book` | Pop-up book | Paper, Clay & Craft | film |  |  |  |  | paper scenery folds up off an open book, camera sways | https://pcdn.picsart.com/templates-cdn/0937d1b5-bc8f-4546-826c-681e6f50b8f0.mp4 |  |
| `origami-world` | Origami world | Paper, Clay & Craft | film |  |  |  |  | hills and buildings fold up out of flat paper, panel by panel | https://pcdn.picsart.com/templates-cdn/c5e55269-bc31-4ac4-9a4b-46c0f68123e2.mp4 |  |
| `clay-on-twos` | Clay animation | Paper, Clay & Craft | film |  |  | shapes |  | soft plasticine lumps, trembling outline, held every second frame | https://pcdn.picsart.com/templates-cdn/2848eae5-e1a9-4b51-a346-77967d915bd1.mp4 |  |
| `clay-3d` | 3D claymation | Paper, Clay & Craft | film |  | shots | shapes |  | hand-sculpted plasticine figures with fingerprints and dents, matte clay world, 12 fps on ones, close-ups (3D) | https://pcdn.picsart.com/templates-cdn/0990665e-6a12-4efe-9aa1-74a279874b22.mp4 |  |
| `silent-reel` | Silent film | Cartoon & TV | film | intertitles |  | shapes |  | grey slapstick with iris, intertitle, flicker and scratches | https://pcdn.picsart.com/templates-cdn/278be1ad-dbe3-4141-9412-47c10ab3cac1.mp4 |  |
| `one-line` | Continuous line | Ink & Sketch | film |  |  | shapes |  | a single unbroken ink line draws the picture and erases itself | https://pcdn.picsart.com/templates-cdn/7db45122-e998-43df-b08b-e0b17e9230ac.mp4 |  |
| `stick-figure` | Stick figure | Cartoon & TV | film |  |  | shapes |  | stroke-only figures, round heads, plain coloured ground, slapstick action | https://pcdn.picsart.com/templates-cdn/d1eeade9-7e14-4fa8-9c25-1b65510c3063.mp4 |  |
| `stained-glass` | Stained glass | Paper, Clay & Craft | film |  |  | shapes |  | jewel panes between lead, lit from the centre, beams and glare | https://pcdn.picsart.com/templates-cdn/faffcd06-aaa2-497b-9bc8-feb4d9394f33.mp4 |  |
| `woodblock-print` | Woodblock print | Ink & Sketch | film |  |  | shapes |  | graded sky, red sun, flat blues, scale-wave sea | https://pcdn.picsart.com/templates-cdn/ff11c927-c4a0-4057-b8ec-12fb68bb87db.mp4 |  |
| `ink-wash` | Ink wash | Ink & Sketch | film |  |  | shapes |  | grey washed hills with one heavy brush edge on warm paper, drifting mist, a red sun, a boat bobbing, a swallow, willows swaying | https://pcdn.picsart.com/templates-cdn/77a22c73-43f6-4336-887a-9c2f7d9dfa09.mp4 |  |
| `woodblock-cartoon` | Woodblock cartoon | Ink & Sketch | film |  |  | pictures |  | a cartoon as a series of Japanese colour woodblock prints: still printed poses swapped and held, a walk of a few drawings with planted feet, flat colour in a bold line, cloth patterns, graded skies, one red | https://pcdn.picsart.com/templates-cdn/1123d039-f058-4409-92c4-bf703fd1fb35.mp4 |  |
| `stick-explainer` | Whiteboard explainer | Explainers & Data | film |  |  | shapes |  | stick figure, idea bulb, arrow and chart drawn on | https://pcdn.picsart.com/templates-cdn/577f59b2-36d5-40be-9c66-cfd4f88fd9b0.mp4 |  |
| `woodcut` | Woodcut | Ink & Sketch | film |  |  | shapes |  | black ink block with tapered white gouge marks, carved in by steps | https://pcdn.picsart.com/templates-cdn/79f7d04e-c029-4b14-9178-49d22b5775c1.mp4 |  |
| `line-boil-sketch` | Line-boil sketch | Ink & Sketch | film |  |  |  |  | pencil outlines that wobble each frame, drawn stroke by stroke | https://pcdn.picsart.com/templates-cdn/36297a22-6eb7-488a-86a3-262a45ad905f.mp4 |  |
| `quiet-ink` | Quiet ink | Ink & Sketch | film |  |  | shapes |  | uneven hand-inked outline with hatching, flat muted colour on paper grain, one quiet figure or place a shot, a few hand-lettered words | https://pcdn.picsart.com/templates-cdn/10165680-a439-49e4-a830-a36d88c64f4a.mp4 |  |
| `brick-toy` | Brick stop-motion | Toy, 3D & Technical | film |  | shots | shapes |  | glossy studded bricks on a wooden desk, macro focus, figures on twos (3D) | https://pcdn.picsart.com/templates-cdn/65c9c269-e431-484a-bc40-f19768dc24aa.mp4 |  |
| `blocky-world` | Blocky world | Toy, 3D & Technical | film |  | shots | shapes |  | a world of 1 m blocks with crisp 8×8 texels: teal turf, orange soil, hard sun shadows, a slow camera over stepped terrain, with walking blocky figures (3D) | https://pcdn.picsart.com/templates-cdn/ea563ba0-83e8-4f4d-a2c9-1c1ced1dc2cb.mp4 |  |
| `picture-cutout` | Picture cut-out | Paper, Clay & Craft | film |  |  | pictures |  | paper-craft pictures (the tile's look; storybook only on request) cut along their own edges, puppets on joints, a set that drifts and sways | https://pcdn.picsart.com/templates-cdn/82345a09-639b-4600-8519-b673beb1b390.mp4 |  |
| `flat-ink-cast` | Flat ink cast | Cartoon & TV | film |  |  |  |  | one thick even black line, flat muted fills, calm held acting on twos, a loud red accent | https://pcdn.picsart.com/templates-cdn/12398a5d-327d-48ae-a80a-885aef40ddde.mp4 |  |
| `swiss-grid` | Swiss grid | Pop & Print | graphic |  |  |  |  | hairline grid, one red circle, snapping moves, huge flush-left type | https://pcdn.picsart.com/templates-cdn/0d601d9f-1303-48a2-a463-854b387c0e17.mp4 |  |
| `pictogram` | Pictogram | Explainers & Data | explainer |  |  |  |  | one repeated icon counts in, one row changes colour, bars grow | https://pcdn.picsart.com/templates-cdn/b9e8819a-bdac-42df-9bbd-8574dc167f95.mp4 |  |
| `bauhaus-poster` | Bauhaus poster | Pop & Print | graphic |  |  |  |  | circle, square, half circle, bars, a heavy grotesque, a final quarter turn | https://pcdn.picsart.com/templates-cdn/56716f50-e366-47bc-93c2-815c315a6f10.mp4 |  |
| `deco-title` | Deco title | Pop & Print | graphic |  |  |  |  | gold on navy, fanned rays, stepped frame, shimmer on the letters | https://pcdn.picsart.com/templates-cdn/ba768410-c326-49b4-976f-d8c53c39a1c1.mp4 |  |
| `memphis-pop` | Memphis pop | Pop & Print | graphic |  |  |  |  | pastels, squiggles, blobs, confetti, heavy outlined type | https://pcdn.picsart.com/templates-cdn/46f9bf2a-f5b7-4d9a-9a2e-1e7c6b2481e8.mp4 |  |
| `popart-burst` | Pop-art burst | Pop & Print | graphic |  |  |  |  | Ben-Day dots, primary colours, action lines, one loud DING | https://pcdn.picsart.com/templates-cdn/a0a8a23e-0e33-4d10-98a2-9656b3fdd21c.mp4 |  |
| `comic-panels` | Comic panels | Pop & Print | explainer |  |  |  |  | tinted dotted panels, balloons, a story across three panels | https://pcdn.picsart.com/templates-cdn/f49d3ddf-1bea-4b36-892e-bca4d65e6339.mp4 |  |
| `silkscreen` | Silkscreen | Pop & Print | graphic |  |  |  |  | two inks multiply, off-register plates, stipple edges | https://pcdn.picsart.com/templates-cdn/4568e9e6-cff5-4845-a49d-3196dd3cd945.mp4 |  |
| `riso-overprint` | Riso overprint | Pop & Print | graphic |  |  |  |  | pink and blue overprint, speckled edges, stepped misregistration | https://pcdn.picsart.com/templates-cdn/d847bca8-62a5-4b98-92d9-65b5263250f5.mp4 |  |
| `print-dossier` | Print dossier | Pop & Print | explainer |  |  |  |  | an archive sheet toned in dots, two spot inks overprinting, tabs, a reference line and a red stamp that slams in | https://pcdn.picsart.com/templates-cdn/cf53b3ab-f3c2-4a0d-98c6-d48c77563fdd.mp4 |  |
| `silhouette-titles` | Silhouette titles | Pop & Print | graphic |  |  |  |  | a red field, a cream moon, black jagged-cut figures and pines, a walking figure and dog, crows and a chunky stencil word | https://pcdn.picsart.com/templates-cdn/19d824e3-eded-4b5e-aba9-1b6a8c326480.mp4 |  |
| `one-bit-dither` | One-bit dither | Retro & Neon | explainer |  |  |  |  | greys drawn first, then noise and levels give a dither | https://pcdn.picsart.com/templates-cdn/576e5db2-7891-460e-beab-b30b73c40677.mp4 |  |
| `neon-tubes` | Neon tubes | Retro & Neon | graphic |  |  |  |  | white-core tubes, glow, stuttering flicker, a pink cat | https://pcdn.picsart.com/templates-cdn/ffd3ede1-e032-43bf-bc60-d436d6240d3c.mp4 |  |
| `synthwave` | Synthwave | Retro & Neon | graphic |  |  |  |  | striped sun, neon grid rolling toward you, wire mountains, chrome title | https://pcdn.picsart.com/templates-cdn/750acd0a-b541-4850-a10a-e6f7d74e06fa.mp4 |  |
| `y2k-gloss` | Y2K gloss | Retro & Neon | graphic |  |  |  |  | fat aqua gel letters, a chrome ring, rising bubbles, a pink jelly icon, a cut orange sun over a grid floor | https://pcdn.picsart.com/templates-cdn/635ed09c-689a-46da-a3dc-18c00e64220d.mp4 |  |
| `vhs-tape` | VHS tape | Retro & Neon | graphic |  |  |  |  | split red/green/blue title, tape noise, scanlines, a PLAY mark, glitch bursts | https://pcdn.picsart.com/templates-cdn/c57b867a-19c7-4040-ac5a-101647b1e283.mp4 |  |
| `goo-blobs` | Goo blobs | Retro & Neon | explainer |  |  |  |  | blur and threshold merging blobs, a gradient tint, a glass outline | https://pcdn.picsart.com/templates-cdn/1e6afc68-4f06-4476-8f74-3cb362788e84.mp4 |  |
| `firefly-night` | Firefly night | Retro & Neon | explainer |  |  |  |  | particle fireflies, one glow, hills and foreground blades | https://pcdn.picsart.com/templates-cdn/834f009c-73be-4986-a60c-a4db9d35e34e.mp4 |  |
| `chalkboard` | Chalkboard | Ink & Sketch | explainer |  |  |  |  | chalk strokes with stipple, outlines only, handwritten labels | https://pcdn.picsart.com/templates-cdn/824ab049-e4ec-43c4-aa31-0d4538348ae0.mp4 |  |
| `pen-plotter` | Pen plotter | Ink & Sketch | explainer |  |  |  |  | one ink, hatch by repeater, clipped passes, drawn pass by pass | https://pcdn.picsart.com/templates-cdn/ca753dde-f585-4a3f-b1a3-6138e9c64607.mp4 |  |
| `paper-map-comic` | Paper map comic | Paper, Clay & Craft | explainer |  |  |  |  | a comic page of cut-paper countries, a lighter patch slapped over a border, a stamp, panels that slide, a paper puppet with a bubble | https://pcdn.picsart.com/templates-cdn/d0b0a425-c945-4be0-ba61-229ec7c4d72a.mp4 |  |
| `layered-lightbox` | Layered lightbox | Paper, Clay & Craft | graphic |  |  |  |  | paper sheets darker toward the front over a bright back glow, soft cast shadows, warm windows, a dolly that separates the sheets | https://pcdn.picsart.com/templates-cdn/0434df63-0b9d-4734-b338-e911e859e4d4.mp4 |  |
| `paper-fold` | Paper fold | Paper, Clay & Craft | graphic |  |  |  |  | hinged flaps, perspective turn, motifs revealed edge-on | https://pcdn.picsart.com/templates-cdn/c7a7ed29-5f73-45f4-82b4-6b53389a70ef.mp4 |  |
| `kinetic-type` | Kinetic typography | Pop & Print | graphic |  |  |  |  | one word per beat, flipping palettes, punch zoom, a stacked lockup | https://pcdn.picsart.com/templates-cdn/ad354057-2a2c-4a99-84ee-241a852c0b7f.mp4 |  |
| `space-explainer` | Space explainer | Explainers & Data | explainer |  |  |  |  | navy sky, ringed planet, one red rocket, path-following craft | https://pcdn.picsart.com/templates-cdn/bf3970f8-1a87-492d-a1c8-70a140fb9df7.mp4 |  |
| `glow-explainer` | Glow explainer | Explainers & Data | explainer |  |  |  |  | flat shapes on navy, soft glows, small bean-shaped people, one zoom across scales | https://pcdn.picsart.com/templates-cdn/78eed0c4-1f4b-4bb5-8cf4-0f5a89f12f2f.mp4 |  |
| `isometric-town` | Isometric town | Toy, 3D & Technical | explainer |  |  |  |  | three-tone blocks, 2:1 projection, depth order by z, one warm car | https://pcdn.picsart.com/templates-cdn/5b93a53e-57c0-417d-9af4-2cd1e9f777cb.mp4 |  |
| `tilt-shift-town` | Tilt-shift town | Toy, 3D & Technical | graphic |  |  |  |  | a miniature toy city seen from above (a real 3D scene): pastel blocks, cars looping, a light sweeping across the day, a sharp middle strip with blurred top and bottom, a running clock | https://pcdn.picsart.com/templates-cdn/484546d1-3cda-42fe-9971-61224f3c1606.mp4 |  |
| `transit-map` | Transit map | Explainers & Data | explainer |  |  |  |  | 45-degree lines, one colour per line, interchange hubs, running trains | https://pcdn.picsart.com/templates-cdn/2adfa0d0-7fed-45cd-886a-e40d15b45584.mp4 |  |
| `route-map` | Route map | Explainers & Data | explainer |  |  |  |  | soft sea and land, red dashed route, pins, camera pans, fixed title | https://pcdn.picsart.com/templates-cdn/69e66412-00a8-4424-b54a-28a7c77f79d6.mp4 |  |
| `contour-trail` | Contour trail | Explainers & Data | explainer |  |  |  |  | a survey map of a walk: nested wobbly contour lines sketch on, a pale lake, a dashed red route from a start pin over a hill to a flag, small height pills | https://pcdn.picsart.com/templates-cdn/39cee6a0-a65d-4d0f-98f7-0295486362c2.mp4 |  |
| `soft-toy-3d` | Soft toy 3D | Toy, 3D & Technical | graphic |  |  |  |  | pastel glossy toy plastic: hex tiles popping in ring by ring, meshed gears, squashing boxes, soft lilac shadows, a swaying camera | https://pcdn.picsart.com/templates-cdn/00540e33-689d-4497-966a-c1733935eea4.mp4 |  |
| `blueprint` | Blueprint | Toy, 3D & Technical | graphic |  |  |  |  | white line on blueprint blue, dashed construction lines, dimensions, a swinging part | https://pcdn.picsart.com/templates-cdn/49738030-b947-4386-a28c-32436a8380f7.mp4 |  |
| `assembly-manual` | Assembly manual | Toy, 3D & Technical | explainer |  |  |  |  | line art, one orange accent, guides, numbered discs, quantity badge | https://pcdn.picsart.com/templates-cdn/8668bfd1-4347-4d00-8000-aa708ed20f0f.mp4 |  |
| `exploded-view` | Exploded view | Toy, 3D & Technical | graphic |  |  |  |  | cool greys, one amber part, staggered pull, labelled leaders | https://pcdn.picsart.com/templates-cdn/7f1cf4e0-d653-48a0-8e8b-fad278562084.mp4 |  |
| `factory-loop` | Factory loop | Toy, 3D & Technical | explainer |  |  |  |  | one loop period, press red, mint scan line, state change on processing | https://pcdn.picsart.com/templates-cdn/6cfb7e47-cab0-4f27-84f7-ebdb400bbccd.mp4 |  |
| `data-bars` | Infographic bars | Explainers & Data | explainer |  |  |  |  | grid, grey bars, one red story bar, values on tips, average line | https://pcdn.picsart.com/templates-cdn/c62f9864-0c4b-420d-ada0-7ff1b682da36.mp4 |  |
| `spreadsheet` | Spreadsheet | Explainers & Data | explainer |  |  |  |  | light grid, green selection, formula bar, mono type | https://pcdn.picsart.com/templates-cdn/d4d66259-05c2-48e0-870e-2c57226fcc74.mp4 |  |
| `sketchnote` | Sketchnote | Ink & Sketch | explainer |  |  |  |  | wobbly ink line, handwriting, line boil, yellow highlighter | https://pcdn.picsart.com/templates-cdn/ca7fcd24-9354-446b-835f-da784e1c841b.mp4 |  |
| `one-pen-marker` | One pen marker | Ink & Sketch | explainer |  |  |  |  | one marker on blank sheets: black for structure, blue for the facts, red for the question and answer, camera moves between sheets | https://pcdn.picsart.com/templates-cdn/8b81b202-d8f0-47f6-98fe-00450115ca94.mp4 |  |
| `illuminated-page` | Illuminated page | Ink & Sketch | explainer |  |  |  |  | a vellum book page written live: a red blackletter heading, a blue drop cap, lines a quill uncovers, vines growing up both margins | https://pcdn.picsart.com/templates-cdn/842d09c9-b152-4d65-bb21-9398b5ae6fa4.mp4 |  |
| `telestrator` | Telestrator | Screen & Broadcast | explainer |  |  |  |  | striped pitch, marker yellow, pulse ring, dashed run line | https://pcdn.picsart.com/templates-cdn/6d6756f6-50ae-4e7d-b70e-952f794f7c05.mp4 |  |
| `news-package` | News package | Screen & Broadcast | graphic |  |  |  |  | navy and white bars, red live badge, looping ticker, safe margins | https://pcdn.picsart.com/templates-cdn/1a53ef55-3caa-431a-b92e-40db850a7b31.mp4 |  |
| `gameshow-countdown` | Gameshow countdown | Screen & Broadcast | graphic |  |  |  |  | pink ring, chasing bulbs, one expression text layer counting down, gold answer | https://pcdn.picsart.com/templates-cdn/e3a80359-0d31-4b2c-9cd2-fbf74ef42657.mp4 |  |
| `keynote-reveal` | Keynote reveal | Screen & Broadcast | graphic |  |  |  |  | black field, slow eases, white shine, a line of specs | https://pcdn.picsart.com/templates-cdn/38a88f81-e41e-4bb4-b216-0fedbf62a01e.mp4 |  |
| `terminal` | Terminal | Screen & Broadcast | explainer |  |  |  |  | dark window, orange prompt, mono text, stepped progress | https://pcdn.picsart.com/templates-cdn/039006e4-ec05-45a2-a0fc-5fd37e760ef0.mp4 |  |
| `device-mockup` | Device mockup | Screen & Broadcast | graphic |  |  |  |  | a bright promo: a dark phone with a habit list ticking itself off, a split ink and coral headline | https://pcdn.picsart.com/templates-cdn/8de33a05-4d26-4a32-aed2-257052f555e2.mp4 |  |
| `chat-thread` | Chat thread | Screen & Broadcast | graphic |  |  |  |  | a dark violet phone chat: pill bubbles popping in left and right, three-dot typing bubbles, timestamps and a message bar | https://pcdn.picsart.com/templates-cdn/401be2ea-b2a8-467a-89ec-42fd785d939b.mp4 |  |
| `phosphor-scope` | Phosphor scope | Screen & Broadcast | explainer |  |  |  |  | graticule, green trace with afterglow, settling readouts, flicker | https://pcdn.picsart.com/templates-cdn/dbe72cc8-a4ec-465c-a62e-4669cc59f1b7.mp4 |  |
| `hologram-hud` | Hologram HUD | Screen & Broadcast | explainer |  |  |  |  | one cyan at several opacities, scan band, brackets, projection flicker | https://pcdn.picsart.com/templates-cdn/843f7dad-31f6-44a4-82ce-887edf893e3e.mp4 |  |
| `circuit-board` | Circuit board | Screen & Broadcast | explainer |  |  |  |  | 45-degree traces, mint pulses, lit pads, glowing core | https://pcdn.picsart.com/templates-cdn/a89815f1-ab90-4d8a-b239-ad38bc0c8d0e.mp4 |  |
| `weather-cards` | Weather cards | Explainers & Data | explainer |  |  |  |  | sky gradient, white cards, spinning sun, drifting cloud, falling rain | https://pcdn.picsart.com/templates-cdn/7609fc7f-99c7-4ded-a1d0-b8e615d3d467.mp4 |  |
| `audio-ring` | Audio ring | Screen & Broadcast | graphic |  |  |  |  | cyan to violet ring, beat pulse, drifting particles, no audio input | https://pcdn.picsart.com/templates-cdn/8e950347-e6a3-43e4-944c-901c59e5ed03.mp4 |  |
| `mosaic-reveal` | Mosaic reveal | Retro & Neon | graphic |  |  |  |  | coarse grid, ripple start times, flip to picture, yellow origin | https://pcdn.picsart.com/templates-cdn/4750f3db-3738-4090-b5d9-570fc3e8db63.mp4 |  |
| `math-explainer` | Math explainer | Explainers & Data | explainer |  |  |  |  | dark board, blue curve, serif equations, yellow result | https://pcdn.picsart.com/templates-cdn/81bc6caf-d551-44f9-a863-f9282e5d91a5.mp4 |  |
| `station-cutaway` | Station cutaway | Explainers & Data | explainer |  |  |  |  | a production line as a cut-open building: numbered rooms, one colour per output through pipe, machine and tag, belts that never stop, a push into one room | https://pcdn.picsart.com/templates-cdn/59373ae1-f192-4a29-82a2-85ab5eec250a.mp4 |  |
| `flat-explainer` | Flat explainer | Explainers & Data | explainer |  |  |  |  | flat people, no outlines, popping UI cards, a chart that builds itself | https://pcdn.picsart.com/templates-cdn/6b9cf8ed-e83d-454e-a2bf-62efaae065b7.mp4 |  |
| `grain-editorial` | Grain editorial | Cartoon & TV | explainer |  |  |  |  | painted paper grain, no outlines, deadpan side-glancing people, one chalk word per beat | https://pcdn.picsart.com/templates-cdn/6817408f-bb84-4b5b-a55f-6f39431540b4.mp4 |  |
| `pixel-hop` | Pixel art | Retro & Neon | film |  |  | shapes |  | whole-pixel steps, fixed palette, twos timing, circular iris | https://pcdn.picsart.com/templates-cdn/f5182692-a058-4c17-9cd2-9558fbb86b7a.mp4 |  |
| `tone-on-tone-flat` | Tone-on-tone flat | Cartoon & TV | film |  |  | shapes |  | one salmon world, no outlines, big-headed noodle people, eyes that act, a camera slide | https://pcdn.picsart.com/templates-cdn/582460d8-d710-4965-884e-4b46fa0c63b6.mp4 |  |
| `nursery-rhyme` | Nursery rhyme | Cartoon & TV | film | captions |  | shapes |  | a vertical sing-along: one round soft-shaded SVG animal per line with big glossy eyes, soft storybook places, all painted over with oil-pastel strokes, big rounded white captions with the key word lit in yellow | https://pcdn.picsart.com/templates-cdn/33fe8574-b3f2-4d24-9df8-88c2a1e9a51e.mp4 |  |
| `documentary-collage` | Documentary collage | Pop & Print | explainer |  |  |  |  | sepia prints taped at a tilt, sticker cut-outs, one red disc with a year, a dashed route and a stamp | https://pcdn.picsart.com/templates-cdn/45ab35fd-5ef9-434f-9fcd-b23dffa75106.mp4 |  |
| `dark-tech-explainer` | Dark tech explainer | Explainers & Data | explainer |  |  |  |  | near-black dot field, one glowing hero, an amber focus walking a step rail, captions in their own band | https://pcdn.picsart.com/templates-cdn/26fbd3ab-927f-43d6-9e8a-c6cbb1bf76b7.mp4 |  |
| `studio-reel` | Studio reel | Pop & Print | graphic |  |  |  |  | big condensed type on a ground that changes every shot, a fixed frame of corner marks with a counter, slats and an iris as transitions, one magenta slam at the end | https://pcdn.picsart.com/templates-cdn/4b3a6c48-ee94-4e87-9e1e-611360506a0a.mp4 |  |
| `wooden-wonders` | Wooden Wonders | Paper, Clay & Craft | film | none | shots | shapes | last | An axle, a carved figure and a moving prop tell a mechanical story. Each strike releases drawn notes. | https://pcdn.picsart.com/templates-cdn/3fb905e4-5f66-454a-a7ff-9b8f2cf05734.mp4 |  |
| `snow-globe` | Snow Globe | Toy, 3D & Technical | film | intertitles | shots | shapes | last | A tiny snowy world rotates inside a fixed glass rim. The greeting stays readable on the base. | https://pcdn.picsart.com/templates-cdn/579258e7-4d86-4460-9c0b-27350ad6e0ad.mp4 |  |
| `advent-doors` | Advent Doors | Paper, Clay & Craft | film | intertitles | shots | shapes | last | A decorated cabinet opens in order. Every printed door folds into a shelf before its surprise emerges. | https://pcdn.picsart.com/templates-cdn/3be004db-4951-44c4-a0b3-9f311b65a9b0.mp4 |  |
| `window-stories` | Window Stories | Cartoon & TV | film | none | shots | shapes | last | Two illustrated actors in separate 3D rooms share one prop. A catch changes both performances. | https://pcdn.picsart.com/templates-cdn/c69b92eb-c89b-4522-b12d-e6debd43d857.mp4 |  |
| `screen-face` | Screen Face | Toy, 3D & Technical | film | none | shots | shapes | last | A drawn face acts on a moving 3D head. A butterfly landing on the antenna changes the expression. | https://pcdn.picsart.com/templates-cdn/8cfc36c4-fa30-4533-86d3-398bdc0a2b1f.mp4 |  |
| `wild-stride` | Wild Stride | Cartoon & TV | film | none | shots | shapes | last | A hand-drawn runner crosses a moving 3D course. The gait compresses, clears an obstacle and resumes. | https://pcdn.picsart.com/templates-cdn/bc441eba-e4ca-4d84-a3b2-cd3264dab294.mp4 |  |
| `wish-party` | Wish Party | Cartoon & TV | film | none | shots | rig | last | A rigged 3D guest acts between illustrated decorations and a foreground cake. The candle flames respond to the performance. | https://pcdn.picsart.com/templates-cdn/d13518ab-f42e-4305-9ef4-eb483bdd3580.mp4 |  |
| `flavor-drop` | Flavor Drop | Pop & Print | graphic |  |  |  |  | An illustrated citrus can turns among leaves and slices. A passing slice reveals each new label. | https://pcdn.picsart.com/templates-cdn/d9cb1d32-8e4d-479e-8611-133dd16434f9.mp4 |  |
| `soft-clay` | Soft Clay | Paper, Clay & Craft | film | voice-over, captions | shots | shapes | last | A yellow ball squashes into a smiling face. Nine coral pellets hop in and flatten into petals with thumb dents. | https://pcdn.picsart.com/templates-cdn/e9506f23-00c3-4f6d-8cea-1ce32cd895c0.mp4 |  |
| `sleeve-spin` | Sleeve Spin | Pop & Print | graphic |  |  |  |  | An illustrated cat blinks on a printed sleeve as a vinyl record turns and the tonearm travels across it. | https://pcdn.picsart.com/templates-cdn/46753860-9dc1-4455-a3c7-83bc73b3d500.mp4 |  |
| `living-layers` | Living Layers | Explainers & Data | explainer |  |  |  |  | A miniature landscape receives rain. Moving blue paths lead into a cutaway of soil and saturated ground. | https://pcdn.picsart.com/templates-cdn/ad7b4c00-64c6-4868-8e46-c1016a2f0931.mp4 |  |
| `threadwork` | Threadwork | Paper, Clay & Craft | film | voice-over, captions | shots | shapes | last | A satin-stitched moth beats its wings as a needle traces a golden border through a wreath. | https://pcdn.picsart.com/templates-cdn/6d777e05-bdc4-4f1a-b34b-d519c290c85b.mp4 |  |
| `split-flap` | Split-Flap | Screen & Broadcast | graphic |  |  |  |  | Mechanical flaps turn three illustrated postcards into a travel board with matching place names. | https://pcdn.picsart.com/templates-cdn/fe080b6c-eddb-4d5d-b3dc-7883257c07f5.mp4 |  |
| `deep-glow` | Deep Glow | Retro & Neon | film | voice-over, captions | shots | shapes | last | A jellyfish pulses through the dark as ribbons and points of light travel out from its bell. | https://pcdn.picsart.com/templates-cdn/9d8ddfb7-f612-4842-93eb-36fbbcd154f8.mp4 |  |
| `pin-wall` | Pin Wall | Toy, 3D & Technical | explainer |  |  |  |  | A field of 12,638 metal pins lifts a volcanic island out of the sea in four pulses. | https://pcdn.picsart.com/templates-cdn/32adc1f3-9e27-43eb-bb32-6dcda1acd77a.mp4 |  |
| `painted` | Painted | Paper, Clay & Craft | film | voice-over, captions | shots | shapes | last | A warm breeze travels through poppies and wheat to a turning windmill in a painted landscape. | https://pcdn.picsart.com/templates-cdn/da78029e-39c1-4ad9-8c96-561d71e70b4b.mp4 |  |
| `marble-run` | Marble Run | Toy, 3D & Technical | explainer |  |  |  |  | Timed brass gates sort six glass marbles into three cups with live counters. | https://pcdn.picsart.com/templates-cdn/e843f181-af79-4e07-8e2f-7933324edad0.mp4 |  |
| `circuit-city` | Circuit City | Toy, 3D & Technical | explainer |  |  |  |  | A moving pulse lights memory, processor cores and the output on a miniature circuit board. | https://pcdn.picsart.com/templates-cdn/bfb1781a-66a1-4b31-807b-ce705091ab5e.mp4 |  |
| `voxel` | Voxel | Toy, 3D & Technical | film | voice-over, captions | shots | shapes | last | Rain falls on a cutaway garden. Sunflowers bloom and a striped bee arrives. | https://pcdn.picsart.com/templates-cdn/0041ab64-50d1-485f-92fd-0dd3326cd837.mp4 |  |
| `glass-pour` | Glass Pour | Toy, 3D & Technical | explainer |  |  |  |  | A stream fills a graduated glass over berry syrup, with ripples, bubbles and citrus. | https://pcdn.picsart.com/templates-cdn/37fc72e4-f1bf-4d0b-9838-d83bb6bb262b.mp4 |  |
| `faceted-world` | Faceted World | Toy, 3D & Technical | film | voice-over, captions | shots | shapes | last | A faceted landscape with a moving traveler, warm light and small signs of life. | https://pcdn.picsart.com/templates-cdn/d55ded09-ea91-4f01-98aa-294d1e082468.mp4 |  |
| `inflated-pop` | Inflated Pop | Toy, 3D & Technical | film | voice-over, captions | shots | shapes | last | Glossy inflated shapes flex in a wave under soft studio reflections. | https://pcdn.picsart.com/templates-cdn/9ca10e02-59e7-4c88-98b6-2488309b70cd.mp4 |  |
| `kinetic-model` | Kinetic Model | Toy, 3D & Technical | explainer |  |  |  |  | A painted tabletop mechanism with one driver, a moving link and a responsive dial. | https://pcdn.picsart.com/templates-cdn/e4ac13bc-97da-40f0-ae3c-c36b354fe737.mp4 |  |
| `paper-kingdom` | Pop-Up Storybook | Paper, Clay & Craft | film | voice-over, captions | shots | shapes | last | As one printed leaf turns, the castle folds against its front and a ship opens from its back. | https://pcdn.picsart.com/templates-cdn/db33b436-c5d7-47ba-a7f5-1c83274e4722.mp4 |  |
| `blueprint-build` | Blueprint Build | Toy, 3D & Technical | explainer |  |  |  |  | A desk lamp rises off its working drawing, takes on colour and tilts at the hinge. | https://pcdn.picsart.com/templates-cdn/8b06c67d-c1a3-430e-b733-46e83dac7d38.mp4 |  |
| `product-teardown` | Product Teardown | Toy, 3D & Technical | explainer |  |  |  |  | An orange camera opens along its lens axis, labels its parts and reassembles. | https://pcdn.picsart.com/templates-cdn/bb84fcf4-b22f-4916-be25-24ac105ccd4f.mp4 |  |
| `pencil-sketch` | Pencil Sketch | Ink & Sketch | explainer |  |  |  |  | The marks of a working bicycle build from faint guides into graphite shading and a red frame. | https://pcdn.picsart.com/templates-cdn/a8418eb8-fd2e-41bd-b780-55076282472b.mp4 |  |
| `dithered` | Dithered | Retro & Neon | explainer |  |  |  |  | A satellite banks past a ringed planet in a retro window with a changing signal meter. | https://pcdn.picsart.com/templates-cdn/43c5e521-ee5c-4a49-97d3-8aa2e84f9297.mp4 |  |
| `ink-and-toon` | Ink and Toon | Pop & Print | film | voice-over, captions | shots | shapes | last | A turquoise kettle pours into a smiling cup with splashes, ink outlines and halftone shadows. | https://pcdn.picsart.com/templates-cdn/6f2e44d5-7955-4c68-9755-bff203586090.mp4 |  |
| `iris-bloom` | Iris bloom | Pop & Print | graphic |  |  |  |  | teal petals open around a photo or logo above a steady wordmark | https://pcdn.picsart.com/templates-cdn/c43ff466-63a5-4e16-96c8-9a73a516ae51.mp4 |  |
| `bento-slide` | Bento slide | Screen & Broadcast | graphic |  |  |  |  | a wide panel slides over a pair of product photos or clips as the rows trade places | https://pcdn.picsart.com/templates-cdn/3e7bdb42-3571-4a59-881e-efc299097b9c.mp4 |  |
| `station-flip` | Station flip | Retro & Neon | graphic |  |  |  |  | a travel shot pans above a departure board that flips one letter at a time | https://pcdn.picsart.com/templates-cdn/656a4f29-547c-4249-b609-330a381bf9df.mp4 |  |
| `sunlit-still-life` | Sunlit still life | Pop & Print | graphic |  |  |  |  | a product shot pushes closer inside an oval as sunlight crosses the frame | https://pcdn.picsart.com/templates-cdn/25d76c04-bbef-4512-b689-2fdce4f7c307.mp4 |  |
| `race-lanes` | Race lanes | Screen & Broadcast | graphic |  |  |  |  | a lime runner circles a product shot inside a red track | https://pcdn.picsart.com/templates-cdn/9dcff079-8406-4fc9-9116-bd01ab8d521b.mp4 |  |
| `silk-orbit` | Silk orbit | Retro & Neon | graphic |  |  |  |  | lilac rings twist into a ribbon behind a portrait or performance clip | https://pcdn.picsart.com/templates-cdn/e3e0f412-217c-49b7-8f23-604b45b7b547.mp4 |  |
| `gallery-focus` | Gallery focus | Pop & Print | graphic |  |  |  |  | photos or clips lift out of an editorial grid one by one and settle back into place | https://pcdn.picsart.com/templates-cdn/19852bb0-4358-4918-aff5-3453134d3188.mp4 |  |
| `contact-strip` | Contact strip | Retro & Neon | graphic |  |  |  |  | a perforated filmstrip advances one shot at a time under a fixed pointer | https://pcdn.picsart.com/templates-cdn/669484b5-b3d6-42ab-93a6-f1aafc95d59c.mp4 |  |
| `tidal-type` | Tidal type | Pop & Print | graphic |  |  |  |  | moving footage fills a bold word between two outlines, then one letter opens to the full shot | https://pcdn.picsart.com/templates-cdn/82f460f1-8cf5-4322-99f4-6efa45ef52f3.mp4 |  |
| `dance-delay` | Dance delay | Screen & Broadcast | design |  |  |  |  | three crops of one performance play a beat apart, then the centre takes over | https://pcdn.picsart.com/templates-cdn/161d2e7a-afdb-468c-b8ce-c926e389c08b.mp4 |  |
| `freeze-print` | Freeze print | Pop & Print | graphic |  |  |  |  | the action freezes as a tilted monochrome print and a pen circles the key detail | https://pcdn.picsart.com/templates-cdn/a17a82d8-3db1-41e8-8544-4eb36a392354.mp4 |  |
| `postcard-tear` | Postcard tear | Paper, Clay & Craft | graphic |  |  |  |  | a handwritten postcard opens along a torn paper edge to reveal a second place | https://pcdn.picsart.com/templates-cdn/e1538936-4089-48a1-9aab-c773109608b0.mp4 |  |
| `prism-shift` | Prism shift | Retro & Neon | graphic |  |  |  |  | angled strips magnify and tint the incoming clip as they sweep across the cut | https://pcdn.picsart.com/templates-cdn/92b0add4-9458-4c69-8210-07566e8b45f9.mp4 |  |
| `crema-flow` | Crema flow | Pop & Print | graphic |  |  |  |  | a double rim of rounded drops follows a pour into the next shot | https://pcdn.picsart.com/templates-cdn/3a616925-45af-4be1-ac4f-8e037e1251a7.mp4 |  |
| `runway-cut` | Runway cut | Pop & Print | design |  |  |  |  | a colour seam travels over a monochrome portrait before three panels reveal a second look | https://pcdn.picsart.com/templates-cdn/06fa87ac-520d-40ba-babb-b0b65d53251d.mp4 |  |
| `summit-scan` | Summit scan | Toy, 3D & Technical | graphic |  |  |  |  | a rotating compass opens onto a landscape and a scan line brings in the next view | https://pcdn.picsart.com/templates-cdn/61fc42dc-46da-4ab3-b3e4-a18e6b8cd2bf.mp4 |  |
| `summer-splice` | Summer splice | Retro & Neon | design |  |  |  |  | two stacked views open into one shot before a warm film burn reveals the next memory | https://pcdn.picsart.com/templates-cdn/ebcf42af-6219-450b-9f95-95d027c1bcbf.mp4 |  |
| `proof-column` | Proof column | Lookbooks | design |  |  |  |  | a contact sheet moves aside and becomes a scrolling index beside three close-ups | https://pcdn.picsart.com/templates-cdn/f2683b14-abb2-49da-ae9a-9ae2949cdfa2.mp4 |  |
| `tile-editorial` | Tile editorial | Lookbooks | design |  |  |  |  | a type poster breaks into twenty tiles and two looks trade places on the grid | https://pcdn.picsart.com/templates-cdn/c2eaf84e-f50e-4e2a-82d4-5b66913be815.mp4 |  |
| `type-parade` | Type parade | Lookbooks | design |  |  |  |  | vertical type makes room for pairs of clips and one full-height portrait | https://pcdn.picsart.com/templates-cdn/aaa51a37-5f81-4af0-8694-555fca447d6c.mp4 |  |
| `cobalt-scroll` | Cobalt scroll | Lookbooks | design |  |  |  |  | a strip of framed clips accelerates between two lines of counter-scrolling type | https://pcdn.picsart.com/templates-cdn/9b7ef96b-3a52-42c7-b1f4-5063e3c56904.mp4 |  |
| `corner-cast` | Corner cast | Lookbooks | design |  |  |  |  | four portraits take turns opening from the corners around a fixed title | https://pcdn.picsart.com/templates-cdn/e2481c23-b07d-477d-bf54-8eb929def667.mp4 |  |
| `pivot-posters` | Pivot posters | Travel & Albums | design |  |  |  |  | one framed shot tips out as the next catches its place and grows to full bleed | https://pcdn.picsart.com/templates-cdn/cc856e5d-5b13-4bbe-9774-889d7a991ebf.mp4 |  |
| `ink-tide` | Ink tide | Travel & Albums | design |  |  |  |  | two rolling paper edges trade scenery above and below a circular title | https://pcdn.picsart.com/templates-cdn/b8f88237-0acd-4b09-a643-43e6eeb69ca2.mp4 |  |
| `accordion-views` | Accordion views | Travel & Albums | design |  |  |  |  | three live strips hand the wide view from left to right, then return to thirds | https://pcdn.picsart.com/templates-cdn/02d1d52e-1eeb-4c80-b6a2-57233b3d9824.mp4 |  |
| `eightfold-atlas` | Eightfold atlas | Travel & Albums | design |  |  |  |  | eight bordered squares settle into a grid and a single shot opens into a cover | https://pcdn.picsart.com/templates-cdn/c3d554fd-1ed5-4964-9849-769ed8289eae.mp4 |  |
| `apricot-stack` | Apricot stack | Travel & Albums | design |  |  |  |  | four rounded postcards slip past each other and part for a headline | https://pcdn.picsart.com/templates-cdn/d34d1113-5bd9-4f92-82c1-6ed831a2791f.mp4 |  |
| `cross-current` | Cross current | Travel & Albums | design |  |  |  |  | two columns slide in opposite directions to leave a corner for type | https://pcdn.picsart.com/templates-cdn/7a1178ed-4ba0-485a-9e06-27ef8e9cbe18.mp4 |  |
| `night-carousel` | Night carousel | Travel & Albums | design |  |  |  |  | a horizontal strip of moving squares brings one after another into focus | https://pcdn.picsart.com/templates-cdn/4d2e2578-8f4f-43b1-a54f-908c727b8881.mp4 |  |
| `search-window` | Search window | Shop & Promo | design |  |  |  |  | a search bar types the brief and opens a stack of four results above a closing line | https://cdn-template.picsart.com/templates-cdn/aa2daf8b-04af-46b6-bd94-26121ca13d5b.mp4 | https://pcdn.picsart.com/templates-cdn/c7443f40-a358-4bf5-9c48-4d342f304fdb.json |
| `social-frame` | Social frame | Shop & Promo | design |  |  |  |  | a sharp post lifts from a blurred copy of the same photo and settles onto a solid background | https://cdn-template.picsart.com/templates-cdn/a9a67f55-eef7-40eb-a45f-06c31c9720d3.mp4 | https://pcdn.picsart.com/templates-cdn/e8ff219e-de12-49ef-888f-06b80d089439.json |
| `burst-offer` | Burst offer | Shop & Promo | design |  |  |  |  | a soft starburst lifts the photo out of frame and expands behind a two-line offer | https://cdn-template.picsart.com/templates-cdn/36c16661-d340-4e78-8d0b-af7ee80dc60c.mp4 | https://pcdn.picsart.com/templates-cdn/1e29651a-bbf6-4bf2-b199-6481ed40b402.json |
| `headline-pairs` | Headline pairs | Shop & Promo | design |  |  |  |  | top and bottom word slots roll in sync with four framed pictures | https://cdn-template.picsart.com/templates-cdn/8bf27249-2893-499d-8ee7-71e499e73857.mp4 | https://pcdn.picsart.com/templates-cdn/c568bf4d-8baf-4fc0-99e5-58be5a7384b6.json |
| `scalloped-cards` | Scalloped cards | Shop & Promo | design |  |  |  |  | a graph-paper question slides up into a stack of scalloped photo cards and a hand-lettered tab | https://cdn-template.picsart.com/templates-cdn/4dc41db4-beb3-441f-93ca-2e97c65c1586.mp4 | https://pcdn.picsart.com/templates-cdn/1248a4d5-e1f6-413c-a51a-dc954605e079.json |
| `contour-window` | Contour window | Shop & Promo | design |  |  |  |  | concentric wavy borders change colour while three pictures take turns inside one cutout | https://cdn-template.picsart.com/templates-cdn/1d39312c-9c51-44b8-a6db-cf4a1f9353aa.mp4 | https://pcdn.picsart.com/templates-cdn/90493bc9-48e9-4697-9005-d2a911e94477.json |
| `colour-lens` | Colour lens | Photo Effects | design |  |  |  |  | a moving phone frame reveals the original colour inside a soft monochrome photo | https://cdn-template.picsart.com/templates-cdn/97a8c854-24ce-4e54-bee1-fc4f991da59b.mp4 | https://pcdn.picsart.com/templates-cdn/14d08f8d-9a48-49be-97c0-da15de12ca7d.json |
| `mirror-tunnel` | Mirror tunnel | Photo Effects | design |  |  |  |  | one photo recedes through nested copies, snaps close and returns through a scribble | https://cdn-template.picsart.com/templates-cdn/6d269bf2-5ee6-44c5-82c4-61d8fc864ce5.mp4 | https://pcdn.picsart.com/templates-cdn/a9e34fee-e0e5-4af0-b661-387cc7b4c96f.json |
| `zigzag-split` | Zigzag split | Photo Effects | design |  |  |  |  | a white zigzag cuts a photo into two pieces that pull apart to reveal the next shot | https://cdn-template.picsart.com/templates-cdn/0d4e65d6-26be-48fb-bcb5-685b54282b49.mp4 | https://pcdn.picsart.com/templates-cdn/edf266f0-46c4-4bfd-9502-3f8ca2269a40.json |
| `sticker-remix` | Sticker remix | Photo Effects | design |  |  |  |  | tape, stars and cut-paper details swap around a tilted print as the photo switches to monochrome | https://cdn-template.picsart.com/templates-cdn/fe99bd3f-a753-4e47-8ca1-13e5477c1ae8.mp4 | https://pcdn.picsart.com/templates-cdn/e4516bef-f187-4bed-8614-f615a4402153.json |
| `signal-shutters` | Signal shutters | Photo Effects | design |  |  |  |  | short white shutters and coloured scan lines slice across two photos before the image clears | https://cdn-template.picsart.com/templates-cdn/02887fd8-ca7a-4525-93cd-4f5d380ff5f2.mp4 | https://pcdn.picsart.com/templates-cdn/37295549-685a-43d1-a231-a7f8b45bb7c5.json |
| `inset-swap` | Inset swap | Video Collage | design |  |  |  |  | a photo and a clip trade halves while small square windows show the opposite view | https://cdn-template.picsart.com/templates-cdn/fc201c45-8a1e-4f68-844d-c5c5a4e3b1a9.mp4 | https://pcdn.picsart.com/templates-cdn/d195efe4-55b0-4ca5-82f6-939d5802f58c.json |
| `living-centre` | Living centre | Video Collage | design |  |  |  |  | two stills meet on a horizon and a square of live footage bridges the join | https://cdn-template.picsart.com/templates-cdn/b5a44596-8ec3-4d5b-9b0f-7d903f99bfc0.mp4 | https://pcdn.picsart.com/templates-cdn/c93809bf-6d3e-4352-9db1-cbb9f29ad75e.json |
| `grid-takeover` | Grid takeover | Video Collage | design |  |  |  |  | a moving panorama breaks into nine photos one cell at a time, then rejoins as a new clip | https://cdn-template.picsart.com/templates-cdn/d32e69ac-b992-47a0-82b4-45f6242115ea.mp4 | https://pcdn.picsart.com/templates-cdn/4817b9c0-804f-460b-b36d-13689f58a679.json |
| `hidden-doorways` | Hidden doorways | Video Collage | design |  |  |  |  | a clip plays through a small opening in a wall, then fills a doorway and a circular window | https://cdn-template.picsart.com/templates-cdn/27d4f897-17c2-422f-a565-33127af78505.mp4 | https://pcdn.picsart.com/templates-cdn/46dfaeff-1448-4ef1-aaa5-eae9c4464def.json |
| `charge-meter` | Charge meter | Screen & Broadcast | design |  |  |  |  | a battery fills across five clips as the colour shifts from low red to green | https://pcdn.picsart.com/templates-cdn/9eafbac0-5bf9-4c38-bab8-255f39bae2ce.mp4 | https://pcdn.picsart.com/templates-cdn/369cd324-129b-45d5-b2dc-3f671924c717.json |
| `pivot-comparison` | Pivot comparison | Shop & Promo | design |  |  |  |  | a fine vertical seam divides two products, then turns halfway around to exchange sides | https://pcdn.picsart.com/templates-cdn/58752461-98aa-4d80-90ed-aca51bebe834.mp4 | https://pcdn.picsart.com/templates-cdn/1ad321c1-feea-4488-bd61-b44a0505e94f.json |
| `price-quadrants` | Price quadrants | Shop & Promo | design |  |  |  |  | four dark panels clear in order and each product name and price builds letter by letter | https://pcdn.picsart.com/templates-cdn/c4643118-4c72-408e-b6ac-74730089708f.mp4 | https://pcdn.picsart.com/templates-cdn/506d8dfa-a826-4a53-9eb2-cb29c11410b6.json |
| `scribble-burst` | Scribble burst | Photo Effects | design |  |  |  |  | eight coral strokes close around a shrinking photo and spring apart around the next one | https://pcdn.picsart.com/templates-cdn/aae75f81-684c-4160-8429-b8a5cdae40b9.mp4 | https://pcdn.picsart.com/templates-cdn/1f3c6c36-ac18-4d27-890e-196836f84fc0.json |
| `capsule-collage` | Capsule collage | Photo Effects | design |  |  |  |  | offset rounded strips grow from the lower right into a single full-frame picture | https://cdn-template.picsart.com/templates-cdn/f2ec77c3-9537-40ac-8f61-8c780ba20e84.mp4 | https://pcdn.picsart.com/templates-cdn/6a54184f-b7ba-45b1-a671-6364e3dd8625.json |
| `digicam-roll` | Digicam roll | Travel & Albums | design |  |  |  |  | a compact camera fills the frame as its LCD blinks through snapshots and clips | https://cdn-template.picsart.com/templates-cdn/01d38962-b29f-4176-927b-f453e3f534e1.mp4 | https://pcdn.picsart.com/templates-cdn/721c8b88-67ad-41e4-ba30-e03c4071b8fa.json |
| `cross-tear` | Cross tear | Photo Effects | design |  |  |  |  | two ragged paper edges part vertically, then the next split opens across the picture | https://cdn-template.picsart.com/templates-cdn/cb5d2670-ab4d-4361-98b8-0b53089a01df.mp4 |  |
| `keepsake-album` | Keepsake album | Travel & Albums | design |  |  |  |  | a punched notebook, a taped print and a filmstrip move over a softly moving photo | https://pcdn.picsart.com/templates-cdn/0c499b2d-d319-49f0-842d-7996b142981b.mp4 |  |

## Category chips each use case shows

The picker starts on `Recommended` and ends with `Other styles`. Filter by `use` before ranking, grouping,
or offering a text fallback. Use the same filter for all three.

- `animated-story` offers the `film` rows.
- `animate-design` offers `graphic` and `design` rows, plus the shared film style `inflated-pop`. Design rows focus on the user's photos and clips.
- `animated-explainer` offers `graphic` and `explainer` rows, plus the twelve film choices its style step names
  (`stick-explainer`, `line-boil-sketch`, `one-line`, `faceted-world`, `paper-kingdom`, `soft-clay`, `threadwork`,
  `deep-glow`, `painted`, `voxel`, `inflated-pop`, `ink-and-toon`).

A reusable setting, character performance or material transformation can carry an animated story.
A product reveal, labelled study, announcement board or working diagram keeps its graphic treatment.
The visual category describes the look, while `use` controls which picker offers it.

Faceted World, Pop-Up Storybook, Soft Clay, Threadwork, Deep Glow, Painted, Voxel, Inflated Pop and Ink and Toon
support stories and explainers. Their `film` rows make them available to Animated Story, and the explainer's
film selections keep them available there too. Painted belongs with the handmade painting styles. Deep Glow
belongs with luminous illustration under Retro & Neon. Pop & Print shares the Cartoon & Anime chip on the
story board, where Ink and Toon is a comic performance.

Inflated Pop also remains available for Animate Design.

- **The table.** A cell holds the chip NAME a category takes on that use case's board; a blank cell means
  `Other styles`. Categories that share a chip name merge into one chip. This table is the one place the pairs live.
- **Minimum.** A chip needs at least 4 styles on its board. A category that would fall below 4 takes its neighbour's chip name in that use case's column;
  what is left goes under `Other styles`. A board never shows a chip with 1 to 3 cards, and a chip with no cards is
  not shown.
- **Order.** The widget orders chips by first appearance in the cards, so card order is chip order: the cards go in
  the table's chip order for that use case (on a film board with no story yet the classic cartoon is the first card and the first recommended id), every
  `Other styles` card after all the others.
- **Recommended.** Mark 4 to 6 cards `recommended` (a request that names a style puts the named style first, 4 to 6
  in all); the first recommended id is the best match and, once the story is known, the default when the user skips. A picker with no recommended cards opens on its first category.
- `Other styles` and `Recommended` are board labels only, never a category in this index.

| category | animated-story | animated-explainer | animate-design |
|---|---|---|---|
| Cartoon & TV | Cartoon & Anime | Drawn & Handmade |  |
| Anime & Manga | Cartoon & Anime |  |  |
| Paper, Clay & Craft | Paper, Clay & Craft | Drawn & Handmade | Pop & Print |
| Ink & Sketch | Ink & Sketch | Drawn & Handmade |  |
| Pop & Print | Cartoon & Anime | Pop & Print | Pop & Print |
| Retro & Neon |  | Retro & Neon | Retro & Neon |
| Explainers & Data |  | Explainers & Data |  |
| Toy, 3D & Technical | Toy, 3D & Technical | Toy, 3D & Technical | Toy, 3D & Technical |
| Screen & Broadcast |  | Screen & Broadcast | Screen & Broadcast |
| Lookbooks |  |  | Lookbooks |
| Travel & Albums |  |  | Travel & Albums |
| Shop & Promo |  |  | Shop & Promo |
| Photo Effects |  |  | Photo Effects |
| Video Collage |  |  | Video Collage |

Boards today include all choices, including the explainer's twelve shared film styles and the design board's shared Inflated Pop style.

- The story board (61 rows) has Cartoon & Anime 25, Paper, Clay & Craft 19, Ink & Sketch 7, Toy, 3D & Technical 7 and Other styles 3.
- The explainer board (100 rows) has Pop & Print 22, Toy, 3D & Technical 18, Explainers & Data 15, Drawn & Handmade 17, Screen & Broadcast 14, Retro & Neon 14 and no Other styles.
- The design board (83 rows) has Pop & Print 22, Screen & Broadcast 11, Retro & Neon 10, Travel & Albums 9, Shop & Promo 8, Photo Effects 8, Toy, 3D & Technical 6, Lookbooks 5, Video Collage 4 and no Other styles.

Offer a new style only after checking its rendered preview.
