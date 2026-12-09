# Anything behind the person

Text, a shape, a picture, a video or a nested scene that stands behind the person in the footage: whole
over the background, hidden where the person is. Behind the person is a placement, not a graphic of
its own: the footage at the bottom, then the layers that go behind, then a cut-out of the person on top.
Each layer keeps its own effects (a shadow or outline stays); nothing is added to it.

The cut-out is `picsart_generate` on `sam-3-video`, prompt "person", `extra`
`{applyMask: true, outputFormat: "webm"}`, laid over the footage muted, with the footage's trim, speed,
start and duration, or it shows other frames, misses the person or outlasts the shot. Never the
`remove_segment` person mask: it renders differently on each platform. The cut-out is a paid
generation, about a credit a second: quote it, then SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote and the balance give (credits, or US dollars for an API balance) and what is left after ("About 40 credits, 120 left after this. Go ahead?"), or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this task" / "No"; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, with those options, on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". A yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this task", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says), and warn that a small handheld or
clip-on mic can drop out of it and leave a hole. One cut-out serves every layer behind the person.

**Placement.** The layer crosses behind the head or shoulders, most of it on the background. Over the
body it is hidden: the cut-out covers it.

**Check.** Look at contact-sheet frames where the person moves most: the cut-out's edge sits on the
person's edge, the trim matches, and the words still read.
