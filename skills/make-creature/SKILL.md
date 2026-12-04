---
name: make-creature
description: Design an original creature or monster, epic or cute, and show it being made - an 8 to 10 second loop from a clay sculpt to the finished creature moving in a real place, with its roar or call. Creature design, or a creature creator for a game, mascot or post. Use when the user wants to make a monster or a creature. Not for a person or a character to save and reuse (make-character), one picture of an animal or a monster (generate-media), or a film with a creature in its cast (movie-producer).
metadata:
  uses: film-shot-generation, quick-merge-and-export, film-cast-design
  optional: film-cast-design
  title: Make a creature
  short-description: Design a creature, from clay sculpt to final scene
  argument-hint: '[the creature, and epic or cute]'
  starter-prompt: Design a creature for me and show it from clay sculpt to final.
argument-hint: '[the creature, and epic or cute]'
---

# Make a creature

When you read `picsart_scene_capabilities` or the recipe index (`picsart_scene_recipe` without `name`), pass `useCase: "make-creature"`: the answer leads with what this job reads and names the rest in one line.

Read picsart-video-rules first. One job: one original creature, designed on pictures and delivered as
one breakdown loop, clay to final. A person or a character to keep is make-character's; one picture
of an animal is generate-media's; a film with a creature in its cast is movie-producer's.

Before acting on a stage, load the skills in its row that apply to this job, also when the work resumes there.

| Stage | Gate | Skills |
|---|---|---|
| 1. The brief | ASK | — |
| 2. Clay concepts | SPEND, ASK | — |
| 3. Part edits | SPEND, ASK | — |
| 4. Materials and wireframe | SPEND, ASK | — |
| 5. The place | SPEND, ASK | — |
| 6. Motion drafts | SPEND, ASK | film-shot-generation |
| 7. The finish | SPEND | film-shot-generation |
| 8. The sound | SPEND, ASK | — |
| 9. The breakdown loop | REVIEW, DELIVER | quick-merge-and-export |
| 10. Keep it (optional) | SPEND, ASK | film-cast-design |

**The layers share one pose.** Every picture after the clay is an edit of the chosen clay picture,
sent as its reference with the words "keep the pose, silhouette, camera angle and framing exactly;
change only the surface". That is what lets stage 9 wipe one layer into the next with nothing
moving. A layer that drifted from the pose is regenerated, never used. The place is the one
exception: it is an edit of the kept materials picture, so it keeps the approved colours, and it
keeps the same pose and framing.

## 1. The brief

Read what the user said: what the creature is, how big, where it lives, and what it is for.
ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it, found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) only for what is open, in one question: the style, **epic** (a large beast; dusk or night,
rain or dust; it charges and roars) or **cute** (a small critter; warm daylight; a playful moment and
a happy call), and the place when they named none. Write a short design brief: body plan with
the number of legs, eyes and other parts counted, head, size against a known thing, surface, and
one signature detail. Invent nothing the user would want to choose; mark what you proposed.

## 2. Clay concepts

Four concepts, as pictures of an unpainted clay maquette. A clay sculpt shows the form with nothing
painted on it, and it is the first layer of the loop.

1. Use picsart-video-rules's image default unless the user chose another; read its ratios with
   `picsart_model_params`. The loop is 16:9 unless the user asked for another frame.
2. Write four prompts, one per concept, each varying the design within the brief: "Studio
   photograph of an unpainted grey sculpting-clay maquette of an original creature, matte grey
   clay with fine sculpted detail, on a glossy black studio floor against a pure black background,
   a single key light from upper left with a soft rim light, crisp contact shadow, three-quarter
   front view", then the camera height, the creature from the brief, its pose (epic: mid-stride
   toward camera; cute: sitting or standing, a curious tilt or a wave), and "tool marks visible,
   no paint, no colour, no text". Name every counted part in words: "six legs, three on each side".
3. `picsart_preflight` the four and quote them, then SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote and the balance give (credits, or US dollars for an API balance) and what is left after ("About 40 credits, 120 left after this. Go ahead?"), or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this task" / "No"; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, with those options, on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says). Generate them in one
   `picsart_generate` call with `items`, at the model's highest resolution.
4. Show the four side by side, and ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it, found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) which concept to take on. The user picks the concept;
   never pick it for them.

## 3. Part edits

Check the picked concept against the brief's counted parts. A part the model left out or got wrong
(a missing pair of legs, one eye too many) is fixed here, on the clay, before anything is painted.

1. Write the edit of the picked clay picture, with it as the only reference in `imageUrls`: name the one part
   to change, where it attaches, and "keep everything else, the pose, the camera, the light and
   the black ground, exactly as it is". One part per edit.
2. Quote each edit, then SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote and the balance give (credits, or US dollars for an API balance) and what is left after ("About 40 credits, 120 left after this. Go ahead?"), or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this task" / "No"; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, with those options, on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says), and generate it. Show the edit beside the clay before it, and
   ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it, found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) whether it replaces it.
3. After two failed edits on the same part, stop: say which part the model will not draw, and
   ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it, found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) whether to go on with the design as it is or with another concept.

Changes the user asks for on the clay ("bigger horns", "shorter tail") are made the same way.

## 4. Materials and wireframe

Edits of the approved clay picture, each with the clay as its one reference.

- **Materials, two options.** "Repaint this exact clay sculpture as a fully textured, photoreal
  living creature. Keep the pose, silhouette, camera angle, framing and every sculpted part
  exactly as they are; change only the surface." Then the surface in concrete words: colour by body
  region, texture, eyes, mouth, wear. Same black ground and light. For cute, say how soft the fur
  is and how the light glows through thin parts (ears, fins, frills).
- **Wireframe, one.** "Show this exact creature sculpture as a 3D modelling wireframe: the same
  pose, silhouette, camera angle and framing, drawn only as a clean quad-mesh topology of thin
  luminous cyan lines that follow every part, denser on the head and joints. Pure black background,
  no floor, no shading, no text, no UI."

Quote the three, then SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote and the balance give (credits, or US dollars for an API balance) and what is left after ("About 40 credits, 120 left after this. Go ahead?"), or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this task" / "No"; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, with those options, on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says); generate them in one call. Show the materials side by side with
the wireframe, and ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it, found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) which materials to keep. Check each against the clay at the same size:
the outline must sit on the clay's outline.

## 5. The place

Two placements of the approved materials picture, each with it as the one reference: "Place this
exact creature, unchanged in design, colours, pose and size in frame, into a real location", then
the place, the time of day and the weather, the creature's size against something in the place,
"the same three-quarter angle", the camera height and lens, "matching light on its surface, real
contact shadows", and one detail the motion will use (pallets it can smash, a butterfly near its
nose). Epic places are wide and hard (a port at blue hour in rain, a canyon road at dusk); cute
places are close and warm (a mossy forest floor at golden hour, a windowsill in the rain).

Quote the two, then SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote and the balance give (credits, or US dollars for an API balance) and what is left after ("About 40 credits, 120 left after this. Go ahead?"), or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this task" / "No"; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, with those options, on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says). Show them, and ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it, found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) which one is the place. The picked
picture is the first frame of the hero motion.

## 6. Motion drafts

Two clips, each tried as drafts, three takes of each, as film-shot-generation's draft rule says:
a draft is the same model at its draft setting (`draft: true` where `picsart_model_params` lists
it) or, on a model with none, at its lowest resolution. Read the model's params before choosing.

- **The clay comes alive**, from the approved clay picture as `startFrame`: "The grey clay
  sculpture comes alive", what it does (epic: lumbers forward in a slow heavy charge, dust puffing
  from each footfall; cute: waves, blinks, tilts its head, a small hop), "it stays unpainted matte
  grey clay the whole time, same light on a black background", one camera move, "no cuts".
- **The hero shot**, from the picked place as `startFrame`: one action in three beats that ends
  on the creature's face close to the lens. Epic: it charges, breaks through the detail you
  planted, lifts its head and roars. Cute: it notices the detail, a small funny moment (a sneeze,
  a pounce), then a happy call to the camera. Name the design again in a line at the end
  ("keeps exactly the same design: …"), and say "photoreal, cinematic, no cuts". Then the sound,
  in the same prompt, beat by beat: "Sound, synced to the picture:", the place's own sound (rain
  hiss, birdsong in a breeze), each action's sound at its moment (a footfall's thud and splash,
  wood splintering, a tiny sneeze), and the voice exactly when the mouth opens (a low growl rising
  into a roar; a small happy yip), then "No music, no speech."

Five seconds each. Each draft, and a finish generated again, sends its opening picture as `startFrame` and nothing
else: no `imageUrls` or other reference media on the same call, which the video model refuses
beside a start frame (film-shot-generation's start-frame role is this same picture). The clay clip has audio off. The hero shot has audio on, on a video model whose
`picsart_model_catalog` entry says it makes synchronized audio, so its sound is made with the
picture and lands on it: a roar laid in afterwards lands where it was guessed. `picsart_preflight` the
six drafts and quote them with the finish beside them as an estimate, then SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote and the balance give (credits, or US dollars for an API balance) and what is left after ("About 40 credits, 120 left after this. Go ahead?"), or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this task" / "No"; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, with those options, on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says). Follow the
jobs, then look at frames from each take (a contact sheet or stills from it), checking the
creature's counted parts and design on every frame. Show the three takes of each clip side by side,
and ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it, found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) which take of each to finish.

## 7. The finish

Finish only the two chosen takes, as film-shot-generation says: from a draft's `finalizeDraft`
handle when it returned one (the same take: its arguments as returned, no `startFrame` again), or the take
generated again at the finish settings with its own prompt. The finish is a second spend: quote it, then SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote and the balance give (credits, or US dollars for an API balance) and what is left after ("About 40 credits, 120 left after this. Go ahead?"), or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this task" / "No"; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, with those options, on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says).
When the drafts already ran at the finish settings (a model with no draft setting and one
resolution), the chosen takes are the finished takes: nothing is generated again or charged.
A finished take that lost the design is shown to the user, never used silently.

## 8. The sound

The finished hero shot carries its own sound. Check it against the picture before the loop: find
the frame where the mouth opens in stills of the clip (`picsart_media_video_stills`), and the
moment the voice begins in its sound's loudness over time, read near that frame (a high, sudden
rise for a yip, a growl swelling for a roar), not the loudest point of the whole mix: a splash or a
sneeze can be louder. When an impact lands within a few frames of the mouth opening, loudness
alone cannot tell it from the voice: play that second to the user before you judge it. The voice begins within a few frames of the mouth opening, and each action you
wrote has its sound. When they are further apart, say so and do not build the loop on it. Play the
clip to the user and ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it, found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) whether the creature sounds right.

When the voice is missing or wrong, offer two or three voice variants on a sound-effects model from
`picsart_model_catalog`, about four seconds each (epic: a roar that rises from a low growl; cute: a
squeak, a trill or a tiny yip). Muting the hero clip for the new voice also takes the place's sound
and the action sounds, so add one sound-effects bed of those (the place's sound and each action at
its second, no voice) to lay under it. Quote the variants and the bed together, then SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote and the balance give (credits, or US dollars for an API balance) and what is left after ("About 40 credits, 120 left after this. Go ahead?"), or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this task" / "No"; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, with those options, on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says), and
ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it, found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) which variant is the creature's. Its start goes on the frame where the mouth opens, found in
the stills, never on a guess.

## 9. The breakdown loop

Build it with the montage template, `picsart_scene_apply_template` with `uri: "scene://montage"`,
`mode: "bootstrap"`, `transition: "crossfade"`, `transitionDuration: 0.25` and these clips in order. Write the clips by
hand in the template's clip shape (quick-merge-and-export shows it), not with its helper script,
which takes videos only: probe the two videos with `picsart_media_probe`, and give each picture
`asset.type: "image"`, its width and height, and its length from the table.

| Clip | Source | Length |
|---|---|---|
| 1 | the finished clay clip, its liveliest 2 seconds | 2 s |
| 2 | the wireframe picture | 0.75 s |
| 3 | the approved clay picture | 0.75 s |
| 4 | the kept materials picture | 0.75 s |
| 5 | the place picture | 0.625 s |
| 6 | the finished hero clip, whole | 5 s |

Pictures 2 to 5 share the pose, so each crossfade reads as one layer turning into the next. Clip 5
is clip 6's first frame, so the cut into motion does not jump. Mute clip 1 and keep clip 6's own
sound, so the roar or the call stays on the frame it was made with. When stage 8 replaced the voice,
mute clip 6 too, so the rejected voice never plays under the new one, and add the chosen voice as an
audio layer (`content.kind: "audio"`) with `picsart_scene_patch`, its start on the frame where the
mouth opens in clip 6, counted from where clip 6 starts in the loop, and the sound-effects bed as a
second audio layer from clip 6's start. Each layer ends with clip 6: trim one that runs past it, with
a short fade out at its end. Run `picsart_scene_validate` with
`fix: "frame_grid"`, look at a `picsart_scene_contact_sheet` of the whole loop, and fix what it
shows. Then REVIEW the loop with the user.

Export with `picsart_scene_export` (`mediaType: "mp4"`, a short `fileName` from the creature's
name), follow its job to the end, and DELIVER the finished export's first `downloadUrls` entry (its first `urls` entry when the job gave
no `downloadUrls`), with the four layer pictures beside it. Offer one next step in
a sentence (the creature in a vertical frame, another place, keeping it), and do it only on a yes.

## 10. Keep it (optional)

On a yes, the creature becomes a reusable asset, as film-cast-design's sheets say: compile a sheet
with `picsart_film_compile_prompt`, `kind: "sheet"`, `reference.subject: "creature"`, the brief's
design as `reference.faceAndOutfit`, `reference.usePhoto: true` and the kept materials picture
attached as the reference, so the sheet keeps the approved look: its https URL in
`verifyWith.request.imageUrls` when you compile and in `imageUrls` at generate, since `usePhoto`
ignores the words. A `creature-sheet-needs-picture` note means it is not attached yet. A creature
needs no outfit. Quote it, then SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote and the balance give (credits, or US dollars for an API balance) and what is left after ("About 40 credits, 120 left after this. Go ahead?"), or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this task" / "No"; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, with those options, on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says), generate it, and ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it, found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) whether to keep it. Save it
with `picsart_asset_save` as film-cast-design's locking says, with `voice: { "nonSpeaking": true }`.
