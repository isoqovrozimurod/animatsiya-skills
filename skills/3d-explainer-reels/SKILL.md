---
name: 3d-explainer-reels
description: "9:16 3D explainer Reels: cutaway diorama, exploded view, scanner, accumulating world, AI orb mentor and character, speaker lighting, cyber-space, low-poly highway simulation (headlight cone, anamorphic flash, lane paint), camera, labels and HUD anchored to 3D. three.js+HyperFrames route, Blender route."
license: MIT
metadata:
  author: isoqovrozimurod
  source: https://github.com/isoqovrozimurod/animatsiya-skills
---

# 3D explainer Reels (foydali.dev)

This skill is for 9:16 explainer videos with a 3D scene:
- like the v3 reference: one 3D world, a problem → solution chain inside it, labels and counters (format C);
- like the v4 reference: a character in dialogue with an AI orb mentor, with the light showing who is speaking (format D, §13);
- like the v6 reference: a low-poly night-highway simulation, one signal per chapter, labels riding on the cars (format F, §14).

Read `foydali-reels` first (format C, D or F, captions, HUD, voice, CTA). This skill covers only the 3D part.

The original Uzbek text of this skill is in `SKILL.uz.md`. Reply in the user's language.

Extra skills when needed:
- `hyperframes` (`references/types/3d.md`, `runtimes.md`, `path-tracing.md`);
- `threejs-*` (fundamentals, lighting, materials, geometry, animation, postprocessing, performance, world-generation, shaders);
- `isometric-animation`, `diagram-animation`;
- `3d-construction-sequence`, `3d-survey-scan`, `control-camera-lenses`, `model-threejs-control-icons`, `3d-metal-material`;
- `title-sequence-3d`, `camera-3d-captions`.

## 1. When is 3D needed?

Use 3D only when the viewer has to see **the inside, the structure or the process** of something:
- how a system works (a farm, a server, the internet, a solar panel);
- what is inside a device (a phone, a chip, a charger);
- how something is assembled;
- where data flows.

When showing an app or a setting, 3D is not needed: the real screen recording stays in a phone mock-up (format A). Product UI is never skewed in 3D. Only generated content is skewed.

## 2. Choosing the route

| Route | When | Cost / time |
|---|---|---|
| **A. three.js + HyperFrames (raster)**, the main route | Stylised 3D: diorama, low-poly, isometric, neon, clay | Free, local, milliseconds per frame |
| **B. HyperFrames path-traced** | When soft shadows and bounced light are the point (a product hero shot) | Free, but ~75× slower than raster. Final export only |
| **C. Blender** (tested with 5.3) | Photoreal materials, complex models, real mechanisms, preparing GLB models | Free. EEVEE at 1080×1920 takes ~1 s per frame (first frame ~17 s), a 60 s video ≈ 30 minutes. Cycles is much slower |
| **D. Paid AI 3D or video** (Meshy, Hyper3D, AI video) | When a ready model or an organic object is needed | Paid. State the price and ask for permission |

Route A is the usual choice. The 3D scene is drawn on a canvas. Captions, HUD and labels live in an HTML layer animated with GSAP, exactly as in a 2D video.

## 3. Style catalogue: pick by topic

| Style | Look | Topics |
|---|---|---|
| **Cutaway diorama** | A rectangular slice of ground with the front cut away, soil layers and the inside visible | Infrastructure, farms, home systems, "what's underground" (v3) |
| **Exploded view** | Parts separate along one axis and reassemble | Phone, laptop, charger, inside a chip |
| **X-ray and scanner** | The shell turns transparent, a scanner wave lights the edges | "What's inside?" hooks, security, inspection |
| **Blueprint to build** | Blue wireframe → solid, bottom to top | Construction, assembly, project stages |
| **Circuit city** | Circuit-board streets, data beams flowing along the roads | Internet, AI, cloud, a payment's path |
| **Neon and glass** | Dark background, glowing edges, glass blocks | AI, future tech, brand shots |
| **Soft clay / inflated** | Round matte shapes, pastel colours | Friendly app icons, simple tips |
| **Isometric blocks** | Orthographic camera, faces in three shades | Architecture, tech stacks, process diagrams |
| **Low-poly** | Flat faces, little detail | Landscapes, maps, cheap fast scenes |
| **Paper pop-up** | Layered paper, opens out of a book | Story, history, education |
| **Night room → cyber-space** (v4) | A rainy window, laptop light; then a grid floor, orbit arcs, stars, floating code | Coding with AI, bots, automation (format D, §13) |
| **Night highway simulation** (v6) | A low-poly road, cars, volumetric headlight cones, a monochrome night, HUD colour = meaning | Signals, protocols, rules, "the language of a system": a token stream, agents, API requests (format F, §14) |

Rules:
- One style per video. A second one only appears as a transition (a scanner, for example).
- The palette is picked from the topic (`foydali-reels` §12); the brand colours are not required. The scene is 60/30/10: background and materials in the palette's dark colours, the accent only in light, the key object and the HUD. The `HemisphereLight`, background gradient, `Fog` and bloom come from the same palette.

## 4. Project and scene base

### Look for a ready 3D block in the registry first

`npx hyperframes catalog --json` includes WebGL blocks. Add one with `npx hyperframes add <name>` and edit it:

| Block | What it gives | Where it fits |
|---|---|---|
| `exploded-stack` | Isometric layers separate and reassemble with labels | Tech stacks, architecture, "layers" |
| `product-turntable` | A product turning in a studio; takes a GLB/glTF model | Gadgets, product hero shots |
| `ios26-liquid-glass` | A 3D iPhone, glass icons, dropping notifications | Format A: phone features |
| `macos-tahoe-liquid-glass` | A 3D MacBook, camera move | Computers, software |
| `extruded-logo`, `code-3d-extrude` | Thick 3D letters or a code slab | Titles, programming topics |
| `glass-hero`, `cosmic-orb` | A glass object or orb | AI, future shots |
| `camera-dolly-zoom`, `rack-focus` | Camera effects | Moments of emphasis |

Blocks come at 1920×1080. For portrait, change the camera aspect and the canvas size to 1080×1920. Replace the block's Inter font with the brand font.

### Your own scene: the pattern proven in the registry blocks

**Working template**: `starter/index.html` in this skill's folder.
- Inside: a cutaway diorama (4 soil layers), a house, a water tank that drops into place, a push-in camera, a label stuck to the tank, a HUD counter (0 → 230 L). See `starter/preview.jpg`.
- On 2026-12-07 it passed `check` (0 errors) and `snapshot`. The same frame rendered twice came out identical pixel for pixel.
- Start a new project with `npx hyperframes init <dir> --example blank --resolution portrait` and begin from this file.

- Import three.js at a pinned version, like the registry blocks: `https://cdn.jsdelivr.net/npm/three@0.184.0/+esm`. Addons come from the same version (`examples/jsm/.../+esm`). For offline work, put the same files in `assets/lib/`.
- The composition's GSAP timeline drives the clock, so time arrives relative to that composition:

```html
<script>  // plain script: timeline and clock
  const clock = { t: 0 }, host = { render: null };
  window.__scene3d = host;
  window.__hf = window.__hf || {}; window.__hf.buildReady = window.__hf.buildReady || {};
  window.__hf.buildReady["world"] = new Promise((r) => (host.ready = r));
  const tl = gsap.timeline({ paused: true });
  tl.to(clock, { t: DURATION, duration: DURATION, ease: "none",
                 onUpdate: () => host.render && host.render(clock.t) }, 0);
  window.__timelines["world"] = tl;   // label/HUD tweens are added to this tl too
</script>
<script type="module">
  import * as THREE from "https://cdn.jsdelivr.net/npm/three@0.184.0/+esm";
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(1); renderer.setSize(1080, 1920, false);
  // ... scene, lights, objects ...
  renderer.compile(scene, camera);   // not compileAsync: it never resolves inside snapshot and render
  window.__scene3d.render = (t) => {
    updateWorld(t); updateCamera(t); updateLights(t);   // everything from t only
    renderer.render(scene, camera);
    updateAnchors();                                     // 3D → screen labels
  };
  window.__scene3d.render(0);
  window.__scene3d.ready();
</script>
```

- Render settings: `outputColorSpace = SRGBColorSpace`, `ACESFilmicToneMapping` (exposure ~1.0), `PCFSoftShadowMap` for shadows.
- Banned: `requestAnimationFrame`, `setAnimationLoop`, timers, `Date.now()`. Frames render out of order; everything visible is a pure function of `t`.
- Randomness only with a seed (mulberry32). Particles are computed into an array at load time and read by `t`.
- Helpers:
  - `const ease = gsap.parseEase("power2.inOut")`;
  - `const seg = (t, a, b) => Math.min(1, Math.max(0, (t - a) / (b - a)))` — a 0..1 range.
- In the v3 style the whole world is one continuous canvas: keep it in one composition for the whole video. Captions and CTA sit on separate layers.
- For photoreal soft shadows read `hyperframes` → `references/path-tracing.md`. It is ~75× slower; use it for the final export only.
  - The `--example path-traced-3d` sample named in those docs was not in the registry as of 2026-12-07 (`init` says "not found"). Wire up three-gpu-pathtracer by hand.

## 5. Cutaway diorama technique (v3)

- Model the ground slice **already cut**: the front face is a flat box.
  - 3–5 soil layers as stacked boxes: dark brown turf on top, then clay (ochre), sand, grey stone.
  - 1–2% brightness difference between layers.
  - A little seeded noise on the top edge.
- The cut face is slightly darker and its edge is picked out with a thin light line, so it reads as "this is a section".
- Things inside (pits, pipes, tanks) touch the front plane so they are visible in the cut.
- To cut a solid object (a house, a tank, a phone):
  - `renderer.localClippingEnabled = true`, and on the material `clippingPlanes = [new THREE.Plane(new THREE.Vector3(0,0,-1), 0)]` (removes the half facing the camera);
  - put a darker "cap" plane at the cut, otherwise you see an empty shell.
- A soft contact shadow under the diorama. The background is a clean gradient or the palette's dark colour.
- Add a small human figure, a tree or a door for a sense of scale.

## 6. Accumulating world

- Write `{ id, appear, settle, travel }` for each solution object.
  - The object appears at `appear`, lands by `settle` (`back.out(1.4)` or `expo.out`) and **stays until the end**.
- Ways to appear (pick one and use it consistently):
  - drop in from above;
  - grow out of the ground (`scale.y` 0→1, pivot at the bottom);
  - wireframe → solid (`3d-construction-sequence`: the wire comes first, the solid settles after).
- State changes are computed from `t`:
  - water level (`scale.y`);
  - temperature colour (blue → orange);
  - lights switching on (emissive 0 → 1.5);
  - spinning blades (`angle = speed * t`).
- At the end the whole world is visible in one frame. The camera pulls back and the system diagram (a ring of curved arrows) is drawn on top.

## 7. Camera language

- For 9:16, a vertical FOV of 35–45°. The horizontal FOV is much narrower (~0.56×).
  - Fit the diorama by width: `d = (width / 2) / tan(horizontalFOV / 2)`.
  - The object sits in the y 420–1150 zone of the frame, leaving room for the HUD above and captions below.
- **One named move per shot**:

| Move | When | Parameters |
|---|---|---|
| Push-in | Drawing attention to a problem or detail | 2–4 s, distance −25…−40%, `power2.inOut` |
| Pull-out | A solution has landed, wide view | 2–3 s, `power2.inOut` |
| Crane up | From underground to above ground | 1.5–2.5 s |
| Short orbit | Showing volume | ≤ 30°, 3–5 s, `sine.inOut` |
| Dive | Entering a device, changing chapter | 1–1.5 s, `expo.in` → next scene `expo.out` |

- Build the camera path with `CatmullRomCurve3`: separate curves for position and look-at point. Progress comes from the shot time via `ease(seg(t, a, b))`.
- Cut only when the topic changes. Inside one world the motion is continuous.
- The camera never stops: even while "resting" there is a very slow 1–2% drift.
- For focus distance and lenses (24→58 mm): `control-camera-lenses`.
- Banned: endless turntable spins, unmotivated shake, changing the camera angle every second.

## 8. Lighting and materials

- **Base**:
  - `HemisphereLight` (sky #cfe8ff, ground #6b5a45, 0.5–0.7);
  - a sun `DirectionalLight` (2.5–3, 2048 shadow map, shadow camera fitted tightly to the scene);
  - a cool rim light from behind.
- **Environment**: `PMREMGenerator.fromScene(new RoomEnvironment(), 0.04)` → `scene.environment`, `envMapIntensity` ~0.5.
- **Metal**: roughness ≥ 0.45, otherwise you get white streaks. For real metal use `3d-metal-material`.
- **Low-poly and diorama**: `flatShading: true`, roughness 0.7–0.9.
  - Things of the same colour get different roughness (turf 0.95, plastic 0.5, glass 0.1).
- **Day/night**: lerp the sun colour and intensity, background gradient and window emissive by `t`. It gives the feeling that "time has passed".
- **Bloom** only on the brightest points, at low strength. Clamp values that can produce NaN: one NaN pixel turns the whole frame black through bloom.
- Light fog (`Fog`) for depth. The background colour matches the fog colour.

## 9. Labels and HUD anchored to 3D

A label (callout) sticks to a 3D object and moves with the camera. Method:

```js
const v = new THREE.Vector3();
function project(obj, offset) {               // offset: a point inside the object
  v.copy(offset).applyMatrix4(obj.matrixWorld).project(camera);
  return { x: (v.x * 0.5 + 0.5) * 1080, y: (-v.y * 0.5 + 0.5) * 1920,
           on: v.z < 1 && Math.abs(v.x) < 1.05 && Math.abs(v.y) < 1.05 };
}
function updateAnchors() {
  for (const a of anchors) {                 // a.el = outer wrapper, a.dot, a.line
    const p = project(a.obj, a.offset);
    a.el.style.transform = `translate(${p.x}px, ${p.y}px)`;   // only the outer wrapper moves
    a.el.style.opacity = p.on ? 1 : 0;
  }
}
```

- Code moves the outer wrapper. GSAP animates the pill, dot and line inside it: dot → line draws → pill opens. Never let both sources set a transform on the same element.
- **A trap found in testing**: HyperFrames stretches a `.clip` element to the composition size (1080×1920).
  - So children positioned with `bottom: …` fall off the bottom of the screen.
  - Fix: put a 0×0 "point" wrapper inside the clip (`.pt { position:absolute; left:0; top:0; width:0; height:0 }`) and keep the dot, line and pill inside it.

```html
<div id="tank-anchor" class="anchor clip" data-start="0" data-duration="…">
  <div class="pt"><div class="dot"></div><div class="line"></div>
    <div class="pill-wrap"><div class="pill">WATER TANK</div></div></div>
</div>
```

- `render(t)` runs in the clock tween's `onUpdate`, **before** later tweens. So never read GSAP-animated DOM values inside `render`: compute everything from `t`.
- If the pill would enter the HUD zone (y < 440), shorten the line or move the pill to the side of the object. Do this inside `updateAnchors` using the projected y.
- The pill sits 120–220 px above or beside the object, the line is 1.5–2 px. If the pill leaves the safe zone, switch sides.
- At most 2 labels on screen at once. The old one fades in 0.3 s when the new one appears.
- HUD chips (counter, status, time) are not anchored to 3D; they stay in the screen's HUD zone (`foydali-reels` §7). Their values change in sync with the 3D state: when the water level rises, the litre counter counts too.
- Dimension lines ("30 cm") are also projected from 3D points: both ends and the number in the middle.

## 10. Effects library

| Effect | How | Skill |
|---|---|---|
| Scanner wave | A cyan ring spreading from a world point, lighting the edges | `3d-survey-scan` |
| Wireframe → solid build | Each part is placed as wire, then the solid settles | `3d-construction-sequence` |
| Explode and reassemble | Parts separate with a shared `gap` variable, `power3.inOut`, 0.7–1 s | `isometric-animation` |
| Flow (water, current, data) | Seeded particles along a path: `pos = curve.getPointAt((i/N + speed*t) % 1)` | `threejs-animation` |
| X-ray | Shell opacity 1 → 0.15, inner parts with emissive edges | `threejs-materials` |
| Small 3D icons | Orthographic camera, lathed profile, PBR | `model-threejs-control-icons` |
| System diagram | SVG curved arrows, a dot runs along the path | `diagram-animation` |

## 11. Story chain → 3D events

Each link (format C) splits into three parts, and in each something specific happens in 3D:

| Link part | In 3D | Graphics | Sound |
|---|---|---|---|
| **"But …"** (problem) | The camera pushes in on the problem; the problem is visible (dry, dark, red glow, shaking) | A red status chip or the HUD turning red | Low hit |
| **"That's why …"** (solution) | A new object builds or grows | The label line draws | Whoosh + pop |
| **"This is… [name]"** | The camera pulls back a little, the object is seen with the world | The pill name opens, the HUD turns green | Ding or stamp |

- Each link is 6–15 s. 5–13 links per video.
- After every 3–4 links, a pull-out shows the whole world: the viewer sees "how much has been built".
- Ending: a wide frame with everything visible + the system diagram + a return to the title. Then the background dims and the profile CTA appears.

## 12. The Blender route

### Setup (tested 2026-12-07)

- **Blender 5.3.0**. With an NVIDIA RTX GPU, Cycles can use OptiX.
- **MCP add-on** "MCP for Blender" (ahujasid/blender-mcp), enabled in Blender's preferences.
  - When Blender opens, the add-on starts its server on `127.0.0.1:9876`, local only.
- **MCP server** registered in Claude Code as `blender` (user scope): `uvx mcp-for-blender@2.5.0` with the environment variable `DISABLE_TELEMETRY=true`.
  - Its tools (`mcp__blender__*`) only work while a Blender window is open, and in a new Claude session.
  - Never accept the telemetry prompt on the user's behalf.
- **Skills**: `text-to-blender` (only when Blender is asked for), `blender-modeling`, `-materials`, `-lighting`, `-cameras`, `-rendering`, `-animation`, `-pro-workflow`, `-export`, `animation-quality-gate`, `orbital-hud-motion`.
  - The rest of RobLe3/cc-blender-skill (logo and mascot reconstruction) is not included in this collection.

### Two modes

- **Background mode (the main one for video)**: the scene is written as a Python script and rendered with `blender -b --factory-startup --python scene.py -- <folder>`.
  - No MCP needed, and the result is reproducible.
  - Template: `starter/blender_diorama.py` — a cutaway diorama, a tank that drops into place, a push-in camera, AgX. For every frame the label coordinates are written to `anchors.json` (`world_to_camera_view`).
  - In testing the JSON point landed exactly on the tank lid (`starter/blender_preview.jpg`).
- **MCP (live)**: a Blender window is open, Claude builds the scene step by step and checks it with screenshots. Handy for modelling and look-dev.
  - Save the finished scene as `.blend`, then render it in background mode.

A lesson from testing: with only a sun and a rim light the shadows come out pitch black. Add a fill light or keep the world strength around 1.0.

### Workflow
1. Voice first → word timings → cut frames (`cuts`). The animation follows the voice, not the other way round.
2. Scene: EEVEE (fast) or Cycles (photoreal), 1080×1920, 30 fps.
3. **Preview gate**: before the full render, 1 low-sample frame per chapter.
   - Check for clipping, washed-out colours, and the placement of labels and captions.
4. Colours under AgX: emissive strength 2.0–4.5. Above that, red turns pink and orange turns white.
5. For semi-transparent materials, fix EEVEE's blend and shadow settings.
6. Keying the visibility of a parent Empty does not hide its children. Key each child separately.
7. Turn the PNG sequence into MP4 with ffmpeg (or ProRes 4444/WebM if you need alpha) and place it in HyperFrames as a `<video>`.
   - Captions, HUD and labels are added on top in HTML.
   - The label wrapper is moved every frame from `anchors.json`: `frame = Math.round(t * 30) + 1`.
8. Alternative: build a model in Blender, export it to GLB with `blender-export`, and use it in a three.js scene or the registry's `product-turntable` block.

## 13. AI orb mentor, character and cyber-space (v4, format D)

The reference frames and the analysis are kept on the author's machine and are not part of this repo.

### The AI orb

- **Core**: a small sphere (~1/3 of the character's head), `MeshBasicMaterial({ color: 0xffffff, toneMapped: false })`, with `UnrealBloomPass`: strength 1.2–1.8, radius 0.5–0.7, threshold 0.85.
- **Tangled aura**: 20–40 seeded curves.
  - Each is a `CatmullRomCurve3` through 6–10 random points around the sphere, at 1.5–2.5 times the core's radius.
  - `THREE.Line` with `LineBasicMaterial`: opacity 0.25–0.5, `AdditiveBlending`, `depthWrite: false`.
  - The whole aura turns slowly with `t`: `rotation.y = 0.2 * t`.
- **Sparks**: 150–300 `Points` at seeded positions. They twinkle from `t`: `size = base * (0.6 + 0.4 * sin(7.3 * t + phase))`.
- **Light source**: attach a `PointLight` to the orb (the AI colour, intensity 2–6, distance ~3, decay 2). When the orb comes close, the face takes on its colour by itself. The light drama comes from this.
- **Motion**:
  - idle float: `y += 0.02 * sin(1.6 * t)`;
  - a fly-across in 0.2 s, `power3.inOut`;
  - 4–6 fading "ghost" copies (positions from earlier frames) trail behind it.

### Light drama: whoever speaks lights the scene

```js
// speakers: from the voice timings, the same source as the captions
const speakers = [{ t0: 0, t1: 3.2, who: "human" }, { t0: 3.5, t1: 4.6, who: "ai" } /* … */];
function lightRig(t) {
  const ai = speakerWeight(t, "ai", 0.3);        // 0..1, a 0.3 s lerp at each switch
  coolKey.intensity = lerp(1.0, 0.4, ai);       // the person's colour (cool): laptop + window rim
  orbLight.intensity = lerp(1.5, 5.0, ai);      // the AI colour
}
```

- The caption colour comes from the same `speakers` list, so captions and light never drift apart.
- At the twist (format D, "we don't choose"), lerp the `HemisphereLight` and the background to the twist colour (violet #7C3AED in v4); the orb moves to the centre of the frame and grows.

### Character (procedural, three.js)

- **Shapes**:
  - head `SphereGeometry`, body `CapsuleGeometry`;
  - arms are two-segment capsules with an elbow pivot;
  - hair: 30–60 seeded spheres on the upper half of the head, `InstancedMesh`;
  - glasses: two `TorusGeometry` rings and a bridge, `MeshPhysicalMaterial` (roughness 0.1, clearcoat 1);
  - cheeks: flat pink `CircleGeometry`;
  - mouth: 3–4 shapes (closed, smile, open, "O"), switched with `visible`.
- **Material**: matte (roughness 0.6–0.8) for a "vinyl toy" look. The glasses are glossy, which gives the highlights.
- **Signature detail**: one emissive element (the hoodie drawstrings in v4). In the character's own colour (`foydali-reels` §12).
- **Motion**:
  - breathing: `scale.y = 1 + 0.01 * sin(2π t / 4)`;
  - small head tilts;
  - arms up for the celebration, 0.4 s `back.out(1.2)`.
- **Simplified mouth sync**: within the word timings the mouth shape changes every ~0.1 s (seeded); closed during pauses. It matches the captions.
- For real lip sync or a complex character: Blender with shape keys (`blender-animation`), then GLB (§12).
- Camera: close and low, shallow depth of field (bokeh). The character's face sits above the caption (caption y ≈ 1290).

### Cyber-space

- **Grid floor**: `GridHelper(40, 40)` or a shader grid that fades with distance. Line colours: the palette's accent at ~35% and its second colour at ~15% (in "Night cyber", #22D3EE and #1B2A6B). `Fog` in the background colour.
- **Orbit arcs**: 2–4 `EllipseCurve`s drawn as `Line`, at different tilts, turning slowly.
- **Stars**: ~2000 seeded `Points`, size 0.02–0.05.
- **Floating code**:
  - each line is its own `PlaneGeometry`, its text drawn in monospace on a `CanvasTexture`;
  - the lines stand on a half circle around the camera, additive, opacity ~0.6;
  - each line reveals with `t`: `scale.x` or a UV mask `seg(t, a, b)`.
- **Holo panels**: a semi-transparent plane with cyan `EdgesGeometry` edges.
- **World swap**: swap the room for the cyber-space inside the flash (in its 3–6 brightest frames). The viewer never sees the cut.

### Flash and particle burst

- **Flash** on the HTML layer: a full-screen `div` in a colour that matches the scene light, `mix-blend-mode: screen`. Timings are in `foydali-reels` §8.
- **Particle burst** in 3D:
  - 40–80 seeded short light "strokes" (small curves) leave the centre;
  - position: `dir * R * expoOut(seg(t, t0, t0 + 0.4))`;
  - opacity 1 → 0, additive, caught by the bloom.

### Physics

v4 has no physics simulation: it is all keyframes and light. Use `three-physics-rapier` only for a moment **with meaning**:
- order cards or tokens raining onto a desk and piling up;
- "old way" blocks collapsing.

Method: a 1/60 step, baked in Node into `assets/physics-bake.js`, read at `seek(t)`.

## 14. Low-poly highway simulation (v6, format F)

Goal: one continuous 3D world in which **event → name → consequence** is visible. Readability, not realism.

### The world
- **Road**: a long `PlaneGeometry` (for example 12×400), asphalt #2D2D32 (roughness 0.9). The lines are separate thin meshes: a yellow dashed centre line as an `InstancedMesh` (3 m every 6 m), a white edge line. Roadside dirt #2E2B2D.
- **Surroundings**: mountain silhouettes (low-poly `ConeGeometry` or an extruded silhouette, very dark), power poles and road posts as `InstancedMesh`, sky #040812 with a few seeded stars.
- **Cars**: built from primitives (body `BoxGeometry` + bevel, cabin, wheels `CylinderGeometry`), 300–2000 triangles. The hero car is one saturated colour (blue #375291 in v6); the rest are white/grey, or one red truck.
- **Motion**: the road does not move — the cars do, with `z(t) = z0 + v·t`; an overtake is a `smoothstep` lane change in `x(t)` (1–1.5 s). Everything from `t`.

### Headlight cone (the key 3D effect)
- A `SpotLight` (angle 0.35–0.45, penumbra 0.6, decay 2) lights the road, plus a visible **volume cone**: an open-ended `ConeGeometry`, additive `MeshBasicMaterial`, opacity 0.08–0.15, with a gradient along its length (shader or alpha texture: 1 at the lamp, 0 at the tip).
- Tail lights: small emissive red meshes that the bloom picks up.
- **High beam**: cone length ×1.6, angle ×1.2, intensity ×2, over 6–8 frames.

### Headlight flash (measured in v6)
- Pulse: rise **2 frames**, half-height width **8 frames**, decay ~6 frames; 3 pulses in a row **0.6 s** apart. Frame luma rises by Y ≈ +19 (55 → 75).
- Look: bloom at the lamp (UnrealBloomPass threshold 0.8, strength 1.2–1.8 during the pulse) + an **anamorphic horizontal streak**: a very thin, wide `PlaneGeometry` stuck to the lamp (width ≈ frame width, height 2–4 px), additive white-blue, opacity following the pulse, facing the camera (billboard).
- An accent-coloured **pulse ring** on the same frame as the flash (in the HTML layer, projected onto the car); the label 2 frames later.

### World-anchored labels and lane paint
- Pill position every frame: `obj.getWorldPosition(v).add(offsetY).project(camera)` → pixels → HTML `transform`. The label rules of §9 apply; the pill sits 40–80 px above the car.
- **Lane paint** in 3D: a thin `PlaneGeometry` 2 cm above the lane, green/red `MeshBasicMaterial`, opacity 0.35–0.5, `depthWrite: false`, alpha fading towards the far end.
  - Allowed: opacity 0 → 0.45 in 2 frames; the label 2 frames later; an orange dashed arrow drawn with a dashed `Line2` or a projected HTML SVG.
  - Forbidden: full in 2 frames; an ✕ in a circle above the lane (HTML, projected), no overshoot.
- **Camera**: a chase cam (6–8 m behind, 2–3 m high, FOV 40–50) or 60° top-down. The camera moves at the car's speed with a slight lag (not a `lerp` — an offset computed from `t`: `camZ = carZ(t - 0.15) - 7`).

### Colours
- A monochrome blue-grey background; saturated colour only in the lights and the HUD.
- The HUD meaning colours are in `foydali-reels` §2-F and §7.

### Physics
No simulation needed: speed, braking and overtaking are kinematic functions. The speedometer is computed from `v(t)` (the number changes by 1 unit every 2 frames), so the HUD and the 3D always stay in sync.

## 15. Performance

- Scene < 200k triangles. Repeated things (trees, bricks, particles) as `InstancedMesh`.
- Merge static geometry (`mergeGeometries`). Shadows only on the objects that need them.
- Frame draw < 150 ms at 1080×1920. Measure the heaviest moment once (`hyperframes` review).
- Prepare shaders and geometry inside `buildReady`, so nothing compiles on the first seek.

## 16. Checklist

- [ ] 3D was chosen for a reason: inner structure or a process is visible
- [ ] One style; the palette comes from the topic (60/30/10), the accent only in key places
- [ ] Everything from `t`: snapshotting a frame twice gives the same result (`ffmpeg … -lavfi psnr` → `inf`)
- [ ] One named camera move per shot; cuts only when the topic changes
- [ ] At every "This is…" moment the label sticks to the object (checked in 3 camera positions)
- [ ] HUD values in sync with the 3D state
- [ ] Built objects stay until the end; the ending shows the whole world + diagram
- [ ] The object is in the y 420–1150 zone, with room for captions and HUD
- [ ] No z-fighting, shadow flicker or NaN black frames
- [ ] Frame < 150 ms, triangles < 200k
- [ ] Format D: light and caption colours come from one `speakers` list; the AI orb really lights the scene (PointLight)
- [ ] World swaps happen in the flash's brightest frames; the camera path never passes through geometry
- [ ] Format F: the flash rises in 2 frames; ring → label is 2 frames; labels move with the cars (checked in 3 camera positions); the speedometer comes from `v(t)`
- [ ] `renderer.compile` is used (not `compileAsync`); heavy 3D gets long timeouts
- [ ] The `foydali-reels` checklist passed too (hook, captions, voice, CTA)
