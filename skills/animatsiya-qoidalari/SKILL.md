---
name: animatsiya-qoidalari
description: "Anti-generic animation rules: motion thesis, easing, timing, title entrances, scene transitions, seek(t) video, 6-tag brief. Read for any animation, motion graphics, video or web design work."
license: MIT
metadata:
  author: isoqovrozimurod
  source: https://github.com/isoqovrozimurod/animatsiya-skills
---

# Animation rules

This skill is the "style guide" that sits above the other animation skills. For any animation, motion graphics, video or web design work, read these rules first, then call the technical skill you need (table at the end).

Reply in the user's language. (The original Uzbek text of this skill is in `SKILL.uz.md`.)

## 1. What looks "made by AI" (banned)

1. Every section enters with the same **fade + slide up from below**.
2. The same `ease` and 0.5 s everywhere.
3. The same stagger (`i * 0.1`): a metronome, not a wave.
4. Breathing, floating and pulsing loops on headings and UI.
5. A heading keeps sliding or growing after it has landed.
6. Only `opacity` is animated, or `linear` easing is used for spatial motion.
7. No secondary or background layers: the scene is "flat".
8. No focal point: 10 small effects and not one of them is memorable.
9. Hover-lift on every card, the same entrance in every scene.

Extra bans in motion graphics: particle bursts, glow, lens flare, camera shake, RGB split, crossfades, generic gradient backgrounds, bouncy easing everywhere, "dead" holds longer than 1 s.

## 2. Before code: the motion thesis

Before writing code, write 4 lines:
- **Focal moment**: one authored sequence that the whole piece leads to.
- **Continuity**: what turns into what.
- **Feedback**: how the piece answers the user's action.
- **Budget**: what does not move at all.

Assign roles: **Lead** (travels furthest, moves first) → **Support** (shorter) → **Decoration** (fade only) → **Static** (does not move). Two leads means the hierarchy is wrong.

Frequency gate: something used 100+ times a day gets no animation, or a very short one. "Delight" belongs where things happen rarely (onboarding, success).

## 3. Motion language (one piece = one language)

| Property | Pick one |
|---|---|
| Easing family | one curve for ~90% of moves (at most 2: enter + exit) |
| Base time unit | e.g. 0.4 s; everything else is a multiple of it |
| Transition family | e.g. only match-cut + morph |
| Stagger rhythm | e.g. 60 ms, uneven (decreasing) |
| Intensity budget | travel ≤ 24px, scale 0.96→1, overshoot ≤ 2% |
| Silence | ≥ 0.3 s of stillness after every hit |

Pick one character and do not mix them:

| Character | Duration | Curve | Overshoot |
|---|---|---|---|
| Premium | 350–600 ms | `cubic-bezier(0.4,0,0.2,1)` | 0% |
| Corporate | 200–400 ms | `cubic-bezier(0.2,0,0,1)` | 0–3% |
| Playful | 150–300 ms | `cubic-bezier(0.34,1.56,0.64,1)` | 10–20% |
| Energetic | 100–250 ms | expo-out | 15–30% |

## 4. Easing by role

| Role | Easing |
|---|---|
| Enter | long-tail ease-out: `cubic-bezier(0.16,1,0.3,1)`, GSAP `expo.out` / `power4.out` |
| On-screen move, camera | `cubic-bezier(0.77,0,0.175,1)`, `power2.inOut` |
| Exit | accelerating `power3.in` |
| Drawer | `cubic-bezier(0.32,0.72,0,1)` |
| Spring | damping 0.7–0.85 premium, 0.4–0.6 playful; opacity and colour never bounce |
| `linear` | only rotation, progress, constant speed |

Never use ease-in for an entrance in UI.

## 5. Timing

| Element | Duration |
|---|---|
| Press, hover | 100–160 ms |
| Tooltip | 125–200 ms |
| Dropdown | 150–250 ms |
| Modal, drawer, page | 300–500 ms |
| Focal entrance | 500–800 ms |

- Exits are 40–50% shorter than entrances: "arrive slowly, leave cleanly".
- Overlap: the next element starts when the previous one is 30–50% done.
- Stagger: ~1 frame per letter, 60–120 ms per word, 30–80 ms per list item; total ≤ 300 ms (UI), ≤ 600 ms (hero).
- At most 1/3 of the elements move at the same time.

## 6. Title entrances (different in every piece)

- word by word `blur(6px)→0` + opacity, no travel;
- word by word from light grey to full colour;
- the whole line `blur(8px)→0`;
- mask reveal: `overflow:hidden` + `translateY(110%)→0` (most premium: line by line);
- one word spins through variants like a slot machine and stops;
- variable font: animate `wght`/`wdth`.

Once the title lands it **stays still**. Motion moves on to the next element, the camera or the background. Only words that carry meaning move.

## 7. Transitions have a cause

Something on screen "causes" the next scene. Mix 3–5 kinds:
zoom through a button · an object becomes the world · shape morph · carrying a result into the next scene · colour flow · whip · iris from the clicked point (`clip-path: circle()`) · dip cut · blur swap.

**Premium = one object changes shape** (a button into a player, bars into a line, a card into a window). A faint "ghost" of the starting state remains. A crossfade from picture to picture always looks cheap. In charts the values do not change; the line is drawn, it does not just appear.

## 8. Layers and material

- Three layers: **primary** + **secondary** (the shadow arrives late) + **ambient** (background life, but not on the heading).
- Disney: anticipation (squash to 0.97), squash & stretch, follow-through, arced paths.
- Not from `scale(0)`: use `scale(0.95)` + opacity. A popover grows from its trigger (`transform-origin`).
- Beyond transform/opacity: `filter: blur()` (≤ 20px), `clip-path`, `mask`, `backdrop-filter`, gradients with `@property`, SVG drawing, morphs, SplitText, View Transitions, scroll-driven `animation-timeline`, shaders.

## 9. Text beats: reveal → hold → exit

Every text beat has three states. During the hold one small thing stays alive (progress, cursor, a sweep of light), otherwise the frame is "dead".

Motion carries meaning: rising = optimism · falling = weight · blur→focus = discovery · wipe = proof · type-on = process · widening tracking = luxury · collision = emphasis.

## 10. HTML for video (the seek(t) contract)

- **One clock**: `window.seek(t)` draws exactly the same frame for any time.
- No `setTimeout`, self-running CSS animation, unseeded `Math.random` or `Date.now()`.
- Fonts load before the first `seek(0)`.
- For a loop: the last frame equals the first, pixel for pixel.
- Springs use a closed-form formula; when the target changes, springs are summed.
- Rhythm: 120 BPM = a 500 ms beat; key frames land on the beat. Without music: one main event every 500–800 ms.
- Energy: low start → build → peak → calm ending. One "wow" moment per piece.
- Before rendering, grab one frame per beat; a frame difference 3× larger than its neighbours = a jump bug.

## 11. Video brief: the 6-tag template

When a new video is requested, first write this brief for yourself:

1. `<inputs>`: what you need from the user (brand, images, music BPM, colours).
2. `<direction>`: one named idea; each scene is built from the previous one; one typeface, ≤ 3 colours, one camera language; **a banned list, item by item**.
3. `<structure>`: the beat grid; something happens on every beat; the first bar is the hook, the last bar is the strongest moment.
4. `<build>`: technique (seek(t), springs, motion blur, music analysis, −14 LUFS).
5. `<gotchas>`: known traps (no `will-change` on text that scales up; in a loop the cursor state must match too).
6. `<start>`: concept + beat-by-beat storyboard first, then build and render the MP4.

## 12. Voice (narration)

- Any TTS service or local model: WAV, 48 kHz.
- Loudness: −16…−14 LUFS for social media, true peak ≤ −1 dBTP.
- If the recording is quiet: highpass 70 Hz → compressor → gain → limiter (plain gain clips).
- The stressed word in the voice lands on the animation's landing frame.
- Before any paid generation, state the price and ask for permission. Clone a voice only with its owner's consent.

## 13. Quality floor

- `prefers-reduced-motion`: less and softer (no travel, opacity stays), not zero.
- Hover only inside `@media (hover:hover) and (pointer:fine)`.
- For things that fire often use transitions, not keyframes (they can be interrupted and redirected).
- Only `transform/opacity/clip-path/filter`; never `width/height/top/left`.
- ≤ 3 flashes per second. Understandable with the sound off. Safe zones in 9:16.
- Check: slow playback (2–5×), frame-by-frame screenshots.

## 14. Which skill when

| Task | Skill |
|---|---|
| UI animation, feel | `animate`, `emil-design-eng`, `choreograph`, `review-animations`, `improve-animations` |
| Design direction | `impeccable`, `frontend-design`, `design-taste-frontend` |
| Timeline, scroll, SVG, text | `gsap-core`, `gsap-timeline`, `gsap-scrolltrigger`, `gsap-plugins` |
| Modern CSS | `modern-web-guidance` |
| 3D, shaders | `threejs-*` |
| HTML → MP4 video | `hyperframes` (+ `hyperframes-cli`, `hyperframes-registry`, `media-use`) |
| React video | `remotion-video`, `cinetic`, `product-film` |
| Motion language, composition | `motion-art-direction`, `animation-principles`, `shot-composition`, `motion-graphics-direction` |
| Text animation | `kinetic-typography`, `title-kinetic-typography`, `title-sequence-3d` |
| Logo, chart, explainer | `logo-animation`, `animated-chart`, `vox-explainer`, `milestone-reveal` |
| Lottie, Manim | `text-to-lottie`, `lottie-bodymovin`, `manim-composer` |
| Generative art | `algorithmic-art`, `generative-film`, `p5-paint-animation` |
| Writing a brief | `motion-brief-writer`, `motion-prompt-writer`, `brand-intake` |
| Reels, shorts, editing | `ghost-editor`, `claude-shorts`, `shorts`, `ffmpeg`, `video-edit` |
| Characters | `svg-character-animation`, `character-rigging`, `pose-library-design` |

Tool choice chain: CSS transition → `@starting-style` → CSS keyframes → WAAPI → GSAP → Motion (React) → Three.js → HyperFrames / Remotion (MP4) → p5.js.
