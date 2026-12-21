### Sticker collage

| Field | Value |
|---|---|
| Group | Cut-outs and stickers |
| Looks like | everyone from your photos, cut out with white sticker edges, piles into one collage over a soft copy of the best photo, a script title in the middle |
| Vibe | sticker collage, cut outs, birthday collage, scrapbook, fun |
| Fit | slots 4–9; photos; friends, group, family, couple; birthday, party, any, holiday, Christmas, year-end; fun, playful, warm |
| Music | sparkly upbeat pop, 110–125 BPM |
| Skin | the script title is the skin's ("Happy birthday", "Merry Christmas"), in the skin's text colour with its accent as a soft glow |
| Preview | none yet |
| Proven | yes: agent build 2026-11-08, user-approved |
| Seams | none: one page that builds |
| Motion | the best photo fills the frame behind, held under effect:gaussian_blur (blur 30) and effect:adjust brightness −0.4; every photo's people are cut out (one picsart_image_remove_bg call per photo cut out (a per-image cost the build quotes before it spends)) and land one per beat with `look:stomp` (length 0.3, scale 1.4), overlapping in a loose ring around the centre at 40–60 % scale, tilted −10° to 10°, faces never covered |
| Text | a script title in the centre over the collage, `textAnimation:fade_in_chars` over 0.8 s after the last sticker lands; readable: on a soft cream plate behind the script |
| Look | every cut-out has `effect:stroke` width 16, #FFFFFF and `effect:drop_shadow` offset [0, 10], blur 20, #00000052; the title has `look:glow_pulse` (period 1.6, intensity 0.5); SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says) for picsart_image_remove_bg on each photo cut out, charged per photo, so quote it before building |
| Template | none |
| Ending | the finished collage holds 1.5 s with the title glowing |
| Skills | scene-building-basics, caption-decorations, motion-design-craft, resting-frame-rules |

- ID: sticker-collage
- Format: one cut-out sticker collage that builds
- Length: 7.5 s
- Cut rate: ~50 cuts/min (one sticker lands every ~0.5 s)
- Caption style: a script title in the centre
- Bed: sparkly pop, ~118 BPM
- Layout: single
- Source: our style library

| Time (s) | Beat | What happens (picture) | Voice | On screen | Shot | Move | Caption | Sound |
|---|---|---|---|---|---|---|---|---|
| 0–0.5 | Hook | the best photo, soft and dim; the first cut-out stamps on | — | — | photo + cut-out | stomp in | — | bed |
| 0.5–4.5 | Pile | one cut-out per beat stamps on around the centre until everyone is there | — | — | cut-outs on soft photo | stomp in | — | bed |
| 4.5–6 | Title | the script title writes on in the middle | — | title "<skin title>" | the whole collage | hold | title, centre | bed |
| 6–7.5 | Payoff | the collage holds, the title glowing | — | title | the whole collage | hold | title, centre | bed |
