# The credit offer: once, at the first paid video step

The user sees the chat working to cut their cost: the default stays the recommendation, and beside
it the chat shows where this video can save, by how much, and why. Never a bare price list. Read
this when the host says to make the offer.

## When

- **Once per project** for a use case, kept in the project record as
  `modelChoice: { "offered": true, "picked": "<model id>" }`; **once per chat** outside a use case.
  Every later step reads `picked` and never offers again, an episode, a re-plan and a resume included.
- **At the first paid video step**: the step whose model is being chosen. Never for an image (its
  model is fixed) and never for a step that buys no video (an edit of the user's own footage).
- **Skip it** when the user named a model or stated a spend limit; keep their choice.

## The options, from the catalog

Never name a model from memory: the lineup changes.

1. **The default** is the model the flow picks today (the plan's default, the use case's first
   candidate, a series' model).
2. **Only models that can make this video.** Candidates are `picsart_model_catalog` rows
   (`concise: false`), or the host's own model list, with the same `mode` and `inputType`, that
   hold the frame, the length, the references and the sound this video needs
   (`picsart_model_params`): a video with speech never gets a model with no audio, where the model
   itself must make the speech (the movie board keeps them, ranked after speech models, with
   the limit said). Only models on
   the user's plan where the host marks them. **Older models are out:** of two rows from one
   provider family, drop the lower version (`2.0` loses to `2.5`, `V3` to `4.0`), even when the
   newer one cannot make this video, unless the user named it.
3. **Price each one for the whole project** with `picsart_preflight`: the draft and the finish
   together, or one run at its finish settings for a model with no draft and no lower resolution.
   Read no balance for the offer: each `picsart_balance` call shows the user a card.
4. **Quality follows price and speed.** A cheaper price for the same work means a likely lower
   quality; a `fast` badge, or Fast, Flash, Lite, Turbo or Mini in the name, means lower than its
   full sibling. Say only that, in plain words ("a little less sharp"); never invent a judgement
   the catalog does not support.
5. **The choices, in this order:**
   1. **Recommended:** the default, with its price. Always first, in every kind of video, unless
      the balance is short (below), where the choice that fits goes first and is the
      recommendation, the default named with its price.
   2. **Cheaper:** the default's own fast sibling (Seedance 2.5 Flash for Seedance 2.5), with what
      it saves, "a little less sharp". When it tops out below the resolution asked, its line says
      so ("720p, a little less sharp").
   3. **Cheapest:** the lowest-priced model left after step 2, with what it saves and the note
      "much cheaper, but the quality is less certain". On a tie in price, the first of these
      decides: a `popular` badge; a different provider from the default; it takes reference
      pictures (it keeps a character or a channel's look the same from video to video).
   4. **More ways to save:** a button, never a list on the first card (below).

   **Worth a try:** a new model that can make this video (step 2's checks) and
   costs less than the recommended one is always a choice of its own on the card, whatever
   Cheaper costs: it takes the Cheapest place, and Cheapest moves into More ways to save. The
   30% rule below does not apply to it. A new model is offered only here, never as
   Cheaper or Cheapest. Say what it is, with its price and what it saves, as a cheaper alternative
   with good quality: "HappyWAN Prime is a cheaper alternative with good quality: about 180,
   save 480". Never call it untested, unproven or a gamble. Its card label is the name, price and
   saving ("HappyWAN Prime · 180 · save 480"; a card label is 40 characters at most). Never the recommendation, and never on a video with the user's own face.
   A model is new when its `picsart_model_catalog` item has the `new-release` badge (released at
   Picsart in the last 30 days). While no catalog item carries that badge yet (an older server),
   `happywan-prime` counts as new until 2027-01-07. Of the HappyWAN models, the one offered is
   `happywan-prime`. Never pick by the catalog's `new` badge: it stays on
   older models (Seedance 2.0 still carries it). A new model is never dropped as an older
   version of its provider's family. When no new model fits, there is no Worth a try slot.

   Apart from Worth a try, a choice that is not at least about 30% cheaper than the one above it is
   left out, and so is a model already named. A host that allows fewer choices keeps the first ones (a drama series
   offers one cheaper model at most).
6. **The default is already the cheap choice** (nothing that fits costs about 30% less, as a series
   on MiniMax H3 Max): never stay silent. Say it was picked to keep the cost down, and what it
   saves against the best model that fits, quoted for the same work (draft and finish against
   draft and finish: "Our top model would cost about 660 for this episode, so this saves you
   around 540"). With no higher quote to compare, say only that it is the cheapest that fits (with a Worth a try model shown, the cheapest of the others). No
   other choices then, apart from Worth a try; "More ways to save" stays when it has something to show.

## How it sounds

1. **Open plainly**: "I checked the prices for you." Say "good news" only for a real surprise, such
   as the default already being cheap.
2. **The recommendation**, one line: the default and its price; on a short balance, the choice
   that fits, with the default and its price named beside it.
3. **The other choices**, one line each, with the saving as a number ("save 195").
4. **Whether saving is wise here**, from what the user asked for, in one line:
   - **It holds up**: a cartoon, anime, 2D or claymation look (flat colours and clean outlines do
     not need the top model's fine detail); a faceless or narrated video; one subject with slow
     motion; no spoken lines; a quick test or idea. Say it warmly: "Happy to save you the 195."
   - **I'd spend here**: real faces close up, the user's own face, fast action, lip sync, several
     people touching or talking. Say that this is where the cheaper choices' lower detail shows
     first ("a face is where a less sharp model shows first"); they stay on the card, unpushed.
   - **Neither is clear**: the prices alone, no push either way.

One warm line per offer at most, never a paragraph about caring, and every kind word backed by a
number from the quote.

## More ways to save

The fourth choice. On it, price what this video allows and answer in one short message, each line
a way, its price and its trade:

- **A shorter length**, only when the user did not ask for one ("10 s instead of 15: about 180,
  save 90");
- **Sharpen the draft at the end** instead of making it again (below): before a draft exists, say
  only that it is usually much cheaper; its price comes with the draft;
- **Other models that can make it**, up to 2 beyond the card, with their prices;
- **A lower resolution** where the model has one ("720p instead of 1080p: on a phone it looks
  almost the same").

End with "Tell me which one, or mix them." Only ways the flow really does, every price quoted.
On the model board (`picsart_model_choose`), whose cards are models only, More ways to save is one
line under the board, never a card.

## The finish: sharpen the draft or make it again

When the draft is shown with its finish question (in the app, the finish card that opens with the
draft review), the finish is a second place to save, whether or not the first offer was made.
Quote both with `picsart_preflight` on the real draft while building that question.
The upscale route needs an upscaler whose params hold the finish resolution and a preflight that
accepts the draft; it takes the draft in the field its params name (`videoUrl` for ByteDance
Video Enhance), so the identity-reference check for `imageUrls` does not apply to it. Without that, offer full quality alone.

- **Sharpen the draft**: an upscaler from `picsart_model_catalog` (`purpose: "utility"`, a video
  upscale such as ByteDance Video Enhance) to the finish resolution. It keeps the approved draft's
  moves and faces; it may clean noise, touch up colour and change the frame rate (say which the
  chosen settings do), and it gives up some fine detail up close against a full-quality run.
- **Full quality**: the finish film-finishing names (a `finalizeDraft` handle, or the run again at
  the finish settings, which can come out a little different from the draft).

Recommend the upscale where detail matters little (a cartoon, a faceless video, a quick post);
recommend full quality for real faces up close. Say the trade and the number in one line: "I can
help you save here too: instead of re-making it at full quality for about 90, I can sharpen the
draft you liked for about 30. Same moves and faces, a little smoother and a little less crisp up
close."
The finish card carries the recommended one; the other is named with its price. When the user
takes it, `cancel_plan` the pending card and make a new one for it.
When the upscale is not at least about 30% cheaper, offer full quality alone.

## When the balance is short

Only when the balance is known: the user said it or asked for it, or a call was refused for credits. Two cases, two different lines. In both, the choice that fits and still leaves room for one redo
goes first; the default is still named with its price.

- **Under 150 credits** (whether or not the project fits): open with "I see you're running low, so
  let me stretch what you have".
- **150 or more, but short of the project** with the default (draft plus finish): never say
  "running low". Say what the project needs against what they have, and how to make it fit:
  "This takes about 660 with Seedance 2.5 and you have 400. Seedance 2.5 Flash makes it for about
  240 and leaves you 160 for fixes." Add the host's top-up offer as a choice.

When nothing fits, say so in one line and open the host's subscription offer.

A wallet in money, not credits (the balance and the quotes come back in USD, `credits` empty):
compare the prices in USD and skip the 150-credit line. A model the quote cannot price is offered
saying it charges and the amount is unknown until it runs, never ranked by a guess.

## How it is asked

It rides on the question the step already asks, as the host says: the model board, the script, or
in chat one choice question before the first plan, each option carrying its price and saving
("Seedance 2.5 Flash · 75 · save 195"), four choices at most counting a "No" the host adds; when
the host adds one, the cheapest moves into "More ways to save". One question, never a second one
beside a plan card. Keep the answer in `modelChoice.picked` and build the plan with it.

## Examples

The names and prices show the shape only: every real offer prices the current catalog for this
video, so the cheapest choice changes from video to video.

**An ad, 15 s, real faces:**
> I checked the prices for you. I'd make this ad with Seedance 2.5, our best, for about 270.
> Seedance 2.5 Flash makes it for 75, a little less sharp. PixVerse C1 is just 30: much cheaper,
> but the quality is less certain. For an ad with real faces I'd go with the best, since that's
> what people judge your brand on.

Choices: "Seedance 2.5 · 270 (recommended)", "Seedance 2.5 Flash · 75 · save 195",
"PixVerse C1 · 30 · save 240", "More ways to save".

**A cartoon, 15 s:**
> I checked the prices for you. I'd make this with Seedance 2.5, our best, for about 270. But since
> it's a cartoon, the cheaper ones hold up well: flat colours don't need the top model's fine
> detail. Seedance 2.5 Flash makes it for 75, or PixVerse C1 for just 30, though its quality is
> less certain. Happy to save you the 195.

**A faceless channel, 15 s narrated** (H3 Max and PixVerse C1 tie at 30; H3 Max takes reference
pictures):
> I checked the prices for you. I'd make this with Seedance 2.5, our best, for about 270. A
> faceless, narrated video holds up well on a cheaper model: Seedance 2.5 Flash makes it for 75,
> or MiniMax H3 Max for just 30, though its quality is less certain. H3 Max also keeps your
> channel's look the same from video to video.

**A story with a narrator, 30 s** (only some models make 30 s):
> I checked the prices for you. I'd make this with Seedance 2.5, our best, for about 540. Seedance
> 2.5 Flash makes it for 150, a little less sharp. Wan 3.0 is 90: much cheaper, but the quality is
> less certain. A story told by a narrator holds up well on a cheaper model, so Flash is a good way
> to save 390.

**The user's own face, 8 s:**
> I checked the prices for you. I'd make this with Seedance 2.5, our best, for about 144. Seedance
> 2.5 Flash makes it for 40, a little less sharp. PixVerse C1 is just 16: much cheaper, but the
> quality is less certain. It's your face, so I'd spend here: a face is where a less sharp model
> shows first.

**A drama episode on MiniMax H3 Max, already the cheap choice:**
> Good news: I'm making this with MiniMax H3 Max to keep it cheap, 30 credits for the draft and
> about 90 to finish. Our top model would cost about 660 for the same draft and finish, so this
> saves you around 540.

**More ways to save, tapped on the ad:**
> Here's where else you could save on this one:
> - 10 s instead of 15: Seedance 2.5 for about 180, save 90
> - Sharpen the draft at the end instead of re-making it: usually much cheaper, priced once the
>   draft is made
> - Other models that can make it: Wan 3.0 · 45, Kling 4.0 Omni · 45
> - 720p instead of 1080p: on a phone it looks almost the same, about a third less
>
> Tell me which one, or mix them.
