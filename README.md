<div align="center">

<img src="https://pcdn.picsart.com/cms-uploads/7391b2b3-8376-49f0-9374-73ce49941e03.gif" width="100%" alt="Picsart Video for AI agents: films, dramas, cartoons, motion design, reels and tutorials">

# Picsart Video for AI agents

**Make videos, images and sound in Claude and your AI assistant. Describe it, see a preview, get it in your chat.**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](./LICENSE)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-D97757)](#1-install-the-plugin-recommended)
[![Picsart MCP](https://img.shields.io/badge/Picsart-MCP-8A2BE2)](https://picsart.com/gen-ai-mcp/)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-555555)](https://agentskills.io/specification)

[**Install**](#install) · [What you can make](#what-you-can-make) · [Commands](#commands) · [Coming soon](#coming-soon) · [FAQ](#faq) · [Links](#links)

</div>

---

Picsart Video gives your AI agent a creative studio: ready-made workflows for films, dramas, cartoons, explainers, motion design, reels and clips, on Picsart's video, image and audio models. The agent plans with you, shows a preview, and quotes every paid step before anything is charged.

## Install

### 1. Install the plugin (recommended)

One install brings every use case, command and skill below, and connects the Picsart MCP for you.

**Claude Code** (terminal, desktop or IDE):

```
/plugin marketplace add PicsArt/gen-ai-skills
/plugin install picsart@picsart
```

Then say *"Show me what Picsart can do."* It signs you in to Picsart and shows your credits.

**Claude, ChatGPT and more in one click:** open [picsart.com/gen-ai-mcp](https://picsart.com/gen-ai-mcp/) and choose **Add to Claude** or **Add to ChatGPT**.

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

Then connect the MCP as in step 2. Every other route (`gh skill`, the `./setup` script, OpenClaw, Hermes) and how to update are in [INSTALL.md](./INSTALL.md).

</details>

### 2. Or connect the Picsart MCP directly

In any MCP client, add a custom connector named **Picsart** with this URL, then sign in to Picsart once. No API key needed.

```
https://api.picsart.com/gen-ai/mcp
```

In Claude Code without the plugin:

```bash
claude mcp add --transport http picsart https://api.picsart.com/gen-ai/mcp
```

The direct connection gives you the Picsart tools. The plugin adds the guided use cases and commands on top. Every app's steps are on [picsart.com/gen-ai-mcp](https://picsart.com/gen-ai-mcp/).

> [!TIP]
> Want to edit your own photos and videos rather than make new ones? [Picsart Media Studio](https://github.com/PicsArt/media-studio) is the sibling plugin for that.

## What you can make

Type the command with your brief, or just say the example: the agent picks the right use case.

<!-- use-cases:start -->

| | Use case | Try saying | Start with |
|:-:|---|---|---|
| <img src="./assets/readme/uc-film.gif" width="140" alt="A frightened girl in red light, from a short film"> | **Produce a short film**<br>Make a short film from your story, scene by scene. | *Make a short film from my story.* | `/picsart:movie-producer` |
| <img src="./assets/readme/uc-drama.gif" width="140" alt="A woman tends a man in a hospital bed, from a drama episode"> | **Make a short drama**<br>Make a vertical drama series with a recurring cast. | *Make a short drama series from my idea.* | `/picsart:make-short-drama` |
| <img src="./assets/readme/uc-cartoon.gif" width="140" alt="A 3D cartoon mother and daughter baking cookies"> | **Make a cartoon**<br>Cast a character and make a short animated scene. | *Make me an animated story with a character.* | `/picsart:cartoon` |
| <img src="./assets/readme/uc-explainer.gif" width="140" alt="A chalkboard explainer: how plants eat"> | **Make an explainer**<br>Explain one idea with a narrator and a diagram that grows. | *Make me an animated explainer about an idea.* | `/picsart:explainer` |
| <img src="./assets/readme/uc-design.gif" width="140" alt="Kinetic type: make words move with zoom"> | **Animate a design**<br>Turn a design or your assets into a motion video. | *Animate my design into a short motion video.* | `/picsart:animate-design` |
| <img src="./assets/readme/uc-screen.gif" width="140" alt="A set of how-to shorts made from one screen recording"> | **Make screen videos**<br>Turn a screen recording into how-to videos. | *Turn my screen recording into short how-to videos.* | `/picsart:make-screen-videos` |
| <img src="./assets/readme/uc-edit.gif" width="140" alt="Travel clips cut into one vertical reel"> | **Edit your footage**<br>Edit your footage into a reel or a finished video. | *Cut my footage into a 30-second vertical reel.* | `/picsart:edit` |
| <img src="./assets/readme/uc-clips.gif" width="140" alt="Three vertical clips framed from one video"> | **Make clips**<br>Cut one long video into several ready-to-post clips. | *Cut this podcast episode into three vertical clips.* | `/picsart:clips` |
| <img src="./assets/readme/uc-recreate.gif" width="140" alt="A reference video and the same edit with new footage"> | **Recreate a video**<br>Rebuild a reference video with your own photos and text. | *Recreate this reference video with my own photos and text.* | `/picsart:recreate-video` |
| <img src="./assets/readme/uc-recast.gif" width="140" alt="The same subway shot with a woman, then a man"> | **Recast**<br>Put your character or product into your own video. | *Put my character into my video.* | `/picsart:recast-video` |
| <img src="./assets/readme/uc-character.gif" width="140" alt="A consistent creator character filming by a ring light"> | **Make a character**<br>Design one consistent character and save it to your Assets. | *Make me an AI character.* | `/picsart:character` |
| <img src="./assets/readme/uc-comics.jpg" width="140" alt="A comic cover: The Umbrella That Knew Too Much"> | **Make comics**<br>Turn a photo into a comic, tale, video, reel or anime series. | *Turn my photo into a ComicMe creation.* | `/picsart:comic` |
| <img src="./assets/readme/uc-generate.gif" width="140" alt="A coffee shop ad with a barista serving lattes"> | **Generate media**<br>Make or edit images, video, voice, sound and music. | *Make an image, a video or audio from my prompt.* | `/picsart:generate-media` |

<!-- use-cases:end -->

## Commands

With the plugin, commands start with `/picsart:`. A skills-only install drops the prefix (`/reel`). Anything you type after a command wins over its defaults.

<!-- commands:start -->

| Command | What it does |
|---|---|
| **Edit your footage** | |
| `/picsart:reel` | Cut your talking footage into one vertical short |
| `/picsart:highlight` | A highlight reel: the best moments of your footage, back to back |
| `/picsart:montage` | Join your clips and photos into one music-led short |
| `/picsart:slideshow` | Turn your photos into a titled vertical slideshow |
| `/picsart:lesson` | Cut a lesson filmed to camera into a short, one step at a time |
| `/picsart:remix` | Copy a reference reel's structure onto your script, never its content |
| `/picsart:edit` | Edit your footage into one finished video |
| `/picsart:broll` | Cut B-roll under a voice-over, brief to delivery |
| `/picsart:interview` | Edit an interview with B-roll, brief to delivery |
| `/picsart:repost` | Repost a landscape video as a vertical one, the speaker kept in frame |
| `/picsart:merge` | Join several clips into one file, in order |
| `/picsart:fix-film` | Fix a short film made here, from your notes with times |
| `/picsart:captions` | Add word-timed captions to your video in a bold style |
| `/picsart:voiceover` | Add a voiceover to your video or script, in the language you pick |
| **Make clips** | |
| `/picsart:clips` | Several standalone shorts from one podcast or interview |
| `/picsart:channel-clips` | Clips from a long video or its link, in the look of a short you bring |
| `/picsart:split-clips` | Split-screen podcast shorts in your channel's format |
| **Make screen videos** | |
| `/picsart:screen-shorts` | Turn a screen recording into how-to shorts |
| **Recast** | |
| `/picsart:recast-video` | Put your character or product into your own video |
| **Animate a design** | |
| `/picsart:logo-reveal` | Animate your logo into a short logo reveal |
| `/picsart:animated-ad` | Turn your logo and product photos into an animated ad |
| **Make an explainer** | |
| `/picsart:explainer` | Explain one idea with a narrator and a diagram that draws itself |
| **Make a cartoon** | |
| `/picsart:cartoon` | Cast a character and make a short animated scene |
| **Recreate a video** | |
| `/picsart:swap-ad-content` | Swap new photos and text into your own animated ad or template |
| **Produce a short film** | |
| `/picsart:animatic` | Draft your short film as a voiced storyboard animatic, no video yet |
| `/picsart:script-to-film` | Make a short film from your own script, kept as written |
| **Make a short drama** | |
| `/picsart:story` | A vertical story episode, built in stages: slides, voice, video |
| **Make comics** | |
| `/picsart:comic` | Turn a photo into a comic, a tale, a video, a reel or an anime series |
| **Make a character** | |
| `/picsart:character` | Make one AI character with no film, saved to your Assets |
| **Generate media** | |
| `/picsart:product-background` | Put your product photo on a clean studio background |
| `/picsart:upscale-photo` | Upscale a photo: bigger, sharper and cleaner |
| `/picsart:relight` | Relight your video: a new light, time of day or weather |
| **Get started** | |
| `/picsart:get-started` | Connect your account and see what Picsart can do |
| **Browse assets** | |
| `/picsart:assets` | See your videos, images, audio, characters and films |

<!-- commands:end -->

Every use case in the gallery is a command too, by its own name (for example `/picsart:movie-producer`).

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
| **Is it free?** | Adding Picsart is free. Making media uses your Picsart credits, and every paid step is quoted first: nothing is charged until you say yes. |
| **Do I need an API key?** | No. Sign in to your Picsart account once; the agent asks the first time a step needs it. |
| **Where are my files saved?** | In your Picsart account: results open from their card, you can save them to your Picsart Drive, and characters and films appear in your Assets. |
| **Is my content private?** | Your uploads and results stay in your Picsart account, under the [Picsart Privacy Policy](https://picsart.com/privacy-policy/). |
| **Will it act without asking?** | No. The agent asks before it spends credits, and it posts to your social accounts only when you say so. |

## Links

| Where | Link |
|---|---|
| Picsart | [picsart.com](https://picsart.com) |
| Picsart MCP: install in Claude, ChatGPT and more | [picsart.com/gen-ai-mcp](https://picsart.com/gen-ai-mcp/) |
| MCP server URL | `https://api.picsart.com/gen-ai/mcp` ([`.mcp.json`](./.mcp.json)) |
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
| [`animate-design`](./skills/animate-design) | Turn a Figma design or the user's own assets (photos, logos, screens, frames) into a motion-designed video. |
| [`animated-explainer`](./skills/animated-explainer) | Make an animated explainer you can edit afterwards. |
| [`animated-story`](./skills/animated-story) | Make an animated story you can edit afterwards. |
| [`assets`](./skills/assets) | Open the Picsart Assets panel on what the user made. |
| [`dub-video`](./skills/dub-video) | Dub the user's own video into one or more other languages. |
| [`edit-footage`](./skills/edit-footage) | Edit the user's footage, or copy a reel's structure onto a script. |
| [`generate-media`](./skills/generate-media) | Make an image, video (Firegoat), voice, sound or song, or edit a product photo's background, enhance, upscale or vectorize a picture, relight or upscale a video, outpaint, dub a recording into a new language, change the voice, copy a reference video's motion, camera move. |
| [`get-started`](./skills/get-started) | Get started with Picsart Video. |
| [`make-ads`](./skills/make-ads) | Make, run or review a Google ad, Facebook ad or Instagram ad, with regular checks. |
| [`make-character`](./skills/make-character) | Make one AI character with no film. |
| [`make-clips`](./skills/make-clips) | Cut one long video into several standalone clips. |
| [`make-comics`](./skills/make-comics) | Turn a photo into a ComicMe creation. |
| [`make-creature`](./skills/make-creature) | Design an original creature or monster, epic or cute, and show it being made. |
| [`make-screen-videos`](./skills/make-screen-videos) | Turn a screen recording of an app or site into videos. |
| [`make-scripted-video`](./skills/make-scripted-video) | Make a video ad, or any short video that tells a story or follows a script, in any genre or style. |
| [`make-short-drama`](./skills/make-short-drama) | Make a vertical drama series, pilot or episode with a recurring cast. |
| [`movie-producer`](./skills/movie-producer) | Make a film or movie when the user asks for one, from a story or script, with an animatic when it pays off, or continue a film. |
| [`picsart-video-rules`](./skills/picsart-video-rules) | The rules every Picsart Video use case follows. |
| [`recast`](./skills/recast) | Put the user's own characters, people or products into a video of theirs with Recast. |
| [`recreate-video`](./skills/recreate-video) | Rebuild a reference video as an editable animated scene with its layout, timing and motion, with the user's own photos and text. |
| [`sketchboard`](./skills/sketchboard) | Direct AI video clips in rough 3D. |

Skills the use cases load:

| Skill | Description |
|---|---|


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
