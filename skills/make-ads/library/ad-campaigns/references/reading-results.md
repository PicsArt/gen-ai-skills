# Reading ad results without fooling anyone

Read before saying how a campaign is doing on Google or on Facebook and Instagram, and before
saying what an ad check-up found.

## Say what the numbers are

- Give the dates and say the numbers are the ad network's own count, in the ad account's
  currency. The network updates them with a delay of a few hours; today is never complete.
- An empty answer means the network has no rows for those dates. It does not mean nothing was
  spent.
- A status says what the user set. `active` does not prove the ad is being shown: an ad with no
  impressions after a day is waiting on review, its budget or its audience.
- Clicks and views are not sales. Orders, sign-ups and installs are counted where they happen
  (the store, the sign-up list). Never add the network's count to another system's count.
- A result (`conversions`) is one the network itself counted, and it counts only what the ad
  account is set up to count. Zero can mean none happened or none is counted: say which you do
  not know.

## What each number is for

| Number | Reads | Rough guide |
|---|---|---|
| Spend against the daily budget | Is the ad being shown | Under half the budget after a full day: it is under-delivering, so judge nothing yet |
| Impressions, reach | How many people saw it | |
| Click-through rate | Does the ad make people act | On Meta, 1 to 3 percent is ordinary and over 4 percent is strong. A Google Performance Max campaign gets no such range: it is shown in search, video and display at once, so judge it against the same campaign's earlier period |
| Cost per click | The price of a visit | Compare only with the same campaign's earlier days |
| Frequency (Meta's own; read in Meta's Ads Manager, the results here do not carry it) | How often one person saw it | Over 3 with click-through falling by a quarter: people are tired of this ad |

## When a verdict is allowed

- Not on a day or two. A network spends the first days learning who responds. On Meta that
  phase ends near fifty results in a week, and every edit or budget jump starts it again.
- Not on old data: numbers more than a day and a half behind get "too early to say".
- "Inconclusive" is a result. Never call an ad a loser because it has not proven itself yet.
- Compare two ads only over the same dates and the same audience.
- Show the arithmetic: the numbers that went in and what came out.

## What an ad check-up found

The check-up applies the rules above to every campaign and answers with a verdict and its
findings. Say the verdict in these words, never as a winner or a loser:

| `verdict` | Say | It means |
|---|---|---|
| `needs_attention` | needs attention | A finding below asks for a change or a fix |
| `doing_well` | doing well | Running, enough data, and no such finding |
| `too_early` | too early to tell | In review, not shown in all the days read, first shown under three days ago, or shown under 1,000 times in these dates: not judged, by "Not on a day or two" |
| `not_running` | not running | Paused, ended or cancelled: nothing to judge |

Each finding is a fact with its numbers. `value` and `compared` hold different things for each:

| `code` | In plain words | `value` | `compared` |
|---|---|---|---|
| `rejected` | The network refused the ad in review | | |
| `has_problem` | The network reports an error on the campaign | | |
| `in_review` | The network is still reviewing it | | |
| `not_shown` | Shown before, switched on now, and not shown once in these dates. One taken live again in the last day may only need time | | |
| `not_shown_yet` | Switched on, and not shown in all the days read. Whether it was shown before them is not known: never say it never was. Normal in the first day after going live, or live again; after that something holds it back, and only the user knows when they switched it on: ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says), then read `account-fixes.md` | How many days back were read | |
| `under_delivering` | Already shown before these dates, and it spent under half its daily budget per day in them. Paused for part of them, that is the reason | What it spent per day | Its daily budget |
| `too_early` | First shown under three days ago, or shown under 1,000 times in these dates, whatever its age | Times it was shown in these dates | 1,000 |
| `no_clicks` | Shown 1,000 times or more, and nobody clicked | Times it was shown | |
| `low_click_rate` | Meta only: under 1 percent of the times it was shown brought a click | Its click rate, in percent | 1 |
| `strong_click_rate` | Meta only: over 4 percent of the times it was shown brought a click | Its click rate, in percent | 4 |
| `click_rate_falling` | The click rate fell by a quarter or more against the period before | Click rate now | Click rate before |
| `click_rate_rising` | The click rate rose by a quarter or more | Click rate now | Click rate before |
| `cost_per_click_rising` | A click costs a quarter or more above the period before | Cost per click now | Cost per click before |
| `cost_per_click_falling` | A click costs a quarter or more below the period before | Cost per click now | Cost per click before |
| `results_stopped` | The period before counted results; this one counted none while spending at least half as much | What it spent in these dates | Results counted the period before |

- Two periods are compared only when both hold enough: 1,000 impressions each for a click rate,
  20 clicks each for a cost per click. A campaign that is too early carries no click-rate or
  cost finding.
- Amounts are in the result's `currency`. A result without one holds campaigns in several
  currencies: give each amount with its own campaign's currency, and never add them up.
- `low_click_rate` and `strong_click_rate` are Meta's 1 and 4 percent from the table above. A
  Google campaign never carries them: it is read through the falling and rising findings only.
- `under_delivering` is "under half the budget": judge nothing else about that ad until it
  spends. It comes alone, and only a fix goes with it.
- `click_rate_falling` says the click rate fell by a quarter or more, not why. People may be tired
  of the ad, or the network may be showing it in other places: on Google that alone moves the rate.
  Say they are tired of it only with the frequency from the table above, which the user reads in
  Meta's Ads Manager.
- `results_stopped` first asks whether results are still counted and the page a click opens
  still works. Say so before calling the ad the cause.

## What to suggest, and how

A suggestion is a sentence, never an action: what you would change, what number says so, and what
it would cost per day. Raising a budget goes in small steps, about a tenth at a time and once a
day, because a jump over a fifth restarts Meta's learning. A change of image or words is a new ad
beside the old one, never an edit of the running one: Meta does not let a published ad's content
change, and a Google ad's is not changed from here either. A budget change and a pause go through
their cards, as the skill says; anything else the user changes in their own ad account.
