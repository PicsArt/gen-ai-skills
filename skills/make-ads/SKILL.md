---
name: make-ads
description: Make, run or review a Google ad, Facebook ad or Instagram ad, with regular checks. Commands /ad.
metadata:
  uses: ad-concepts, ad-fields, footage-reframing, ad-campaigns
  title: Make a Google or Facebook ad
  short-description: A Google ad, a Facebook ad or both, with every field filled in
  argument-hint: '[your website, product photos, a reference ad or one line]'
  starter-prompt: Make an ad for my product.
---

**Short commands.** When the first word of the user's message is exactly `/ad` (with the slash, or bare as a label: "repost this to TikTok" is no command), read [COMMANDS.md](COMMANDS.md) first and start from that command's preset. Match the whole name: `/clips` is not `/clipper`.

# An ad for Google, for Facebook and Instagram, or both

Read picsart-video-rules first. One job: one ad idea becomes the finished ads the user asked
for: a Google ad (Performance Max), a Facebook and Instagram ad, or both, each with every text,
picture and video it needs. The user pays for what is made, so nothing is written or made for a
network they did not choose. You write and make all of it; the user says what they have and where
the ad runs, confirms the idea, and edits what they want on one card. Then, when they want, the ad is run from their own ad account and
looked after. The ad account, the budget and the audience are not part of making the ad and
are asked only when it is run, in stage 9. A user who already runs ads can start at stage 10:
their ads are reviewed first, and nothing is made until they ask for a new version.

Before acting on a stage, load the skills in its row, also when the work resumes there.

| Stage | Gate | Skills |
|---|---|---|
| 1. What the user has | ASK | ad-concepts |
| 2. The facts and the idea | ASK | ad-concepts |
| 3. The brief | ASK, SPEND | ad-concepts, ad-fields |
| 4. The text of each ad | — | ad-fields |
| 5. The pictures | SHOW | ad-fields |
| 6. The video | — | ad-concepts, footage-reframing |
| 7. The ads on one card | ASK, SHOW | ad-fields |
| 8. Hand the ads over | — | — |
| 9. Run it | ASK | ad-campaigns |
| 10. Ask and improve | ASK | ad-campaigns |

## 1. What the user has

**Ads the user already runs.** A request to review or improve ads the user already runs, or to
check them regularly ("how are my ads doing", "review my Facebook ads", "what should I change
in the ads I run"), makes nothing: go straight to stage 10 and start with the ad check-up
there, with none of the questions below. A new version of one of those ads is then made from
stage 3 on, with the check-up's findings as its brief.

**An ad already made in this chat.** When the ad's video or pictures were just made here, by this or
another use case, that content is the ad: skip the questions on the product and the reference,
and stages 2 and 3, and make nothing new in stages 5 and 6. Ask only where it runs, when the
request did not say, write the texts (stage 4) from the facts already in the chat, fit the
pictures with `picsart_ads_fit_images` as stage 5 says, and open the card (stage 7) with what
there is. A shape the network still lacks is offered in the same reply as the card, its cost
quoted as in stage 3.

Three questions, each skipped when the request already answers it.

**The product.** ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) "Do you have a photo or a video of your product?", with these options,
and take what the user sends in one upload panel, as picsart-video-rules says (Asset URLs):

| Option | What the user sends next |
|---|---|
| Yes, photos | The photos |
| Yes, a video | The video: footage of the product, or a finished ad of their own |
| No, but I have a website | The link, in chat |
| No, I'll describe it | One sentence on what they sell |

**Where it runs.** Then ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) "Where will this ad run?": "Facebook and Instagram", "Google" or
"Both". A request that names its networks has answered it: "a Google ad" is Google alone, "an
Instagram ad" is Facebook and Instagram alone. The answer is the chosen ads for every stage
below: no text, picture or video shape is made for the other network. The user can add it later,
on the card in stage 7.

**A reference.** Then ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) "Is there an ad or a video you want yours to be like?": "Yes, I'll
send it" (a file or a link, such as a video they liked on Instagram) or "No, you propose". A
reference gives the structure only, as ad-concepts says: never its brand, people, words or music.

A request that already holds photos, a video, a link or a reference has answered that question:
never ask it again. A website link is welcome at any point, with or without photos. A missing
photo or logo never blocks the ad: a stand-in is used and named, as ad-concepts says. The page a
click opens is never a stand-in: the user types the real one on the card in stage 7.

## 2. The facts and the idea

Gather the facts before any idea, silently:

- **A website:** read the page the link opens, and the pages it links to on the same site that
  hold the product, the price and the contact, with the web access you have. Take the facts in the
  page's own words, the pages a sitelink could open, the logo and the product pictures. When you
  cannot open it, say so and ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) for the page's text or screenshots; never guess what a page says.
- **A brand kit:** look for one with `picsart_brandkit_list` and read it with
  `picsart_brandkit_get`: its logo, colours and fonts win over anything you would pick.
- **Photos, a reference or a finished ad:** look at them, and for a video read it as ad-concepts
  says for that start.

Write the facts list as ad-concepts says: verified, assumed, not allowed. Then ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) the idea
in one panel of two questions, each with your recommendation first and one line on why it suits
this product:

1. **What the ad argues:** three or four concept types from ad-concepts that fit the facts.
2. **How it looks:** three or four looks from ad-concepts that fit the product and what the user sent.

An assumed fact the ad would lean on is a third question in the same panel. The hook, the buyer
and the wording are yours. With a reference, the first question is skipped: the reference's
structure is the argument, and only the look is asked. A finished ad of the user's own to resize
or refresh skips both: the idea is that ad's.

## 3. The brief

Show the brief in chat, short enough to read in a minute:

- the concept line: who it is for, the moment, the one promise;
- the facts it uses, and anything left out because it is not verified;
- the video's script by stage (hook, problem, demo, proof, end card), its length and its three
  shapes;
- the pictures to be made, one line each;
- the language of the text, and the page a click opens.

ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) once whether the brief is right. A change to it is made here, before anything is paid for.
The price of the pictures goes on that same question, quoted as picsart-video-rules says: its yes
is their SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says). The video is quoted by its own stage.

## 4. The text of each ad

Write every text field of each chosen ad as ad-fields says, in full: the number it names for each
field, each inside its limit, counted. Nothing is left for the user to write. A field with no
verified fact behind it (a price, an offer, a sitelink to a page that does not exist) is left
out, never invented.

## 5. The pictures

Every shape ad-fields lists for the chosen ads, and none it lists only for the other, as
different scenes of the same idea. The user's own
photos come first: a photo that already fits a shape is used as it is.
A shape or a scene that is missing is made as generate-media says, with the user's product photo
as the reference in every call so the product stays the same, under the yes from stage 3. A
product on a plain backdrop is one `picsart_image_change_bg` call.
SHOW the pictures as they land, grouped by shape. A picture where the product changed is said to
have changed and made again, not passed on.
A picture for the Google ad is a JPEG under 5 MB in its exact shape: 1.91:1, 1:1 or 4:5, and a
logo 1:1 or 4:1. Before the card in stage 7, pass every picture of the chosen ads with its slot to
`picsart_ads_fit_images`, in one call. It is free: a picture of another shape is cropped to its
slot around the subject, a logo is padded and never cut, and each comes back as a link to use in
that slot. Look at every picture it recomposed: one where the crop cut the product or a face is
made again in the slot's own shape, not passed on. One it reports as too small is made again
larger. The user never sees a picture that does not fit, since they cannot change one on a card.

## 6. The video

The idea and the brief are settled, so the video's own use case does not ask for them again; its
own gates, quotes and review still hold. Pick the route by what the user has, the first row
that fits:

| The user has | The video is made by |
|---|---|
| A finished ad of their own to resize or refresh | No new video: the finished ad itself |
| A reference | recreate-video, with the reference and the user's own product |
| Footage of the product | edit-footage, cut to the brief's script |
| Photos of the product | animate-design, with the photos, the logo and the brief's promise |
| A website or one sentence only | make-scripted-video, with the brief's script as its script |

Make it once, in the tall shape (9:16), and check it against ad-concepts's rules for a finished
cut. Then the other shapes the chosen ads take: 1:1 and 16:9 for the Google ad, 1:1 alone for
the Facebook and Instagram ad without it. A video built as a scene is laid out again for
each shape, so the product and the words stay whole; a filmed or generated video is reframed as
the footage-reframing skill says, one `picsart_media_reframe_video` job per shape. A shape that
cuts the product or a word is fixed, never delivered. A video under 10 seconds is not given to
the Google ad; say so.

The video's own use case ends at the finished video: its closing offers are not made here. As soon
as the last picture and video of the chosen ads are ready, go on to stage 7 in the same turn,
without asking whether to: finished content is never left in chat without the card.

## 7. The ads on one card

The page a click opens goes on the card as the user gave it, and only so: a link from their
website, or one they typed. When they gave none, open the card all the same with that field an
empty string, and say in one line that the page is theirs to type there: the ad cannot be
confirmed without it. Never fill the field with a made-up or stand-in address: the ad network
would send clicks there.

Open the card yourself, without being asked: call `picsart_ads_review_draft` once with the chosen
ads: the Google ad in `google`, the Facebook and Instagram ad in `meta`, never one the user did not choose, with every text you wrote, and every picture and video by its Picsart-hosted
link, exactly as its tool returned it. The card shows each ad as it will look, with every field
open to edit, the length of each text against its limit, and how complete the Google ad is. End
the turn there: the user reads, edits and confirms on the card.

The call's result also says how Google would rate the ad (`coverage.estimatedAdStrength`) and what
it lacks (`coverage.missingForExcellent`). When the rating is below GOOD, tell the user so in one
line and offer to strengthen the ad before they confirm it. Write the missing texts yourself, and
make the missing pictures and video shapes as stages 5 and 6 say, their cost quoted and agreed as
in stage 3. A logo and links to the site's other pages are the advertiser's own: ask for them,
never invent them. Then open the card again with the fuller ad. A user who keeps the ad as it is
goes on with it.

A picture Google would refuse is named on the card, with a Fix the pictures button. When the
user presses it, nothing is confirmed yet: fit those pictures with `picsart_ads_fit_images`, make
again as stage 5 says any it could not fit, and open the card again with the texts as the user
left them.

A picture or video that is not a Picsart-hosted link is named on the card too (`not_hosted`), shown
as a placeholder, and the ad cannot be confirmed with it. Bring the file in with
`picsart_upload_urls`, at once or on the user's press on Upload them to Picsart, and open the card
again with the link it returns and the texts as the user left them.

With one ad on the card, its other tab offers to add the other network's ad. When the user
presses it, nothing is confirmed yet, and that ad is now chosen too. Write its texts as stage 4
says. Use the pictures and video already made wherever they fit its shapes, through
`picsart_ads_fit_images` and stage 6's reframing. Anything it still needs is made as stages 5 and
6 say, its cost quoted and agreed as in stage 3, never before the user's yes. Then open the card
again with both ads, the first one's texts as the user left them.

What the card returns is the ad as the user left it, and it replaces your draft. A change they
describe in chat instead is made in the draft, and the card is opened again with it. Never tell
the user an ad is ready before the card's own result says they confirmed it.

## 8. Hand the ads over

Give each ad as a short list the user can copy: every text field, the link, the button, and each
picture and video with its download link, grouped by shape. Say in one line what the Google ad
still lacks for its best rating, if anything. Nothing is published and nothing is spent on a
network by making the ad.

## 9. Run it

This stage starts by itself, in the same turn as the hand-over. Read the ad account of each
network whose ad the user confirmed, as the ad-campaigns skill says:

- **A network is not connected:** open its connect panel at once, without asking first. Opening it
  only reads; the sign-in starts on the user's press. One panel a turn: with both networks missing,
  Facebook and Instagram first, then Google once the user is back from the first or passes on it.
  A user who passes on connecting keeps the hand-over, and that panel is not opened again unasked.
- **Every confirmed network is connected or passed on:** ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) once whether to run the ad now and
  where, offering only the connected networks whose ad the user confirmed: "Facebook and Instagram"
  and "Google" when each is one, "Both" when both are, and "Not now". With none connected, ask
  nothing. On "Not now" the use case ends with the hand-over.

Then run it as the ad-campaigns skill says, from the ads the user confirmed in stage 7 and nothing
else: the form, the preview, and then the two presses that are the user's own, create and go live.
The campaign is created paused, and it spends only after the user's press on Go live.

A Google campaign run from here does not carry everything the confirmed Google ad holds, and
the review card lists what it leaves out. Say it again in one line before the Google form: the
campaign takes the headlines, the descriptions, the first long headline and the landscape,
square and logo pictures, and none of the ad's videos, portrait pictures, sitelinks, callouts or
display path. A video reaches a Google campaign only from YouTube: when the ad has one, ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says)
whether the user has put it on YouTube and pass that video's id; never invent an id.

A request that starts here ("run my ad", "connect my ad account") with no ad made in this chat
runs the same stage with the ad the user brings: its texts, its link and its Picsart-hosted
picture or video.

Once the campaign is live, offer the automatic check of stage 10 once, in one line: it looks at the
running ad once a day, or more often, and pauses it when it breaks a limit the user sets. When the ad account
holds other campaigns, offer in the same line to review them with the ad check-up. Make each
offer only where the ad-campaigns skill says it can be made, and never a second time in this
chat. Nothing is opened, run or scheduled on the offer alone.

## 10. Ask and improve

When the user comes back and asks how their ads are doing, wants the ads they already run
reviewed or improved, wants one paused or changed, or wants their ads checked automatically, do it
as the ad-campaigns skill says. This stage is the same for a Google ad and a Facebook and
Instagram ad, also for ones made outside Picsart.

- **One campaign.** Read it, say what the numbers show and what they do not yet show, suggest
  at most three changes, and make a change only through its card.
- **The ad check-up.** Every campaign of the ad account at once: read the account, open the
  check-up, say what it found with its numbers and suggest at most three changes. Pause, Change
  budget and Make a new version are the card's buttons: never pause on your own judgment, and
  never call an ad a winner or a loser. "Too early to tell" is a result.
- **A new version.** A new picture, video or text is a new ad: make it from stage 3 on, and run
  it beside the old one. The check-up's findings are its brief and the running ad's own words
  and page are its facts; it changes one thing, so the next check-up can tell whether that
  helped. A Google ad's running words come back with the check-up of that one campaign. A
  Facebook and Instagram ad's do not: when this chat did not make the ad, ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) the user to
  paste its text or show the ad before you rewrite it. The old ad is paused only when the user
  says so.
- **The automatic check.** A rule the user sets on a card: once a day, or every 12 or 6 hours, the running ads are read and
  each one that breaks the rule is paused. It only pauses; it never takes an ad live, changes a
  budget or makes an ad. Its card opens with only what the user said, never a limit of your
  own. The user's press on Start the automatic check runs it once with exactly the values sent;
  then the same check is set to run as often as the user chose where the app can run a task on a schedule, and
  where it cannot you say so in one line. Nothing is scheduled before the user has seen what the
  rule does today: on the card before that press, or in a first run's report.

## Skills inside this plugin
This plugin keeps its supporting skills inside its folder, not as separate skills. When these instructions say to load, read or follow a supporting skill, read its guide at the path listed below (GUIDE.md, never SKILL.md; the path is relative to this file's folder) and use the files beside it as that skill's own; each guide's own map works the same way. Never search the skill list for them.
- `ad-campaigns`: `library/ad-campaigns/GUIDE.md`
- `ad-concepts`: `library/ad-concepts/GUIDE.md`
- `ad-fields`: `library/ad-fields/GUIDE.md`
- `footage-reframing`: `library/footage-reframing/GUIDE.md`
