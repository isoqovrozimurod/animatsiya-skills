---
name: foydali-reels
description: "The foydali.dev Instagram Reels formula: 3-second hook, chapters, karaoke captions, HUD, motivated transitions, CTA, voice. Read when making a 9:16 Uzbek-language video about AI and technology."
license: MIT
metadata:
  author: isoqovrozimurod
  source: https://github.com/isoqovrozimurod/animatsiya-skills
---

# The foydali.dev Reels formula

This skill holds the rules for making short videos (Reels) for the foydali.dev Instagram blog. It comes from a frame-by-frame analysis of three reference videos:
- **v1**: 2.5D motion graphics, 11 chapters × 4 s (a rule, a risk);
- **v2**: showing phone and app features, 2 chapters;
- **v3**: a 3D cutaway diorama, a "problem → solution" chain.

Read this skill first for every new Reel. Then:
- `animatsiya-qoidalari` (motion rules);
- `hyperframes` (`references/types/vertical.md` and `explainer.md`);
- `3d-explainer-reels` if the video is 3D.

The full analyses and frames are kept on the author's machine and are not part of this repo.

The original Uzbek text of this skill is in `SKILL.uz.md`. Reply in the user's language.

## 1. The blog

- **Profile**: @foydali.dev. Topics: AI, technology, digital. The bio's idea: "Turn knowledge into opportunity!" (Uzbek: "Bilimni imkoniyatga aylantir!")
- **Audience**: Uzbek-speaking young people who use phones and AI. They value practical things: "I can do this on my phone right now".
- **Language**: Uzbek in the Latin script. In on-screen text use U+02BB `ʻ` for `oʻ`, `gʻ` and U+02BC `ʼ` for the glottal stop. Check that the font renders these characters. Address the viewer politely ("siz").
- **Brand**: dark background (around #070B1A), electric blue (#2F6BFF), violet (#7C3AED), cyan accent (#22D3EE). Logo: an "F" in a neon ring. One brand line per video is enough (the handle or an end card). No logo intro.
- **Banned**: copying the reference creators' names, handles, T-shirt text or avatars; made-up statistics, fake follower counts, fake comments. Numbers come only from a real source.

## 2. Three formats: pick one by topic

| Format | When | Length | Based on |
|---|---|---|---|
| **A. "N hidden features"** | Phone, app, AI tool, setting, life hack | 45–70 s | v2 |
| **B. "Rule / risk / myth"** | A rule, a fine, a mistake, busting a myth, statistics | 35–50 s | v1 |
| **C. "Problem → solution chain"** | A process, a system, "how it works", building something | 60–150 s | v3 (3D) |

### A. "N hidden features" (v2)

| Part | Time | What happens |
|---|---|---|
| Hook | 0–4 s | The main object (a phone, an app icon) + a big number "2" + each feature's name pops out as a chip. A question: "Did you know … exists?" (Uzbek: "…borligini bilarmidingiz?") |
| Teaser | 4–13 s | The result of each feature is shown for 3–5 s. You see what it does; how to turn it on is not told yet |
| Chapter card | 2–2.5 s | A big outlined "01" in the background, a pill "FEATURE 1" (Uzbek: "1-FUNKSIYA"), a condensed bold title |
| Demo | 10–15 s | The real screen inside a phone mock-up. Path chips (breadcrumb), tap circles, a toggle switches on |
| Next chapter | … | A different colour world, a different transition |
| Summary | 4–5 s | Kinetic text on a coloured background: the whole benefit in one sentence |
| CTA | 5–8 s | Profile card + "Follow" |

### B. "Rule / risk / myth" (v1)

- 8–11 chapters, ~4 s each, a 2–3 word title in each. The title is two-coloured: white + the chapter colour.
- Order: hook (threat) → evidence (official source) → mechanism → consequence 1 → consequence 2 → an exact number → myth busting → solution → a practical step (real screen) → CTA.
- A segmented progress bar at the top.

### C. "Problem → solution chain" (v3)

- One world; every solution stays in it and the world keeps building up.
- Each link is 6–15 s and uses the same spoken formula:
  - **"But …"** (Uzbek: "Lekin …"): a new problem, the first word coloured;
  - **"That's why …"** (Uzbek: "Shuning uchun …"): the solution;
  - **"This is… [name]"** (Uzbek: "Mana bu… [nomi]"): the solution's name opens with a label.
- At the end, a system diagram (a ring of curved arrows) and a return to the title: "All of this… [the hook's promise]" (Uzbek: "Bularning hammasi…").
- 3D technique: `3d-explainer-reels`.

## 3. The first 3 seconds

- No logo, no greeting, no "today we'll talk about". The main object and a question or promise are there from the very first frame.
- Hook types:
  - a question ("Did you know … exists?");
  - a big promise ("From one pit, a whole farm");
  - a threat ("This mistake will close your account");
  - a number ("2 features", "10 in 30 days").
- The promise is also shown visually: a list of chips, the final result or a number.
- The first frame is never black or empty. It can double as the cover.
- The caption under the hook is fully readable within 1–2 s.

## 4. Retention mechanics

- **Rhythm**: something on screen changes every 0.5–1 s (a word, a chip, a number, the camera). A new idea every 3–8 s.
- **Open loops**: "and the second one…", "But…", "that's only half". Every answer opens a new question.
- **Show where we are**: a chapter tag ("● 01 · NAME"), a progress bar or path chips.
- **No silence**: the narration is continuous, no pause longer than 0.3 s.
- **The ending returns to the start** (callback); the last frame invites a rewatch.
- **A reason to send it**: "Send this to a friend", a useful list and steps worth saving.

## 5. Frame layout (1080×1920)

| Zone | Position | What goes there |
|---|---|---|
| Top safe line | y 0–200 | Nothing important (IG header) |
| Chapter tag and handle | y 200–260 | "● 01 · NAME" on the left, the handle on the right, 22–26 px |
| HUD chips | y 280–420, centred | Counter, status, time |
| Main object | y 420–1150 | Phone, 3D scene, card |
| Captions | y 1150–1350 | 1–2 lines |
| Bottom safe zone | y 1500–1920 | Background only (IG buttons, caption) |
| Right edge | x 960–1080 | No important text (like and comment buttons) |

All text stays inside the 80% title-safe area. Viewfinder corners in the four corners, as in v2, work well for camera or phone topics.

## 6. Captions

Each video uses one of two styles:

| | "Clean" (v2) | "Bold" (v3) |
|---|---|---|
| When | Technology, apps, dark background | 3D scene, bright and colourful background |
| Font | Bold grotesque, 60–72 px | Extra bold (800–900), 64–76 px |
| Background | None | None. 6–8 px black outline + soft shadow |
| Karaoke | Upcoming word grey (40%), spoken word white | All white, the word being spoken orange or the brand colour |
| Keyword | In the chapter colour (cyan, yellow) | — |

Rules:
- Chunks of 1–3 words, at most 2 lines, 20–26 characters per line.
- Word timings come from the voice (TTS timings or STT). Never use guessed timings.
- A keyword is a number, a name, an action verb or a negation ("no", "won't open"). At most one per chunk.
- Captions never cover the object. If the object moves down, the captions move up.

## 7. Graphic components

Each one is built as a separate, reusable block in HyperFrames.

| Component | Look | Animation |
|---|---|---|
| **HUD chip** | Small label + big value + icon, rounded rectangle | Pop-in 0.25 s; the value counts; the colour changes with the state |
| **Status chip** | "✕ Won't open" red, "✓ Turned on" green | Lands like a stamp (scale 1.15→1, 0.2 s) |
| **Time chip** | Dark pill + icon: "⏩ 28 days later", "☀ Next day" | Fade + 8 px drop |
| **Callout** | Pill in capitals + thin line + bright dot on the object | Dot → line draws → pill opens; it moves with the object |
| **Path chips** | "Settings → Camera → …" | Each tap adds a new chip from the right; the active one is dark |
| **Tap circle** | White semi-transparent circle | 0.9→1.0 press, then a ring spreads out |
| **Feature chips** | Icon + name | Staggered around the object, 80 ms |
| **Chapter card** | Huge outlined number + pill + condensed bold title | The title sharpens from blur, or under a magnifier |
| **Summary stack** | Coloured background, big condensed letters | Lines push up, the old ones dim, the last one is the largest |
| **Phone mock-up** | A real screen recording inside | Enters with a 3D tilt, settles with a spring; zooms where needed |
| **Dimension lines** | "30 cm" technical drawing | The line draws, the number appears |
| **Profile CTA** | Avatar, @foydali.dev, Follow button | Morphs into a card → elements in sequence → Follow → Following + ring |

Colours carry meaning: red = danger or cost, green = benefit or free, blue = water or information, orange = heat or warning, grey = time.

## 8. Transitions: the topic is the cause

Use 3–5 kinds of transition in one video. The same transition never comes twice in a row. No empty frame longer than 0.1 s.

| Topic | Transition |
|---|---|
| Camera, photo | Fly into the lens, the aperture closes and opens |
| Sound, vibration, music | A flat line turns into a waveform |
| Screen, app | iOS push (the new screen comes from the right), the phone fills the frame |
| Signal, pulse, button | A circle grows from the object's centre and brings the next scene's colour |
| Data, code, AI | Scanner line, CRT lines, pixel dissolve |
| Money | A coin spins and the next scene opens from the coin |
| Time | Clock-hand wipe, day → night light |
| Notification, card | The card separates and morphs into the next scene's card |
| 3D world | Continuous camera move (no cuts), flying inside, rising up |

## 9. Voice

- **Narrator**: NeuronAI Uzbek voices. Before generating, state the price and ask for permission: 0.3 UZS per character, 60 s ≈ 900–1100 characters.
- **Pace**: 140–170 words per 60 s. Short sentences, one idea per sentence.
- **Loudness**: final mix −14 LUFS, true peak ≤ −1 dBTP.
- **Background music** 18–22 dB below the voice, continuous for the whole video. Fade out over 1–2 s at the end.
- **SFX** (+3…6 dB over the voice, louder than the music):
  - whoosh on transitions;
  - pop on chips;
  - tick on counters;
  - thud on stamps;
  - click on taps;
  - "ding" on the CTA.
- Alternate 2–3 variants of the same SFX.

## 10. Workflow

1. **Topic and format** (A, B or C). The promise in one sentence: "What will the viewer know or be able to do at the end?"
2. **Script** in Uzbek, part by part: for each part the voice text, what is on screen, the keyword, the transition. Check the hook and the ending separately.
3. **Brief**: the 6-tag template from `animatsiya-qoidalari`, with the banned list.
4. **Evidence material**: real screen recordings (ask the user or record them together), real numbers and sources.
5. **Voice**: generated in NeuronAI with permission → word timings.
6. **Build**: HyperFrames, 1080×1920, 30 fps. Each chapter is its own composition. Components take variables.
7. **Check**: `check`, a snapshot of every chapter and every transition, a pass with the sound off.
8. **Render** → measure loudness → cover frame.
9. **Post text**: the hook in the first line, the benefit in 3–5 lines, ending with a question. Ask people to save or send it. 3–5 topical hashtags.

## 11. Ready checklist

- [ ] 0–3 s: object + question or promise; no logo intro
- [ ] A change every 0.5–1 s; no "dead" frame longer than 1 s
- [ ] 3–5 kinds of transition, all motivated by the topic
- [ ] Captions word by word, timings match the voice, keywords coloured
- [ ] All text in the safe zone; IG buttons cover nothing
- [ ] Numbers are real and sourced; no fake UI data
- [ ] The ending returns to the start; CTA @foydali.dev
- [ ] −14 LUFS, TP ≤ −1 dBTP; continuous background music; SFX on actions
- [ ] Understandable with the sound off
- [ ] No brand or name of the reference creators anywhere
