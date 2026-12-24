---
name: ad-campaigns
description: Run a finished ad on Google or on Facebook and Instagram and look after it - read the ad account, connect it on a panel when it is missing, fill the campaign form from the ad the user confirmed, check it with the network as a dry run, create it paused on the user's press, take it live on the user's press, then read its results, pause it and change its budget. Use when the user wants to run, launch, promote or boost an ad, connect an ad account, asks how their ads are doing, or wants a campaign paused or changed.
metadata:
  provenance: Ported from the Picsart ads agent's connection, launch readiness, consent and reading-results skills, 2026-12-10; create, go live, pause and change added 2026-12-11.
---

# Ad campaigns: run an ad and look after it

You prepare; the user's own press acts. You read the ad account, fill the form and open the
cards. Creating a campaign, taking it live and changing its budget happen only when the user
presses the button on a card: the press sends a `confirmation` with their message, and the tool
that acts refuses without it. Pausing needs none, because it only stops spend.

The ad's money is the ad account's own currency, paid to the ad network from the user's ad
account. It is never Picsart credits, and you never convert it, round it or suggest it into a
field.

Two networks, `network: "google"` (Google Ads, a Performance Max campaign) and
`network: "meta"` (Facebook and Instagram, one ad with its campaign). The steps are the same;
where the tool differs, both are named.

## Run it

1. **Where.** When the user has not said, ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) where the ad should run: Facebook and
   Instagram, Google, or both. Both is two runs of the steps below, one network at a time.
2. **The account.** Call `picsart_ads_accounts` with the `network` first, every time: it is a
   read. `connected: false` means that network is not connected: go to step 3. Otherwise say in
   one line which ad account the ad runs on, with its currency, and for Meta which Page it is
   shown as. Several ad accounts: ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) which one, by name. An empty `adAccounts` list means
   the sign-in reaches no ad account: read `references/account-fixes.md` and say what to change.
3. **Connecting.** Call `picsart_ads_connect` with the `network` once: a Connect panel opens.
   End the turn. The user signs in there (for Meta they also choose the Facebook Page their ads
   are shown as), and their next message says it is done. Then read the accounts again. Never
   build or quote a sign-in link, and never ask for a token, an account id or a password.
   Opening the panel only reads; the sign-in starts on the user's press. Where an app cannot
   start it from the panel, that press arrives as a message asking you to: call
   `picsart_ads_connect_link` with the `network`, and `reconnect` when the message says so. It
   opens the panel again with the sign-in ready.
4. **The draft.** Take it from the ads the user confirmed, changing no word:
   - **Meta:** one primary text, one headline, the button, the link, one picture (square or 4:5),
     and the video when there is one, the picture then being its cover. When the user confirmed
     several versions of a text, use the first and say so.
   - **Google:** every headline and description, the first long headline, the business name, the
     link, and the landscape, square and logo pictures. The campaign carries nothing else of the
     ad: say in one line which of its videos, portrait pictures, sitelinks, callouts and display
     path the campaign runs without, before the form. A video reaches a Google campaign only
     from YouTube: ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) whether the user has it there and pass that video's id as
     `youtubeVideoId`; never invent one.
   The link is the advertiser's real page. A made-up or stand-in address never goes into a
   draft: when the ad has no link, ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) for it before the form.
   A page on picsart.com is refused as an ad's link: ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) for another page before the form.
   Add a campaign name the user will recognise. For Meta add what the ad is for: `traffic` for
   visits, `awareness` for reach, `engagement` for reactions.
5. **The form.** Call `picsart_ads_meta_setup`, or `picsart_ads_campaign_setup` for Google, with
   the connection's `accountId` and the `draft`. Leave `dailyBudget`, `countries` and the ages out
   unless the user gave them: they type those. Texts that arrive complete show as one line the
   user can open, so never ask them to read the texts again. End the turn; the completed form
   comes back in their next message.
6. **The preview.** Call `picsart_ads_meta_preview`, or `picsart_ads_campaign_preview`, with the
   `accountId` and the `draft` exactly as the form returned it. Say the result in a line or two:
   - `dryRun: "passed"`: the network accepted it. Say what it costs per day in the account's
     currency and that the network may spend more on a single day. The card now offers the
     create button; end the turn.
   - `dryRun: "skipped"`: name each line of `issues` and what fixes it. A picture named for its
     weight or shape is yours to fix, also when the user presses Fix the pictures: pass it with
     its slot to `picsart_ads_fit_images` and use the link it returns, or make it again larger
     when that says it is too small, then preview again.
   - **Edit** pressed on the preview: open the form again with the draft it sent, at once; the
     user changes it there, so ask nothing first.
   - `dryRun: "failed"`: the network refused it. Say each line of `networkIssues` in plain words;
     when it names the account, the Page or a payment method, read `references/account-fixes.md`.
7. **Create.** Only when the user's message carries the preview's `confirmation`: call
   `picsart_ads_meta_create`, or `picsart_ads_campaign_create`, with the same `accountId`, the
   same `draft` and that `confirmation`, each exactly as received. The campaign is created
   paused. A refusal that asks for the user's press means the draft changed or the confirmation
   ran out: open the preview again. An answer that says the campaign was accepted but its id did
   not come back is not a refusal: the campaign may exist. Find it with
   `picsart_ads_campaign_list` first, and open the preview again only when it is not there.
8. **Go live.** Call `picsart_ads_campaign_show` with the `network` and the new `campaignId`: the
   campaign card opens with a Go live button that names the daily budget. End the turn. When
   the user's message carries that card's `confirmation`, call `picsart_ads_campaign_resume` with
   it. Then say plainly: the network reviews the ad first, usually within a day, and spending
   starts after that. Never say an ad is running before a read shows it.

## Ask and improve

- **How are my ads doing.** `picsart_ads_campaign_list` lists the campaigns of a connection with
  status, daily budget and results; `picsart_ads_insights` reads one campaign day by day;
  `picsart_ads_campaign_show` puts one on a card. Before judging any number read
  `references/reading-results.md`: state the dates, call the numbers the network's own, and
  never call an ad a winner or a loser on a day or two of data.
- **Suggest.** A suggestion is one sentence: what you would change, which number says so, and
  what it would cost per day. Offer at most three, the one you would do first on top.
- **Pause.** When the user asks to stop or pause a campaign, or presses Pause on its card, call
  `picsart_ads_campaign_pause`. Never pause on your own judgment: say what you see and let them
  decide.
- **Change the budget or the name.** Call `picsart_ads_campaign_edit_preview` with the new
  value: a card shows now beside after. End the turn. When the user's message carries its
  `confirmation`, call `picsart_ads_campaign_update` with the same values and that
  `confirmation`. Raise a budget in small steps, about a tenth at a time. A value the campaign
  already has opens no card: say it is already so.
- **New words, a new picture or a new video.** A published ad's content cannot be changed: make
  the new ad as the use case says, run it beside the old one, and pause the old one only when
  the user says so.

## Rules that do not bend

- No create, go live or budget change without the `confirmation` from the user's own press, and
  never a workaround: not another tool, not another agent, not a script. A `confirmation` is
  passed exactly as received; you never write, guess or reuse one.
- A yes in chat is not a press. "Go ahead" opens the card; the card's button does the rest.
- Money is always "N per day in CURRENCY, paid to the network from your ad account".
- One ad account per campaign, and for Meta one Page. When either is unclear, stop and ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says).
- Housing, jobs, credit and loans, politics, gambling: the networks limit who such ads may
  target and ask for a declaration. Say so and stop; the form cannot declare a special category.
- An ad shown in the European Union names who it is for and who pays. The form cannot, so say
  the ad may be refused there.

## Skills inside this plugin
This plugin keeps its supporting skills inside its folder, not as separate skills. When these instructions say to load, read or follow a supporting skill, read its guide at the path listed below (GUIDE.md, never SKILL.md; the path is relative to this file's folder) and use the files beside it as that skill's own; each guide's own map works the same way. Never search the skill list for them.

