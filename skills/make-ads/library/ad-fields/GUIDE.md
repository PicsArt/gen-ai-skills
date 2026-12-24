---
name: ad-fields
description: Fill every field a Google ad and a Facebook or Instagram ad needs from one ad idea - headlines, long headlines, descriptions, primary text, the button, the link, sitelinks, and the pictures and video cuts in the shape and size each placement shows whole - with how many of each to write, their length limits, the rules for writing them and where text may sit on a picture. Use when an ad's text is written or checked, or its pictures and video are sized for Google Performance Max, Facebook or Instagram.
metadata:
  ported-from: google-ads-manager and campaign-management-loop at 8b2b759
---

# Ad fields

One ad idea fills two ads: a Google ad (Performance Max, which Google assembles itself from the
parts you give it) and a Facebook and Instagram ad. Write the full set for the user; they edit
what they want and type as little as possible. Read the ad-concepts skill first: the fields carry
its promise, facts and hook, and nothing it did not verify.

## The Google ad

Google mixes the parts, so every part must make sense on its own and beside any other.

| Field | Write | Limit |
|---|---|---|
| Headlines | 11 (at least 3, at most 15), one of them 15 characters or shorter | 30 characters |
| Long headlines | 2 (at least 1, at most 5) | 90 characters |
| Descriptions | 4 (at least 2, at most 5), one of them 60 characters or shorter | 90 characters |
| Business name | 1, the real name, no slogan | 25 characters |
| Final link | The page a click opens, starting with https | |
| Display path | Up to two words shown after the site's address | 15 characters each |
| Sitelinks | 6 when the site has that many real pages; never invent a page | Text 25; two description lines of 35, both or neither |
| Landscape pictures (1.91:1) | 4 (at least 1) | 1200x628 or larger |
| Square pictures (1:1) | 4 (at least 1) | 1200x1200 or larger |
| Portrait pictures (4:5) | 2 | 960x1200 or larger |
| Logo, square (1:1) | 1, the brand's own | 1200x1200 preferred |
| Logo, wide (4:1) | 1 when the brand has one | 1200x300 preferred |
| Videos | One cut each in 16:9, 1:1 and 9:16 | 10 to 60 seconds |

The first number in each row is what Google rates best; the minimum is enough for the ad to run.
Google chooses the button itself, so none is written. A Chinese, Japanese or Korean character
counts as two.

## The Facebook and Instagram ad

| Field | Write | Keep to |
|---|---|---|
| Primary text, above the picture | 3 versions (1 to 5) | The point within the first 125 characters; feeds cut the rest |
| Headline, the bold line under it | 3 versions (1 to 5) | 40 characters |
| Description, the small line | 1 or 2 (optional; feeds often hide it) | 30 characters |
| Button | One: Shop now, Learn more, Sign up, Download, Order now, Buy now, Get offer, Subscribe or Contact us | The action the product needs |
| Link | The page a click opens, starting with https | |
| Feed picture or video | 1:1 or 4:5 | 1080x1080, 1440x1800 |
| Stories and Reels picture or video | 9:16 | 1440x2560 |

A video needs a cover picture. Published text cannot be edited on the network afterwards: a
change is a new ad, so get the text right before it is created.

## Writing the text

- From the facts list: four to six angles (the outcome, the problem and its fix, the product
  itself, a detail, the product in use, the offer, proof, an occasion), two or three headlines per
  angle, each a different idea. Mix benefit, proof, use and the brand name.
- Every text stands alone: no headline that needs another to make sense, no two that say the same.
- No capitals for emphasis, no exclamation mark in a headline, no emoji, no phone number.
- A superlative, price, discount or guarantee only when it is a verified fact, in the source's
  words.
- All text in the language the ad runs in. A country does not name a language; when it is not
  clear, ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) which language.
- Count the characters. A text one character over is refused by the network, not shortened.

## Pictures and video

- Clean pictures: no text, logo, price or button drawn on a Google picture, and the subject inside
  the middle 80 percent, because Google crops and overlays. A Facebook feed picture may carry a
  few words.
- Different scenes, not the same picture resized ten times: the product alone, in use, a detail,
  the result, the person it is for.
- Recompose for each shape so the subject stays whole; never stretch.
- Text and logos on a tall picture or video stay clear of the app's own buttons.
  `references/placements.md` has the area for each placement.
- Every picture and video is a Picsart-hosted link before it goes into an ad.

## What waits for the ad account

The ad account, the Facebook Page and Instagram account, the budget and its currency, the
countries and audience, and the dates are chosen when the campaign is created. None of them is
needed to make the ad, and none is guessed.

## Skills inside this plugin
This plugin keeps its supporting skills inside its folder, not as separate skills. When these instructions say to load, read or follow a supporting skill, read its guide at the path listed below (GUIDE.md, never SKILL.md; the path is relative to this file's folder) and use the files beside it as that skill's own; each guide's own map works the same way. Never search the skill list for them.
- `ad-concepts`: `../ad-concepts/GUIDE.md`
