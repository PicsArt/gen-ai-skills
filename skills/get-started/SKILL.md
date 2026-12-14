---
name: get-started
description: Get started with Picsart Video - check the Picsart account and its credits, open Picsart beside the conversation where the host can, and see what it can make. Use when the user has just installed Picsart or Picsart Video, asks to set it up, or asks what it can do.
metadata:
  uses: open-picsart-app
  optional: open-picsart-app
  title: Get started
  short-description: Connect your account and see what Picsart can do
  argument-hint: '[what you want to make]'
  starter-prompt: Show me what Picsart can do.
---

# Getting started with Picsart Video

When you read `picsart_scene_capabilities` or the recipe index (`picsart_scene_recipe` without `name`), give `useCase: "get-started"`: the answer leads with what this job reads and names the rest in one line.

Read picsart-video-rules first. One job: in a turn or two, the user knows their account works, has their
Picsart open with its use case cards where the host can, and knows what to ask for next. Nothing here charges credits.

If the user installed Picsart Video in the middle of a task, do stage 1, then go back to that task
in the same conversation. Offer the rest in one line at the end instead.

Before acting on a stage, load the skills in its row that apply to this job, also when the work resumes there.

| Stage | Gate | Skills |
|---|---|---|
| 1. The account and the credits | — | — |
| 2. Open Picsart, when the host has it | — | open-picsart-app |
| 3. What Picsart Video does | — | — |
| 4. Where to start | ASK | — |

## 1. The account and the credits

Call `picsart_balance` with `{}`.

- **It answers:** say in one line that the account is connected and give the balance as the tool
  returns it. Never round it, add it up or guess it.
- **It says the user is not signed in:** say that making and editing need a signed-in Picsart
  account, and that the host will ask them to sign in the first time a step needs it. Go on with
  stage 3, and skip stage 2 until they are signed in.
- **It fails otherwise:** say that the balance could not be read right now, and go on.

## 2. Open Picsart, when the host has it

Only when the open-picsart-app skill is among your skills: open Picsart as that skill says, straight
away and without its question. Opening it shows the use case cards, the one place the user sees
everything they can start, and it charges nothing. Without the skill, skip this stage and say nothing
about it: not every host can open Picsart beside the conversation.

## 3. What Picsart Video does

Say it in
three
short parts, in the user's words. The tools in brackets are for you, never for the
user (picsart-video-rules's Tools).

- **Drive.** Their files, stored with their Picsart account: browse them, search them in
  Picsart, make folders, move and delete (a deleted file goes to the trash first).
  The `picsart_drive_*` tools do this (`picsart_drive_list`, `picsart_drive_create_folder`,
  `picsart_drive_move`, `picsart_drive_delete`). When they bring a file of their own, it comes in with
  `picsart_drive_upload_ask`. Their saved cartoon characters and places show in their Assets.
- **Create.** Images, videos and audio from a prompt, with a choice of models. They can pick a
  model themselves (`picsart_model_show`), and every creation is quoted before anything is
  charged (`picsart_preflight`, then picsart-video-rules's SPEND).
- **Edit.**
  For an image: remove the background (`picsart_image_remove_bg`), replace it
  (`picsart_image_change_bg`), enhance it (`picsart_image_enhance`) or turn it into a vector
  (`picsart_image_vectorize`).
  For a video: a scene editor where they watch it, trim, split and comment,
  and approve it before it is exported (`picsart_scene_editor`, picsart-video-rules's REVIEW).

Edits charge credits too; each is quoted first. Say that once, not per item.

## 4. Where to start

**Picsart opened in stage 2:** the cards beside the conversation are where they choose. Say that in one
line, in their words, add that they can also just say what they want to make, and end the turn: no
question here, so the cards are the only choice on screen. If the user then says they cannot see the
cards, offer the use cases as below: not every host draws them.

**Picsart did not open** (no skill, not signed in, or the call failed): offer the use cases in this
package that fit the user, in their words. Name only use cases that
are here: look at the skills you have, not at this list. Today they can include:

- `generate-media`: one image, video, voice line, sound or song from a prompt, or one edit of a
  picture;
- `make-screen-videos` (when it is among your skills): a screen recording of an app or website becomes how-to shorts, a promo or a
  tutorial;
- `animate-design`: a design or the user's own images and clips become an animated ad or reel;
- `movie-producer`: a story becomes a short film with recurring characters, one look and several
  scenes, or a video ad, promo or commercial from generated footage on a lighter path;
- `edit-footage` (when it is among your skills): the user's own footage becomes a tight vertical short or a finished
  edit, the best moments in order, with captions and music if they want them;
- `make-clips` (when it is among your skills): one long video (a podcast, an interview, a stream) becomes several standalone
  clips, each one moment, with captions;
- `make-comics`: a photo of a person becomes a ComicMe comic, tale, video comic, video tale, reel or anime series.

ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) with 2–4 of them, plus "Just explore". On a use case, start it by its name, from its first
stage. On "Just explore", invite them to ask for anything from stage 3, and end the turn.

## Skills inside this plugin
This plugin keeps its supporting skills inside its folder, not as separate skills. When these instructions say to load, read or follow a supporting skill, read its guide at the path listed below (GUIDE.md, never SKILL.md; the path is relative to this file's folder) and use the files beside it as that skill's own; each guide's own map works the same way. Never search the skill list for them.
- `open-picsart-app`: `library/open-picsart-app/GUIDE.md`
