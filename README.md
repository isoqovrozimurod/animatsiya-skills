# Animation skills

**English** | [O'zbekcha](README.uz.md)

**Curated and organised by [isoqovrozimurod](https://github.com/isoqovrozimurod)**

129 agent skills in one place: web animation, motion graphics, 3D (three.js and Blender), video from code, Instagram Reels, editing and voice.
They work in Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot and other agents.

A skill is a set of instructions (`SKILL.md`) plus supporting files that an agent reads on its own when the task needs it.
For example, if you ask for a logo animation, the agent reads the `logo-animation` and `animatsiya-qoidalari` skills and works by their rules.

## Install

You need Node.js (it ships with `npx`).

### Everything in one command

For Claude Code:

```
npx skills add isoqovrozimurod/animatsiya-skills --skill '*' -g -a claude-code -y
```

For another agent, change the name after `-a`:
`codex`, `cursor`, `gemini-cli`, `github-copilot`, `windsurf`, `opencode`, `cline`, `roo`, `kiro-cli`, `qwen-code`, `goose`, `amp`, `trae`, `zed`.

### A single skill

```
npx skills add isoqovrozimurod/animatsiya-skills --skill gsap-core -g -a claude-code -y
```

### List the skills (without installing)

```
npx skills add isoqovrozimurod/animatsiya-skills --list
```

### Update

```
npx skills update
```

### By hand

Download the repo and copy the `skills/<name>` folder you need into your agent's skills folder.
In Claude Code that folder is `~/.claude/skills/`.

### Slow internet

The repo is about 75 MB, and by default `npx skills` waits 5 minutes for the download.
If it stops with `Clone timed out` or `Connection was reset`, raise the limit to 10 minutes.

Windows (PowerShell):

```
$env:SKILLS_CLONE_TIMEOUT_MS = "600000"; npx skills add isoqovrozimurod/animatsiya-skills --skill '*' -g -a claude-code -y
```

macOS / Linux:

```
SKILLS_CLONE_TIMEOUT_MS=600000 npx skills add isoqovrozimurod/animatsiya-skills --skill '*' -g -a claude-code -y
```

If it still fails, download the repo with git once and install from the local folder:

```
git clone --depth 1 https://github.com/isoqovrozimurod/animatsiya-skills.git
npx skills add ./animatsiya-skills --skill '*' -g -a claude-code -y
```

## claude.ai (Chat) and the Claude app

On claude.ai skills are uploaded one at a time, as ZIP files.

1. Build the ZIP files (needs Python):
   ```
   python tools/claude-ai-zip.py
   ```
   The result is in `dist/`: one ZIP per skill. claude.ai accepts descriptions up to 200 characters, so long descriptions are shortened inside the ZIP only.
   To build just a few: `python tools/claude-ai-zip.py animate gsap-core`.
2. Turn on **code execution** in settings.
3. claude.ai → **Customize → Skills** → **+** → **Upload a skill** → choose the ZIP file.

Good first picks: `animatsiya-qoidalari`, `animate`, `gsap-core`, `hyperframes`, `motion-art-direction`.

## Chatbots without skill support

In ChatGPT, Gemini and others, upload the `SKILL.md` you need (and its `references/` files if any) to the chat or to the project's knowledge, then write "follow these rules".

## What's inside

| Section | Count | Skills |
|---|---|---|
| Rules (start here) | 1 | `animatsiya-qoidalari` |
| UI animation and motion feel | 13 | `animate`, `choreograph`, `emil-design-eng`, `animation-performance`, `animation-vocabulary`, `find-animation-opportunities`, `improve-animations`, `review-animations`, `gestures`, `apple-design`, `learn-taste`, `prototype`, `motion-design` |
| Design | 6 | `impeccable`, `frontend-design`, `design-taste-frontend`, `modern-web-guidance`, `theme-factory`, `canvas-design` |
| GSAP | 8 | `gsap-core`, `gsap-timeline`, `gsap-scrolltrigger`, `gsap-plugins`, `gsap-utils`, `gsap-performance`, `gsap-react`, `gsap-frameworks` |
| Three.js and 3D | 21 | `threejs-fundamentals`, `threejs-animation`, `threejs-geometry`, `threejs-materials`, `threejs-lighting`, `threejs-shaders`, `threejs-postprocessing`, `threejs-interaction`, `threejs-performance`, `threejs-react-three-fiber`, `threejs-textures`, `threejs-loaders`, `threejs-world-generation`, `3d-construction-sequence`, `3d-survey-scan`, `3d-metal-material`, `control-camera-lenses`, `model-threejs-control-icons`, `isometric-animation`, `diagram-animation`, `three-physics-rapier` |
| Blender | 11 | `text-to-blender`, `blender-pro-workflow`, `blender-modeling`, `blender-materials`, `blender-lighting`, `blender-cameras`, `blender-animation`, `blender-rendering`, `blender-export`, `animation-quality-gate`, `orbital-hud-motion` |
| Motion graphics | 26 | `motion-art-direction`, `animation-principles`, `shot-composition`, `logo-animation`, `color-motion`, `motion-background`, `beat-sync-editing`, `after-effects`, `kinetic-typography`, `title-kinetic-typography`, `motion-graphics-direction`, `motion-effects`, `title-sequence-3d`, `animated-chart`, `milestone-reveal`, `launch-video`, `apple-launch-film`, `vox-explainer`, `loop-cover`, `reel-export`, `brand-intake`, `motion-brief-writer`, `motion-prompt-writer`, `reference-to-motion`, `motion-graphics`, `visual-style` |
| Video from code (MP4) | 18 | `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use`, `figma`, `remotion-to-hyperframes`, `reverse-any-video`, `slideshow`, `style-sampling`, `remotion-video`, `cinetic`, `product-film`, `motion-studio`, `html-demo`, `camera-3d-captions`, `session-story`, `music-to-video`, `website-to-video` |
| Generative art, Lottie, Manim | 10 | `algorithmic-art`, `generative-film`, `p5-paint-animation`, `slack-gif-creator`, `text-to-lottie`, `lottie-bodymovin`, `framer-motion`, `manim-composer`, `manimce-best-practices`, `canvas-procedural-animation` |
| Character animation | 4 | `svg-character-animation`, `character-rigging`, `pose-library-design`, `character-animation-qa` |
| Instagram Reels and 3D explainers | 2 | `foydali-reels`, `3d-explainer-reels` |
| Editing and shorts | 7 | `ghost-editor`, `claude-shorts`, `shorts`, `ffmpeg`, `video-edit`, `video-understand`, `video-download` |
| Voice and tools | 2 | `voicestudio`, `find-skills` |

Total: 129.

The three skills written for this collection (`animatsiya-qoidalari`, `foydali-reels`, `3d-explainer-reels`) are in English, with the original Uzbek text next to them in `SKILL.uz.md`.

## Requirements

Most skills are plain text and install nothing.
Some need Node.js, Python or ffmpeg to run, and a few download a large model on first run (for example, `claude-shorts` fetches a ~3 GB speech-recognition model).
The skills in the Blender section need Blender (4.x or 5.x) installed. The agent drives Blender in the background (`blender -b --python script.py`) or through Blender MCP.
Each skill's `SKILL.md` lists what it needs.

## Remotion

The `remotion-best-practices` skill is not in this repo because its source does not state a licence. Install it straight from the source:

```
npx skills add remotion-dev/skills -g -a claude-code -y
```

## Author

This collection was curated and organised by **isoqovrozimurod**.
isoqovrozimurod is also the author of the `animatsiya-qoidalari`, `foydali-reels` and `3d-explainer-reels` skills.

If you use this repo, fork it, or redistribute its skills elsewhere, please credit the source:

> animatsiya-skills — curated by isoqovrozimurod, https://github.com/isoqovrozimurod/animatsiya-skills

Every skill folder has a `CURATED-BY.md` file with this information. Keep it, together with the `LICENSE` file, when you copy a skill.

## Licence

The collection itself (the selection and arrangement of skills, README, CREDITS, `tools/`) and the skills written by isoqovrozimurod are released under the MIT licence: [LICENSE](LICENSE).
Every other skill is distributed under the `LICENSE` file in its own folder (MIT, Apache-2.0 or AGPL-3.0). Details: [CREDITS.md](CREDITS.md).
