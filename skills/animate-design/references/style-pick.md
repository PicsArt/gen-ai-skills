# The style pick (stage 0b)

Read at stage 0b, before any concept or compose. Without visual-styles among your skills, skip it and build in the
brief's look.

## When it runs

Only when the user brings no look of their own. Skip it and keep their look for:
- a **Figma design**, slides or frames;
- a **brand kit** (`picsart_brandkit_get`) or brand guidelines (colours, fonts);
- a **style the request names**, taken as asked;
- a **scene to resume**, or **motion inside another video**.

A logo, photos, source clips or screenshots alone leave the look open. Run the picker and preserve the media.
Keep the style of an existing edit when adding motion inside it.

## The board

Open `picsart_scene_picker` with `source: { catalog: "motion-design-styles", order, recommended }` and
`selection: "one"`. Use the `graphic` and `design` rows from the style index, including 3D styles, plus the shared film style `inflated-pop`. Rank 4 to 6 fits for the brief and give them in `recommended` and `order`. Your top-ranked one is
the default on a skip. Use these examples to start ranking.

- an ad or promo — `kinetic-type`, `studio-reel`, `memphis-pop`, `device-mockup`, `sunlit-still-life`, `race-lanes`
- an offer on one photo — `burst-offer`, `social-frame`, `contour-window`, `sunlit-still-life`
- a product range — `price-quadrants`, `capsule-collage`, `search-window`, `headline-pairs`, `scalloped-cards`
- two products to compare — `pivot-comparison`, `zigzag-split`, `inset-swap`, `colour-lens`
- a portrait remix — `mirror-tunnel`, `sticker-remix`, `signal-shutters`, `zigzag-split`
- photos with moving details — `inset-swap`, `living-centre`, `grid-takeover`, `bento-slide`
- a sequence of clips — `hidden-doorways`, `charge-meter`, `night-carousel`, `accordion-views`
- a logo reveal — `keynote-reveal`, `neon-tubes`, `deco-title`, `soft-toy-3d`, `iris-bloom`
- a SaaS or app promo — `device-mockup`, `chat-thread`, `bento-slide`, `keynote-reveal`
- a presentation with no look of its own — `swiss-grid`, `keynote-reveal`, `bento-slide`, `silk-orbit`
- an event title — `station-flip`, `split-flap`, `night-carousel`, `kinetic-type`, `race-lanes`
- a photo or video collection — `digicam-roll`, `keepsake-album`, `gallery-focus`, `contact-strip`, `eightfold-atlas`
- a handmade photo sequence — `cross-tear`, `scribble-burst`, `sticker-remix`, `apricot-stack`
- a performance or sports highlight — `dance-delay`, `freeze-print`, `tidal-type`, `prism-shift`, `sleeve-spin`
- an outdoor reel — `ink-tide`, `postcard-tear`, `summer-splice`, `summit-scan`, `tidal-type`
- a city break — `cross-current`, `pivot-posters`, `accordion-views`, `night-carousel`
- a lookbook — `proof-column`, `tile-editorial`, `type-parade`, `cobalt-scroll`, `corner-cast`
- a food spot — `crema-flow`, `flavor-drop`, `sunlit-still-life`, `gallery-focus`, `bento-slide`
- a product in 3D — `tilt-shift-town`, `soft-toy-3d`, `exploded-view`, `silk-orbit`, `inflated-pop`

Count distinct photos and clips separately. Check their framing, usable action and duration. Rank styles
that show the supplied media clearly, including a style that fits with fewer panels. A single continuous take
can supply the delayed panels. A freeze needs a distinct action peak. For a pour, let the wipe follow
the liquid. Give live action room on both sides of a transition. For a text-only brief, favour a type or shape treatment.

Then end the turn. If the host cannot draw the picker, ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) in text with the recommended labels and previews.

## The answer

Read `scene_picker_feedback` on the next turn.
- A pick: that style.
- A note left in the picker is an answer: use it and never ask it again.
- An explicit skip, or unattended pace: your top-ranked style, recorded as assumed.

## After the pick

Before planning concepts, match the selected label to a `graphic` or `design` row, or the shared film row `inflated-pop`, in visual-styles'
`references/style-index.md`. On a skip use the assumed row. Read only its `references/<id>.md` recipe.
Check the references for that row only, including when the user picked from a text list.

1. Inspect `previewUrl` with `picsart_media_video_stills`. Use it as `videoUrl` and look at labelled
   frames across the opening, a transition and the final hold. Sample a short window around fast effects.
   Identify what stays fixed, what moves first and how the next image takes over.
2. When `sceneUrl` is present, use it as `scene` to `picsart_scene_inspect`. Start with `mode: "outline"`
   and `limit: 20`. Use `nextOffset` as `offset` to reach later transitions, even beyond a short preview.
   Use `mode: "read"` on the relevant layers for masks, crop, stacking order, repeated inputs, key times
   and easing. If a read is too large, request just the `mask` or `animations` field with `path`.
   If either link is missing or fails, use the remaining evidence and the recipe. Never guess a URL.
3. Follow one complete change of shot. Preserve the direction, easing, stagger and holds, including
   secondary details such as a delayed label or a flash behind a mask. Separate the shape of an edge
   from the direction it travels. Adapt the number of beats to the supplied media. Compare the result
   just before, during and after the change. For a 3D style use `scene-3d-authoring`.
4. If the selected recipe names a preset, check it with `picsart_scene_capabilities`. Request only
   `template:scene://<id>`, `look:<id>` or `transition:<id>` as appropriate. Check the target player too.
   Bind the user's media. For editable layouts use `picsart_scene_apply_template` in `bootstrap` (new)
   or `inline` (existing). If unavailable, follow the recipe's layers or inline cut.

## Fit the selected style to the inputs

Plan which source appears on each beat and what changes from the example. Build editable layers from
the brief. A style pick alone gives a visual reference. Reuse the supplied project itself only for an
explicit template edit. Keep sample footage, artwork, music and copy out of the design.

- **One source** — make one reveal and a clean hold. A wide view and a detail can share a source.
  A mask, tint or reflection of the same file still counts as one input.
- **Fewer sources** — remove spare beats, resize the grid or let one continuous shot show through
  unused cells. Avoid filler, invented assets and repetitions that only meet the example count.
- **More sources** — add beats or another page. Preserve requested order, required inputs and readable
  holds. For a fixed duration, group related views before shortening the action.
- **Mixed media** — time changes to the action. Keep a clip playing under its mask, synchronise linked
  views at the same in-point and speed, and keep audio on one copy. If a clip runs short, shorten the
  beat or cut to a still. With photos alone, move the frame or crop.

For continuous action, overlap playing media layers and animate their masks. Track transitions hold boundary frames.
Each clip needs at least `(incoming duration + outgoing duration) / 2` seconds. Count a missing transition as zero.

Before delivery compare the input list with the visible result. Check a hold and each changed transition
for legible type, a clear subject, continuous playback, empty cells and leftover example content.
