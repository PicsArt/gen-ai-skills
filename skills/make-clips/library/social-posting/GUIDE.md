---
name: social-posting
description: Offer once to post a final video or image the user approved to their own TikTok, Instagram, YouTube or other connected accounts, and on a yes post it through the app's post preview - the connected accounts read first, a connect panel only for an account that is missing, then one preview per post whose own buttons post or schedule it. Use after any use case delivered a final video or image the user approved, when the app you are in draws the post preview, and whenever the user says to post, publish or schedule a delivered video or image; never before delivery.
---

# Posting to social accounts

The app posts, not you. You read which accounts are connected, open the connect panel when one
the user wants is missing, and open a post preview with the video or images and a caption; the user presses
Post now or Schedule on the preview, and the result comes back to you. Nothing here spends
credits.

## When it runs

After any use case delivered a final video or image made to be seen, never a part of the work (a
character sheet, a voice, a sound), and the user approved it, posting is the first next step you
offer, in one line: where it could go and that nothing goes out until they press the preview's
button. It comes back with every new final version (a sharper one, one with
sound) until the user posts it or says they do not want to post it; choosing another next step is
not a no. When the user
asks to post, publish or schedule a delivered video or image on their own, run the steps without the offer.
A use case that sets its own posting keeps it, as its own skill says: make-clips offers posting in
its `channel-clips` job
, and recast posts from its board's Post button
.

Offer or post only a final on a Picsart-hosted HTTPS URL, and only where the app draws the post
preview and the connect panel: both `picsart_social_post_preview` and `picsart_social_connect` are
among your tools and nothing in the app's own notes says otherwise. Anything else, a master kept on
the user's computer too, gets no offer and no preview: the user posts the file by hand, and one line
says so when they ask to post.

A post is outward-facing: never open a preview the user did not say yes to, and never press its
buttons for them. Never before delivery: a draft or a preview export is not a final.

## The run

1. **The accounts.** Call `picsart_social_accounts` first, every time: it is read-only and lists
   the connected accounts per platform. Say in one line where the post can go.
2. **A missing account.** When the user names a platform with no connected account, or one that
   cannot post, call `picsart_social_connect` with those `platforms` once: the app draws a
   Connect panel. End the turn; the user connects there, and their next message says so. Then
   read the accounts again before anything else. Never ask them to describe or paste what the
   panel showed. The panel signs in to an account that exists; it does not create one. Someone
   with no account on that platform creates it first on the platform's website, in their usual
   browser, or in its app, then presses Connect. When the host opens sign-in in its own side
   browser and the platform refuses to sign up there (TikTok asks for its app), say they can open
   the link the panel shows under its rows in their usual browser; the panel still sees them finish.
3. **The preview, one per post.** Call `picsart_social_post_preview` with the video's or images'
   URLs in `media`, exactly as the export or generation returned them, the `platforms`, and a `caption`: the post copy
   the use case wrote, with a campaign's mandatory lines and handles character for character.
   Several videos are several previews, in the order the user chose them. A date or time the user
   named goes in `scheduledFor` with their `timezone`; otherwise leave both out, and the preview
   offers Post now. YouTube takes one video and a `youtubeTitle`: the clip's title. A photo never goes to YouTube:
   leave it out of `platforms` and say so in one line. The preview posts nothing by
   itself: it shows the post, and the user presses Post now or Schedule on it.
4. **The result.** The preview's own result says what the user did and what each platform
   answered. Say it back in one line per post: live with its link, scheduled for when, or what
   failed and on which platform. Never claim a post went live until that result says so; a
   preview that was opened and never pressed posted nothing.

Each platform's own rules (a TikTok privacy level, a YouTube title, a length cap) are read from
the preview or the tools' own replies, never assumed. A platform the tools do not list: the file is
in Drive, ready to post by hand; say so in one line.

Run it yourself. Never hand posting to another agent: the handoff loses the video URLs and what
the user said. One preview at a time, the user's pick first.

## Skills inside this plugin
This plugin keeps its supporting skills inside its folder, not as separate skills. When these instructions say to load, read or follow a supporting skill, read its guide at the path listed below (GUIDE.md, never SKILL.md; the path is relative to this file's folder) and use the files beside it as that skill's own; each guide's own map works the same way. Never search the skill list for them.

