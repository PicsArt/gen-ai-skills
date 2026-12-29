---
name: ad-campaigns
description: Run a finished ad on Google or on Facebook and Instagram and look after it - read the ad account, connect it on a panel when it is missing, fill the campaign form from the ad the user confirmed, check it with the network as a dry run, create it paused on the user's press, take it live on the user's press, then read its results, review the ads the account already runs and propose what to improve, pause an ad, change its budget, and set up an automatic check that pauses a running ad once it breaks a limit the user set. Use when the user wants to run, launch, promote or boost an ad, connect an ad account, asks how their ads are doing, wants the ads they already run reviewed or improved, wants their ads checked automatically, or wants a campaign paused or changed.
metadata:
  provenance: Ported from the Picsart ads agent's connection, launch readiness, consent and reading-results skills, 2026-12-10; create, go live, pause and change added 2026-12-11; the ad check-up and the automatic check added 2026-12-25.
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
3. **Connecting.** Call `picsart_ads_connect` with the `network` once, in the same turn as the
   read and without asking first: a Connect panel opens. End the turn. The user signs in there
   (for Meta they also choose the Facebook Page their ads are shown as), and their next message says it is done. Then read the accounts again. Never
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
   starts after that. Never say an ad is running before a read shows it. In that same reply,
   make the one offer "The automatic check" allows.

## Ask and improve

- **How is this campaign doing.** `picsart_ads_campaign_list` lists the campaigns of a connection
  with status, daily budget and results; `picsart_ads_insights` reads one campaign day by day;
  `picsart_ads_campaign_show` puts one on a card. Before judging any number read
  `references/reading-results.md`: state the dates, call the numbers the network's own, and
  never call an ad a winner or a loser on a day or two of data.
- **How are all my ads doing.** The ad check-up below reads every campaign of the ad account
  at once, also the ones made outside Picsart.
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

## Disconnect an ad account

`picsart_ads_disconnect` removes one sign-in to a network from the user's Picsart account. It
pauses, changes and deletes no campaign: one that is running is not paused by it. After it you
can no longer read the ad accounts that sign-in reached, or pause or change their campaigns,
until the user connects them again. Other sign-ins to the same network stay connected.

- **Only when asked.** Call it when the user asks to disconnect an ad account, or when a press
  on the Connect panel's Disconnect button arrives as a message asking you to. Never on your
  own: not to fix a refused sign-in (that is Sign in again, step 3), not to change ad accounts,
  not after an error.
- **Asked in chat.** Read `picsart_ads_accounts` for the connection's `accountId`; an
  `adAccountId` is refused. Say in one line that running campaigns are not paused by a
  disconnect and that Picsart can no longer pause or change them after it, then ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) whether
  to disconnect now or to pause campaigns first. Pause only the ones the user names, and
  disconnect only once each of those pauses has answered that the campaign is paused. When a
  pause fails, do not disconnect: say which campaign is still running, then ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) whether to
  try the pause again or to disconnect with it running. Then call `picsart_ads_disconnect` with
  the `network` and that `accountId`.
- **Pressed on the panel.** The user confirmed it there, with the same sentence: call
  `picsart_ads_disconnect` with the `network` and the `accountId` the message carries, without
  asking again. When it disconnected, open `picsart_ads_connect` so they see what is still
  connected.
- **Done on the panel.** A message that says a sign-in is disconnected, and carries
  `disconnected: true` with the `network` and the `accountId`, means the panel made the call
  itself. Do not call the tool for it and do not open the panel again: go on as "After it" says.
- **After it, only when it disconnected.** The call's answer carries `disconnected: true`, or
  the panel's message does. Say in one line that the sign-in is disconnected, and that
  connecting the same ad account to another Picsart account may not work right away. The
  answer's `connections` are the sign-ins the network still has: when any is left, say the
  network is still connected through them. An automatic check scheduled through the sign-in
  that went (its task's instructions hold the same `network` and `accountId`) has nothing left
  to read: remove its task as `references/automatic-check.md` says, and say so.
- **When the call fails.** Nothing is known to be disconnected. Say so with the reason, announce
  no disconnect and remove no task: the sign-in may still be connected and its campaigns still
  running, and the automatic check is what pauses them.
- **Held by another Picsart account.** A sign-in page that says the ad account is already
  connected to another Picsart account is not fixed from this chat:
  `references/account-fixes.md` says what the user does.

## The ad check-up

One read of an ad account's campaigns over the last 7, 14 or 30 days, beside the same number of
days before. For every campaign it gives a verdict, the findings behind it with their numbers,
and the actions that fit. It only reads: no campaign is changed and nothing is spent.

Run it when the user asks how their ads are doing across the account, wants the ads they
already run reviewed or improved, presses Review my ads on a campaign card, or starts by saying
they already run ads. It is offered or run only where `picsart_ads_checkup` is among your tools.

1. **The account first.** Read `picsart_ads_accounts` as step 2 says, and connect as step 3 says
   when the network is missing. When the user named no network, read both: review the one that
   is connected, and with both connected ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) which to review first.
2. **One call opens the card.** `picsart_ads_checkup` with the `network`, the connection's
   `accountId`, and the `adAccountId` when the connection reaches several ad accounts and the
   user named one. Pass `days` only when the user named a length it takes (7, 14 or 30). A press
   on Review my ads carries the `network`, a `campaignId` and, when the campaign has one, its
   `adAccountId`: review that ad account, every campaign on it, not that one alone. Only when
   the message carries no `adAccountId`, take it from the accounts you read: the one ad
   account, or with several leave it out, and every ad account of the connection is read. The
   connection's `accountId` is not in that message: take it from earlier in the chat, or from
   that same read.
3. **Say the result.** Read `references/reading-results.md` first: it says what each finding
   means and which of its numbers is which. Then, short and in this order:
   - the dates read and the dates they are compared with, and that the numbers are the
     network's own;
   - how many campaigns need attention, do well, are too early to tell and are not running
     (`counts`), and how many the card leaves out when `moreCampaigns` is above zero;
   - for each campaign that needs attention, its name and each finding in plain words with its
     numbers: "it was shown 1,840 times and nobody clicked", "a click cost 1.42, up from 0.96 the
     week before";
   - at most three suggestions in all, the one to do first on top, each one sentence: what to
     change, which number says so, and what it would cost per day.
   The card holds every row, so never read the table out, and say nothing a finding does not
   carry. "Too early to tell" is a result: say what it is waiting for and suggest nothing for
   that ad. Never call an ad a winner or a loser.
4. **Which action goes where.** Each campaign's `suggestions` name what fits it:
   - `pause`: the card's Pause button on that row. Its press arrives as a message naming the
     campaign: call `picsart_ads_campaign_pause` then. Never before the press or the user's own
     words, however bad the numbers.
   - `change_budget`: the card's Change budget button. Its press arrives as a message: ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says)
     what daily budget they want, never pick the amount, then open the change card as "Change
     the budget or the name" says.
   - `new_version`: the card's Make a new version button, as step 6 says.
   - `fix`: no button. The ad is not shown, or the network refused it: read
     `references/account-fixes.md` and say what is wrong and who fixes it.
   - `wait`: said, not done.
5. **One campaign closely.** `campaignId` narrows the check-up to one campaign. For Google the
   result then also carries the ad's own words and pictures (`ad`), its strength rating, and
   whether it is under review or disapproved, so new words are proposed against the ones
   running. For Facebook and Instagram the running ad's words are not read back: when a rewrite
   needs them and this chat did not make the ad, ask the user to paste them or to show the ad.
6. **A new version.** When the user presses Make a new version (the message names the
   campaign) or asks for one: say in a line or two what the new ad changes and which numbers say
   so. Change one thing (the opening, the picture or the first line), so the next check-up can
   tell whether it helped. Then make it as the use case says, with the findings as its brief,
   run it beside the old one as "Run it" says, and pause the old one only when the user says so.

The card's Check these automatically button arrives as a message with the `network`, the `accountId`
and, when the check-up had one, the `adAccountId`: open the automatic check's card with them, as
below. A check-up of one campaign says Check it automatically instead, and its message also carries that
campaign in `campaignIds`: pass it on, so the check covers that ad alone.

## The automatic check

A rule the user agrees on a card. Once a day, or every 12 or 6 hours when the user picks that,
it reads the running ads of one ad account and pauses each one that breaks the rule. It only pauses: it never takes an ad live, raises a
budget or changes an ad. An ad it paused stays paused until the user takes it live again from
its card. Before you open its card, run it or schedule it, read `references/automatic-check.md`:
the limits in plain words, what each press sends, the report and the scheduled task's
instructions are there.

- **When to offer it.** Once, in one line: right after a campaign went live (step 8), and when
  a check-up shows running campaigns. With it, after a go-live, offer the ad check-up when the
  ad account holds other campaigns. Offer the automatic check only where `picsart_ads_watch_setup`
  and `picsart_ads_watch_run` are among your tools. Never a second time in a chat: a user who
  did not take it up has answered. A user who asks for it gets the card, not the offer.
- **The rule.** Up to three limits: the most a click may cost, the lowest click rate, and the
  most a result may cost. Two guards are fixed: an ad first shown under three days ago, or
  shown under 1,000 times in the days read, is too early and is never paused. With no click, or
  no result, a cost limit counts the money spent. The result limit is only applied to ads that
  count results. An ad made for visits, reach or reactions usually counts none, and is not judged
  by it in any days it has none: say so, and that a cost-per-click or a click-rate limit is the
  one that fits it. When the card's result shows `countsResults: false` for an ad and the rule
  has only a result limit, say plainly that the rule cannot pause that ad while it counts no
  results, that it can from the day it counts one, and ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) whether to add one of the other
  two limits.
- **The card.** Call `picsart_ads_watch_setup` with the `network`, the connection's `accountId`
  and the `adAccountId`, always all three: a rule's money limits are in one ad account's
  currency. Add `campaignIds` only when the check is for some campaigns (Check it automatically on a
  campaign card means that campaign, on the `adAccountId` its message carries). Put in `rule`
  only what the user said. A money limit is the user's own number in the ad account's currency:
  never write, round, convert or suggest one into the card. You may say what their own
  campaigns' cost per click or per result has been, from a check-up, so they can choose. A
  click-rate limit is theirs too. With no limit said yet, open the card without one: the user
  types it there. End the turn.
- **The presses.** Each arrives as the user's message with its values. Check this rule: call
  `picsart_ads_watch_setup` again with exactly the values sent. Start the automatic check: call
  `picsart_ads_watch_run` now with exactly the values sent, then say what it paused and why,
  with the numbers, what it kept, what was too early, and anything in `failed`; then schedule
  the same call as often as `everyHours` says (24 is once a day). Not now: set nothing up and say so in one line.
- **The schedule is the app's.** Picsart keeps no schedule and stores no rule. Where the app can
  run a task on a schedule, set up one task that runs as often as the user chose on the card
  (`everyHours`: once a day, or every 12 or 6 hours), with the instructions in
  `references/automatic-check.md`, filled with the values that just ran. picsart-video-rules's
  `references/HOST.md` says how this app does it and what it needs from the user: tell them that
  once, before scheduling. One task per ad account: a changed rule replaces it, never adds a
  second. An ad the task already covered is never dropped in silence: `references/automatic-check.md`
  says how to keep both. Where the app cannot run it that often, say so and ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) whether once
  a day will do. Where the app cannot run a task on a schedule, say so plainly in one line, run
  the check once, and say the user can ask "check my ads" at any time.
- **A yes in chat.** With a rule the user stated in their own words, a yes is enough to run the
  check once: it only pauses. The schedule is set up only after the user has seen what the rule
  does today: on the card, or in the first run's report.
- **Stopping it** is removing that task, as `references/automatic-check.md` says. Say so when the
  user asks.

## Rules that do not bend

- No create, go live or budget change without the `confirmation` from the user's own press, and
  never a workaround: not another tool, not another agent, not a script. A `confirmation` is
  passed exactly as received; you never write, guess or reuse one.
- A yes in chat is not a press. "Go ahead" opens the card; the card's button does the rest.
- No disconnect without the user's own words or their press on the Connect panel, and never as
  a fix for something else.
- The automatic check only pauses. No go-live, no budget change and no create is ever part of a
  scheduled task, and a scheduled task calls nothing but the automatic check.
- The rule that runs is the one the user started, value for value: never a rounded number, a
  limit of your own or one left from an earlier card.
- Money is always "N per day in CURRENCY, paid to the network from your ad account".
- One ad account per campaign, and for Meta one Page. When either is unclear, stop and ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says).
- Housing, jobs, credit and loans, politics, gambling: the networks limit who such ads may
  target and ask for a declaration. Say so and stop; the form cannot declare a special category.
- An ad shown in the European Union names who it is for and who pays. The form cannot, so say
  the ad may be refused there.

## Skills inside this plugin
This plugin keeps its supporting skills inside its folder, not as separate skills. When these instructions say to load, read or follow a supporting skill, read its guide at the path listed below (GUIDE.md, never SKILL.md; the path is relative to this file's folder) and use the files beside it as that skill's own; each guide's own map works the same way. Never search the skill list for them.

