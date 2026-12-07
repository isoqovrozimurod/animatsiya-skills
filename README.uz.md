# Animatsiya skillari

[English](README.md) | **O'zbekcha**

**Jamlagan va tartibga solgan: [isoqovrozimurod](https://github.com/isoqovrozimurod)**

129 ta agent skill bitta joyda: web animatsiya, motion grafika, 3D (three.js va Blender), video yaratish, Reels, montaj va ovoz.
Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot va boshqa agentlarda ishlaydi.

Skill — bu agent kerakli paytda o'zi o'qiydigan yo'riqnoma (`SKILL.md`) va unga tegishli fayllar.
Masalan, "logotip animatsiyasini qil" desangiz, agent `logo-animation` va `animatsiya-qoidalari` skillarini o'qib, shu qoidalar bo'yicha ishlaydi.

## O'rnatish

Node.js kerak bo'ladi (`npx` bilan birga keladi).

### Hammasini bitta buyruq bilan

Claude Code uchun:

```
npx skills add isoqovrozimurod/animatsiya-skills --skill '*' -g -a claude-code -y
```

Boshqa agent uchun `-a` dan keyingi nomni almashtiring:
`codex`, `cursor`, `gemini-cli`, `github-copilot`, `windsurf`, `opencode`, `cline`, `roo`, `kiro-cli`, `qwen-code`, `goose`, `amp`, `trae`, `zed`.

### Bitta skill

```
npx skills add isoqovrozimurod/animatsiya-skills --skill gsap-core -g -a claude-code -y
```

### Ro'yxatni ko'rish (o'rnatmasdan)

```
npx skills add isoqovrozimurod/animatsiya-skills --list
```

### Yangilash

```
npx skills update
```

### Qo'lda

Repo'ni yuklab oling va kerakli `skills/<nom>` papkasini agentning skill papkasiga nusxalang.
Claude Code'da bu `~/.claude/skills/` papkasi.

### Internet sekin bo'lsa

Repo hajmi taxminan 75 MB, `npx skills` esa yuklab olishni 5 daqiqagacha kutadi.
`Clone timed out` yoki `Connection was reset` xatosi chiqsa, kutish vaqtini 10 daqiqaga oshiring.

Windows (PowerShell):

```
$env:SKILLS_CLONE_TIMEOUT_MS = "600000"; npx skills add isoqovrozimurod/animatsiya-skills --skill '*' -g -a claude-code -y
```

macOS / Linux:

```
SKILLS_CLONE_TIMEOUT_MS=600000 npx skills add isoqovrozimurod/animatsiya-skills --skill '*' -g -a claude-code -y
```

Shunda ham bo'lmasa, repo'ni bir marta git bilan yuklab oling va mahalliy papkadan o'rnating:

```
git clone --depth 1 https://github.com/isoqovrozimurod/animatsiya-skills.git
npx skills add ./animatsiya-skills --skill '*' -g -a claude-code -y
```

## claude.ai (Chat) va Claude ilovasi

claude.ai'da skill bittadan, ZIP fayl qilib yuklanadi.

1. ZIP fayllarni yasang (Python kerak):
   ```
   python tools/claude-ai-zip.py
   ```
   Natija `dist/` papkasida: har bir skill uchun bitta ZIP. claude.ai tavsifni 200 belgigacha qabul qiladi, shuning uchun uzun tavsiflar faqat ZIP ichida qisqartiriladi.
   Faqat bir nechtasi kerak bo'lsa: `python tools/claude-ai-zip.py animate gsap-core`.
2. Sozlamalarda **code execution** yoqilgan bo'lsin.
3. claude.ai → **Customize → Skills** → **+** → **Upload a skill** → ZIP faylni tanlang.

Boshlash uchun tavsiya: `animatsiya-qoidalari`, `animate`, `gsap-core`, `hyperframes`, `motion-art-direction`.

## Skill qo'llab-quvvatlamaydigan chatbotlar

ChatGPT, Gemini va boshqalarda kerakli `SKILL.md` faylini (zarur bo'lsa `references/` papkasidagi fayllarni ham) suhbatga yoki loyihaning bilim bo'limiga yuklang va "shu qoidalar bo'yicha ishla" deb yozing.

## Ichida nima bor

| Bo'lim | Soni | Skillar |
|---|---|---|
| Qoidalar (shundan boshlang) | 1 | `animatsiya-qoidalari` |
| UI animatsiya va harakat hissi | 13 | `animate`, `choreograph`, `emil-design-eng`, `animation-performance`, `animation-vocabulary`, `find-animation-opportunities`, `improve-animations`, `review-animations`, `gestures`, `apple-design`, `learn-taste`, `prototype`, `motion-design` |
| Dizayn | 6 | `impeccable`, `frontend-design`, `design-taste-frontend`, `modern-web-guidance`, `theme-factory`, `canvas-design` |
| GSAP | 8 | `gsap-core`, `gsap-timeline`, `gsap-scrolltrigger`, `gsap-plugins`, `gsap-utils`, `gsap-performance`, `gsap-react`, `gsap-frameworks` |
| Three.js va 3D | 21 | `threejs-fundamentals`, `threejs-animation`, `threejs-geometry`, `threejs-materials`, `threejs-lighting`, `threejs-shaders`, `threejs-postprocessing`, `threejs-interaction`, `threejs-performance`, `threejs-react-three-fiber`, `threejs-textures`, `threejs-loaders`, `threejs-world-generation`, `3d-construction-sequence`, `3d-survey-scan`, `3d-metal-material`, `control-camera-lenses`, `model-threejs-control-icons`, `isometric-animation`, `diagram-animation`, `three-physics-rapier` |
| Blender | 11 | `text-to-blender`, `blender-pro-workflow`, `blender-modeling`, `blender-materials`, `blender-lighting`, `blender-cameras`, `blender-animation`, `blender-rendering`, `blender-export`, `animation-quality-gate`, `orbital-hud-motion` |
| Motion grafika | 26 | `motion-art-direction`, `animation-principles`, `shot-composition`, `logo-animation`, `color-motion`, `motion-background`, `beat-sync-editing`, `after-effects`, `kinetic-typography`, `title-kinetic-typography`, `motion-graphics-direction`, `motion-effects`, `title-sequence-3d`, `animated-chart`, `milestone-reveal`, `launch-video`, `apple-launch-film`, `vox-explainer`, `loop-cover`, `reel-export`, `brand-intake`, `motion-brief-writer`, `motion-prompt-writer`, `reference-to-motion`, `motion-graphics`, `visual-style` |
| Video yaratish (koddan MP4) | 18 | `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use`, `figma`, `remotion-to-hyperframes`, `reverse-any-video`, `slideshow`, `style-sampling`, `remotion-video`, `cinetic`, `product-film`, `motion-studio`, `html-demo`, `camera-3d-captions`, `session-story`, `music-to-video`, `website-to-video` |
| Generativ san'at, Lottie, Manim | 10 | `algorithmic-art`, `generative-film`, `p5-paint-animation`, `slack-gif-creator`, `text-to-lottie`, `lottie-bodymovin`, `framer-motion`, `manim-composer`, `manimce-best-practices`, `canvas-procedural-animation` |
| Personaj animatsiyasi | 4 | `svg-character-animation`, `character-rigging`, `pose-library-design`, `character-animation-qa` |
| Instagram Reels va 3D tushuntirish | 2 | `foydali-reels`, `3d-explainer-reels` |
| Montaj va shorts | 7 | `ghost-editor`, `claude-shorts`, `shorts`, `ffmpeg`, `video-edit`, `video-understand`, `video-download` |
| Ovoz va asboblar | 2 | `voicestudio`, `find-skills` |

Jami: 129 ta.

Shu to'plam uchun yozilgan uchta skill (`animatsiya-qoidalari`, `foydali-reels`, `3d-explainer-reels`) inglizcha, o'zbekcha asl matni yonidagi `SKILL.uz.md` faylida.

## Talablar

Ko'p skillar faqat matndan iborat va hech narsa o'rnatmaydi.
Ba'zilari ishlash uchun Node.js, Python yoki ffmpeg talab qiladi, ayrimlari birinchi ishga tushganda katta model yuklab oladi (masalan, `claude-shorts` nutqni tanish modeli uchun ~3 GB).
Blender bo'limidagi skillar uchun Blender (4.x yoki 5.x) o'rnatilgan bo'lishi kerak. Agent Blender'ni fonda (`blender -b --python skript.py`) yoki Blender MCP orqali boshqaradi.
Bunday talablar har bir skillning `SKILL.md` faylida yozilgan.

## Remotion

`remotion-best-practices` skilli bu repoda yo'q, chunki uning manbasida litsenziya ko'rsatilmagan. Uni to'g'ridan-to'g'ri o'rnating:

```
npx skills add remotion-dev/skills -g -a claude-code -y
```

## Muallif

To'plamni **isoqovrozimurod** jamlagan va tartibga solgan.
`animatsiya-qoidalari`, `foydali-reels` va `3d-explainer-reels` skillarining muallifi ham isoqovrozimurod.

Bu repodan foydalansangiz, fork qilsangiz yoki skillarni boshqa joyda tarqatsangiz, manbani ko'rsating:

> animatsiya-skills — jamlagan isoqovrozimurod, https://github.com/isoqovrozimurod/animatsiya-skills

Har bir skill papkasida shu ma'lumot yozilgan `CURATED-BY.md` fayli bor. Skillni ko'chirganda uni va `LICENSE` faylini saqlang.

## Litsenziya

To'plamning o'zi (skillarni tanlash va tartiblash, README, CREDITS, `tools/`) va isoqovrozimurod yozgan skillar MIT litsenziyasi bilan tarqatiladi: [LICENSE](LICENSE).
Boshqa skillar o'z papkasidagi `LICENSE` fayli shartlari bilan tarqatiladi (MIT, Apache-2.0 yoki AGPL-3.0). Batafsil: [CREDITS.md](CREDITS.md).
