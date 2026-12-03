<div align="center">

<img src="https://pcdn.picsart.com/cms-uploads/7391b2b3-8376-49f0-9374-73ce49941e03.gif" width="100%" alt="Picsart Video for AI agents: films, dramas, cartoons, motion design, reels and tutorials">

# Picsart Video for AI agents

**Tell your agent what to make. It plans it with you, shows a preview, and makes it with Picsart.**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](./LICENSE)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-D97757)](#1-install-the-plugin-recommended)
[![MCP server](https://img.shields.io/badge/MCP-api.picsart.com-8A2BE2)](#2-or-connect-the-picsart-mcp-directly)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-555555)](https://agentskills.io/specification)

[**Install**](#install) · [What you can make](#what-you-can-make) · [Commands](#commands) · [Coming soon](#coming-soon) · [FAQ](#faq) · [Links](#links)

</div>

---

## Install

### 1. Install the plugin (recommended)

One install brings every use case, command and skill below, and connects the Picsart MCP server for you.

**Claude Code** (terminal, desktop or IDE):

```
/plugin marketplace add PicsArt/gen-ai-skills
/plugin install picsart@picsart
```

Then say *"Show me what Picsart can do."* It signs you in to Picsart and shows your credits.

<details>
<summary><b>Codex, Cursor and other agents</b></summary>

<br>

**Codex**

```bash
codex plugin marketplace add PicsArt/gen-ai-skills
codex plugin add picsart@picsart
```

**Cursor, Copilot and other agents that read `SKILL.md`**

```bash
npx skills add PicsArt/gen-ai-skills
```

Then connect the MCP server as in step 2. Every other route (`gh skill`, the `./setup` script, OpenClaw, Hermes) and how to update are in [INSTALL.md](./INSTALL.md).

</details>

### 2. Or connect the Picsart MCP directly

For Claude.ai, ChatGPT or any MCP client, add a custom connector with this URL and sign in with your Picsart account:

```
https://api.picsart.com/gen-ai/mcp
```

In Claude Code without the plugin:

```bash
claude mcp add --transport http picsart https://api.picsart.com/gen-ai/mcp
```

The direct connection gives you the Picsart tools. The plugin adds the guided use cases and commands on top.

> [!TIP]
> Want to edit your own photos and videos rather than make new ones? [Picsart Media Studio](https://github.com/PicsArt/media-studio) is the sibling plugin for that.

## What you can make

Type the command with your brief, or just say the example prompt: the agent picks the right use case.

| | Use case | Try saying | Start with |
|:-:|---|---|---|
| <img src="https://pcdn.picsart.com/templates-cdn/8dfa1106-be1e-4724-8838-990230c9408e.webp" width="160" alt="An astronaut on a red planet"> | **Produce a short film**<br>A short film from your story, with recurring characters and one look, scene by scene. | *Make a short film from my story.* | `/picsart:movie-producer` |
| <img src="https://pcdn.picsart.com/templates-cdn/efb15aa8-dae6-471a-b545-18d9356c54ff.webp" width="160" alt="Two characters in a neon-lit street"> | **Make a short drama**<br>A vertical drama series, pilot or episode with a recurring cast and cliffhangers. | *Make a short drama series from my idea.* | `/picsart:make-short-drama` |
| <img src="https://pcdn.picsart.com/templates-cdn/57cdd348-86ac-4dc1-aa4f-e152c0f83779.webp" width="160" alt="A cartoon fox holding a lantern"> | **Make a cartoon**<br>Cast a character and make a short animated scene you can edit afterwards. | *Make me an animated story with a character.* | `/picsart:cartoon` |
| <img src="https://pcdn.picsart.com/templates-cdn/0c50ebd7-aca8-47f4-9f27-67947321422c.webp" width="160" alt="A boy beside a drawn mind map"> | **Make an explainer**<br>One idea made clear by a narrator and a diagram that draws itself. | *Make me an animated explainer about an idea.* | `/picsart:explainer` |
| <img src="https://pcdn.picsart.com/templates-cdn/7f9525f6-6a24-4093-bb28-65a814e5ba5e.webp" width="160" alt="A product bottle with floating shapes"> | **Animate a design**<br>A Figma design, your logo or product photos become a motion-designed ad or reel. | *Animate my design into a short motion video.* | `/picsart:animate-design` |
| <img src="https://pcdn.picsart.com/templates-cdn/89221869-3df2-4412-8b53-6da90a3529da.webp" width="160" alt="A laptop with app screens"> | **Make screen videos**<br>A screen recording of your app or site becomes a tutorial, how-to shorts or a promo. | *Turn my screen recording into short how-to videos.* | `/picsart:make-screen-videos` |
| <img src="https://pcdn.picsart.com/templates-cdn/2dc74959-0512-49ea-8334-d7c8de0a4e1b.webp" width="160" alt="A monitor showing a video edit"> | **Edit your footage**<br>Your clips cut into a reel, highlight, montage, lesson or interview, cut on the words. | *Cut my footage into a 30-second vertical reel.* | `/picsart:edit` |
| <img src="https://pcdn.picsart.com/templates-cdn/1f1a800f-40da-4093-a50a-917db62fae42.webp" width="160" alt="Three vertical clips from one podcast"> | **Make clips**<br>One long video or podcast cut into several ready-to-post vertical clips. | *Cut this podcast episode into three vertical clips.* | `/picsart:clips` |
| <img src="https://pcdn.picsart.com/templates-cdn/2919f2c8-01c7-49fb-a832-db3be1c6bfbe.webp" width="160" alt="Two phones showing the same layout with new photos"> | **Recreate a video**<br>A reference video rebuilt with your own photos and text: same layout, timing and motion. | *Recreate this reference video with my own photos and text.* | `/picsart:recreate-video` |
| <img src="https://pcdn.picsart.com/templates-cdn/2502d042-3c95-4b0b-ab3b-c1a1461a2e21.webp" width="160" alt="One shot split between two characters"> | **Recast**<br>Your character, a person or a product put into your own video, the motion kept. | *Put my character into my video.* | `/picsart:recast-video` |
| <img src="https://pcdn.picsart.com/templates-cdn/d8d8c3ed-05d2-409b-a6d6-2e14408fa9b4.webp" width="160" alt="A character reference sheet from four angles"> | **Make a character**<br>One consistent character, designed and saved to your Assets to reuse. | *Make me an AI character.* | `/picsart:character` |
| <img src="https://pcdn.picsart.com/templates-cdn/358481c4-ed41-45a0-a572-ab0402e87421.webp" width="160" alt="An open comic book"> | **Make comics**<br>A photo of you becomes the hero of a comic, a tale, a reel or an anime series. | *Turn my photo into a ComicMe creation.* | `/picsart:comic` |
| <img src="https://pcdn.picsart.com/cms-uploads/ca71e12d-85eb-41c0-8678-e21273f07a21.gif" width="160" alt="A portrait edited step by step"> | **Generate media**<br>Make or edit an image, video, voice line, sound or song, each price quoted first. | *Make an image, a video or audio from my prompt.* | `/picsart:generate-media` |

## Commands

With the plugin, commands start with `/picsart:`. A skills-only install drops the prefix (`/reel`). Anything you type after a command wins over its defaults.

| Command | What it does |
|---|---|
| **Getting going** | |
| `/picsart:get-started` | Connect your account and see what Picsart can do |
| `/picsart:assets` | See your videos, images, audio, characters and films |
| **Films and stories** | |
| `/picsart:script-to-film` | Make a short film from your own script, kept as written |
| `/picsart:animatic` | Draft your short film as a voiced storyboard animatic, no video yet |
| `/picsart:fix-film` | Fix a short film made here, from your notes with times |
| `/picsart:story` | A vertical story episode, built in stages: slides, voice, video |
| `/picsart:cartoon` | Cast a character and make a short animated scene |
| `/picsart:explainer` | Explain one idea with a narrator and a diagram that draws itself |
| `/picsart:character` | Make one AI character with no film, saved to your Assets |
| `/picsart:comic` | Turn a photo into a comic, a tale, a video, a reel or an anime series |
| **Your footage** | |
| `/picsart:edit` | Edit your footage into one finished video |
| `/picsart:reel` | Cut your talking footage into one vertical short |
| `/picsart:highlight` | A highlight reel: the best moments of your footage, back to back |
| `/picsart:montage` | Join your clips and photos into one music-led short |
| `/picsart:slideshow` | Turn your photos into a titled vertical slideshow |
| `/picsart:lesson` | Cut a lesson filmed to camera into a short, one step at a time |
| `/picsart:interview` | Edit an interview with B-roll, brief to delivery |
| `/picsart:broll` | Cut B-roll under a voice-over, brief to delivery |
| `/picsart:remix` | Copy a reference reel's structure onto your script, never its content |
| `/picsart:recast-video` | Put your character or product into your own video |
| **Clips** | |
| `/picsart:clips` | Several standalone shorts from one podcast or interview |
| `/picsart:clipper` | Clip a long video into standalone shorts |
| `/picsart:channel-clips` | Clips from a long video or its link, in the look of a short you bring |
| `/picsart:split-clips` | Split-screen podcast shorts in your channel's format |
| `/picsart:repost` | Repost a landscape video as a vertical one, the speaker kept in frame |
| **Design and ads** | |
| `/picsart:logo-reveal` | Animate your logo into a short logo reveal |
| `/picsart:animated-ad` | Turn your logo and product photos into an animated ad |
| `/picsart:swap-ad-content` | Swap new photos and text into your own animated ad or template |
| `/picsart:screen-shorts` | Turn a screen recording into how-to shorts |
| **Quick edits** | |
| `/picsart:captions` | Add word-timed captions to your video in a bold style |
| `/picsart:voiceover` | Add a voiceover to your video or script, in the language you pick |
| `/picsart:relight` | Relight your video: a new light, time of day or weather |
| `/picsart:product-background` | Put your product photo on a clean studio background |
| `/picsart:upscale-photo` | Upscale a photo: bigger, sharper and cleaner |
| `/picsart:merge` | Join several clips into one file, in order |

Every use case in the gallery above is a command too, by its own name (for example `/picsart:movie-producer`).

## Coming soon

Already built and on its way to this repo in an upcoming release.

<table>
<tr>
<td width="50%" valign="top">
<a href="https://pcdn.picsart.com/templates-cdn/2c69d0d1-142d-4d3b-9271-5f39bf772ea7.mp4"><img src="./assets/readme/creature-epic.gif" width="100%" alt="An epic beast going from grey clay sculpt to a roaring creature in a rainy shipyard"></a>
<p align="center"><sub>Epic beast · <a href="https://pcdn.picsart.com/templates-cdn/2c69d0d1-142d-4d3b-9271-5f39bf772ea7.mp4">watch in full quality</a></sub></p>
</td>
<td width="50%" valign="top">
<a href="https://pcdn.picsart.com/templates-cdn/d1676fd0-d2c3-4e22-8292-6920092132a0.mp4"><img src="./assets/readme/creature-cute.gif" width="100%" alt="A cute leafy critter going from grey clay sculpt to a finished creature in a forest"></a>
<p align="center"><sub>Cute critter · <a href="https://pcdn.picsart.com/templates-cdn/d1676fd0-d2c3-4e22-8292-6920092132a0.mp4">watch in full quality</a></sub></p>
</td>
</tr>
</table>

| What's coming | What it makes |
|---|---|
| **Make a creature** | Design an original creature or monster, epic or cute, and show it being made: a breakdown loop from grey clay sculpt through wireframe and materials to the finished creature moving in a real place, with its roar or call. |
| **Dub a video** | Your video in other languages: your words translated and spoken in a voice close to yours, on your timing, over your own background sound, with lip sync when one face talks to camera. |

## FAQ

| Question | Answer |
|---|---|
| **What does it cost?** | Steps that make media use your Picsart credits. Every paid step is quoted first, and nothing is charged until you say yes. |
| **Where are my files saved?** | In your Picsart account: results open from their card, you can save them to your Picsart Drive, and characters and films appear in your Assets. |
| **Is my content private?** | Your uploads and results stay in your Picsart account, under the [Picsart Privacy Policy](https://picsart.com/privacy-policy/). |
| **Will it act without asking?** | No. The agent asks before it spends credits, and it posts to your social accounts only when you say so. |
| **Do I need an account?** | Yes, a Picsart account. The agent asks you to sign in the first time a step needs it. |

## Links

| Where | Link |
|---|---|
| Picsart | [picsart.com](https://picsart.com) |
| Picsart for Claude | [picsart.com/plugins/claude](https://picsart.com/plugins/claude/) |
| All Picsart plugins and apps | [picsart.com/plugins](https://picsart.com/plugins/) |
| Official MCP server | `https://api.picsart.com/gen-ai/mcp` ([`.mcp.json`](./.mcp.json)) |
| Picsart Media Studio (edit your own media) | [PicsArt/media-studio](https://github.com/PicsArt/media-studio) |
| Every install option | [INSTALL.md](./INSTALL.md) |

## The skills library

<details>
<summary><b>Every skill in this repo</b>, one line each</summary>

<br>

Generated from the Picsart plugin; [`generated.json`](./generated.json) lists them. Don't edit these folders by hand: the next generation overwrites them. A use case loads other skills by name, so install the whole plugin rather than one skill.

<!-- generated-skills:start -->

Use cases, the entry points a user asks for:

| Skill | Description |
|---|---|
| [`animate-design`](./skills/animate-design) | Turn static material into a real motion-designed video. |
| [`animated-explainer`](./skills/animated-explainer) | Make an animated explainer you can edit afterwards: one idea made clear by narration and drawn or built 2D or 3D animation (a diagram, objects, numbers, a host character) that grows as each part is named, not generated video. |
| [`animated-story`](./skills/animated-story) | Make an animated story you can edit afterwards: drawn or built 2D or 3D animation, with characters, objects or just shapes, played as a scene, not generated video. |
| [`assets`](./skills/assets) | Open the Picsart Assets panel on what the user made with Picsart. |
| [`edit-footage`](./skills/edit-footage) | Make videos from the user's own footage, or copy a reel's structure onto their script. |
| [`generate-media`](./skills/generate-media) | Make an image, a video, a voice line, a sound or a song from a prompt, or edit a picture or product photo. |
| [`get-started`](./skills/get-started) | Get started with Picsart Video. |
| [`make-character`](./skills/make-character) | Make one AI character with no film. |
| [`make-clips`](./skills/make-clips) | Cut one long video into several standalone clips. |
| [`make-comics`](./skills/make-comics) | Turn a photo into a ComicMe creation. |
| [`make-screen-videos`](./skills/make-screen-videos) | Turn a screen recording of an app or site into videos. |
| [`make-short-drama`](./skills/make-short-drama) | Make a vertical drama series, pilot or episode with a recurring cast. |
| [`movie-producer`](./skills/movie-producer) | Make a short narrative film from a story, with recurring characters, one look and approved cast/location references, then draft video and a reviewed cut. |
| [`recast`](./skills/recast) | Put the user's own characters, people or things into a video of theirs with Recast. |
| [`recreate-video`](./skills/recreate-video) | Rebuild a reference video as an editable animated scene that moves and looks like it. |

Skills the use cases load:

| Skill | Description |
|---|---|
| [`ai-presenter`](./skills/ai-presenter) | Put a generated presenter on screen and keep them honest. |
| [`app-ui-animation`](./skills/app-ui-animation) | Build a phone or web UI in a scene with scrolling, carousels, button feedback, cursor paths and clicks, context menus, drag-and-drop, synchronized controls, bottom sheets, frosted-glass panels and boxes that fit their text (chat bubbles, tags, badges). |
| [`asset-audit`](./skills/asset-audit) | Audit media assets BEFORE they enter scene cards, boxes or looks. |
| [`background-music`](./skills/background-music) | Draft, generate and lay an instrumental music bed under a finished video's speech. |
| [`caption-decorations`](./skills/caption-decorations) | Author and validate scene caption decorations, choosing between measured procedural decoration presets and arbitrary scene artwork. |
| [`character-rigging`](./skills/character-rigging) | Build and animate a 2D cartoon character in a scene. |
| [`custom-transitions`](./skills/custom-transitions) | How to write a new scene transition as an inline JSON definition. |
| [`design-layer-import`](./skills/design-layer-import) | Bring a design or static assets into a scene as LAYERS, not flat frames, whenever they are going to move. |
| [`drama-series-writing`](./skills/drama-series-writing) | Write a drama series' bible, season arc and episode cliffhangers, from templates or the user's idea. |
| [`edit-on-your-computer`](./skills/edit-on-your-computer) | Edit footage on the user's own computer. |
| [`edit-pipeline`](./skills/edit-pipeline) | Run an edit of the user's footage as fixed stages, with a project record (standing decisions, approvals, the pace, a locked meaning map, every version), resume from the first stage not done, and the gate rules every check follows. |
| [`face-hiding`](./skills/face-hiding) | Hide the faces in a video or photo by blurring or pixelating them. |
| [`figma-storyboard-animation`](./skills/figma-storyboard-animation) | Turn a Figma storyboard of static frames into an animated scene. |
| [`film-animatic`](./skills/film-animatic) | Draft a film or drama episode over 30 s as a voiced storyboard animatic before its video is bought, when the agent recommended one and the user took it, or the user asked for it, with a still per shot, app screens built as scenes, every line voiced at its shot's time, cut with captions and watched until the user says yes. |
| [`film-cast-design`](./skills/film-cast-design) | Make a film's people, props and places consistent on pictures. |
| [`film-cutting`](./skills/film-cutting) | Cut a film's accepted takes into one scene. |
| [`film-finishing`](./skills/film-finishing) | Finish a film after picture lock. |
| [`film-shot-generation`](./skills/film-shot-generation) | Shoot a film's shots as runs. |
| [`film-story-writing`](./skills/film-story-writing) | Write a short film's story and break it down. |
| [`footage-analysis`](./skills/footage-analysis) | Watch the user's own talking footage and turn it into facts you can build on. |
| [`footage-reframing`](./skills/footage-reframing) | Put the user's own footage in a frame of another shape. |
| [`large-scene-assembly`](./skills/large-scene-assembly) | Build large editable scenes by decomposing a timeline into bounded scenes and reusable components, defining timing and asset contracts, then assembling and safely consolidating them. |
| [`linked-element-motion`](./skills/linked-element-motion) | Keep related scene elements aligned and moving together, including container resizing, shared fades, content reveals and sibling reflow. |
| [`lip-sync-lines`](./skills/lip-sync-lines) | Make a rigged character's mouth move on its spoken lines. |
| [`motion-design-craft`](./skills/motion-design-craft) | The craft of adding motion to any scene, whatever the video. |
| [`motion-intent`](./skills/motion-intent) | Choose and diagnose scene motion from communication intent before selecting presets or keyframes. |
| [`motion-pattern-library`](./skills/motion-pattern-library) | Worked scene motion patterns for entrances, exits, stagger, directional nudges, emphasis, ambient life, springs, arcs, layered beats, parenting, parallax, focus, wipes, drawn strokes, cartoon fast motion (smears, multiples, speed lines), slapstick props (a thrown or bounced prop landing on a socket, stars circling a head), and text that counts or swaps words (a price or score counter, a countdown, a timecode). |
| [`motion-review`](./skills/motion-review) | Review an existing scene for motion that is confusing, mistimed, distracting, broken at a seam, or unnecessarily expensive. |
| [`motion-scene-continuity`](./skills/motion-scene-continuity) | Plan and diagnose continuity across scene beats and scene boundaries—semantic handoffs, dominant direction, shared visual carriers, causal action/reaction, intentional resets, and seam verification. |
| [`motion-tracking-from-video`](./skills/motion-tracking-from-video) | Measure what objects visibly do in a video. |
| [`music-scoring`](./skills/music-scoring) | Score a video whose music leads it. |
| [`open-picsart-app`](./skills/open-picsart-app) | Open Picsart beside the conversation. |
| [`photo-slideshow`](./skills/photo-slideshow) | Build a photo promo or slideshow in a scene. |
| [`picsart-video-rules`](./skills/picsart-video-rules) | The rules every Picsart Video use case follows. |
| [`quality-review`](./skills/quality-review) | Check work before the user sees it. |
| [`quick-merge-and-export`](./skills/quick-merge-and-export) | The shortest path from media URLs to a rendered file. |
| [`realistic-color-grade`](./skills/realistic-color-grade) | Make a video's colours look more realistic and natural with the ai_realism look. |
| [`reel-structure`](./skills/reel-structure) | Read a reference reel's structure and format, never its content. |
| [`reference-fragment-matching`](./skills/reference-fragment-matching) | Rebuild a reference video as a scene one fragment at a time. |
| [`resting-frame-rules`](./skills/resting-frame-rules) | Keep every element whole or gone whenever motion stops. |
| [`retention-hooks`](./skills/retention-hooks) | Keep a short video watched to the end with open loops. |
| [`scene-3d-authoring`](./skills/scene-3d-authoring) | Build a 3D scene (a composition whose space is 3d). |
| [`scene-animation-reference`](./skills/scene-animation-reference) | How a scene expresses motion. |
| [`scene-building-basics`](./skills/scene-building-basics) | Build and edit a scene with the scene tools. |
| [`scene-template-remix`](./skills/scene-template-remix) | Select, reuse and customize scene catalog items. |
| [`screen-recording-analysis`](./skills/screen-recording-analysis) | Read a screen recording from its pixels. |
| [`screen-recording-layouts`](./skills/screen-recording-layouts) | Lay a screen recording out in a 1080x1920 vertical frame or a 1920x1080 landscape one. |
| [`screen-recording-zoom`](./skills/screen-recording-zoom) | The house zoom for screen footage in a panel. |
| [`screen-ui-redesign`](./skills/screen-ui-redesign) | Recreate the screens of a recording as designed motion UI. |
| [`sd2-pe`](./skills/sd2-pe) | Use only for a Seedance 2.0 model (model ids seedance-2.0*): optimizes user prompts for Seedance 2.0 multi-modal video generation. |
| [`sd25-pe`](./skills/sd25-pe) | Use only for a Seedance 2.5 model (model ids seedance-2.5*): optimizes text, stories, or optional multimodal references for Seedance 2.5 text-to-video, multi-reference generation, keyframes, storyboards, blockouts, video editing, audio editing, or extension. |
| [`social-posting`](./skills/social-posting) | Offer once to post a final video or image the user approved to their own TikTok, Instagram, YouTube or other connected accounts, and on a yes post it through the app's post preview. |
| [`speech-aware-cutting`](./skills/speech-aware-cutting) | Choose the moments of talking footage worth keeping and cut them so no one is clipped mid-sentence. |
| [`spoken-captions`](./skills/spoken-captions) | Put spoken words on screen from the transcript. |
| [`visual-style`](./skills/visual-style) | A video's style, chosen by eye and kept. |
| [`visual-styles`](./skills/visual-styles) | The animation-film and graphic drawing styles (101 recipes. |
| [`voice-over-generation`](./skills/voice-over-generation) | Generate a voice-over from written lines. |

<!-- generated-skills:end -->

Hand-written:

| Skill | Description |
|---|---|
| [`picsart-add-media`](./skills/picsart-add-media) | Turn the user's own files into hosted URLs with the gen-ai MCP's upload tools. |
| [`style-guide-builder`](./skills/style-guide-builder) | Build a reusable visual style guide from reference images. |
| [`video-prompt-engineer`](./skills/video-prompt-engineer) | Write and fix prompts for AI video generation. |

Each skill is a folder under `skills/` with a `SKILL.md` that follows the open [Agent Skills specification](https://agentskills.io/specification). The plugin manifests connect the MCP server through [`.mcp.json`](./.mcp.json).

</details>

## Contribute

More skills are welcome. See [CONTRIBUTING.md](./CONTRIBUTING.md) and the [Code of Conduct](./CODE_OF_CONDUCT.md).

## License

[MIT](./LICENSE) · Made by [Picsart](https://picsart.com)
