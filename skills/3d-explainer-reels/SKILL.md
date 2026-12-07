---
name: 3d-explainer-reels
description: "9:16 3D explainer Reels: cutaway diorama, exploded view, scanner, accumulating world, camera, lighting, labels and HUD anchored to 3D. three.js+HyperFrames route, Blender route."
license: MIT
metadata:
  author: isoqovrozimurod
  source: https://github.com/isoqovrozimurod/animatsiya-skills
---

# 3D explainer Reels (foydali.dev)

This skill is for 9:16 explainer videos with a 3D scene, like the v3 reference: one 3D world, a problem → solution chain inside it, labels and counters.

Read `foydali-reels` first (format C, captions, HUD, voice, CTA). This skill covers only the 3D part.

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

Rules:
- One style per video. A second one only appears as a transition (a scanner, for example).
- Brand colours (#2F6BFF, #7C3AED, #22D3EE) are accents, not the whole scene.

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
  await renderer.compileAsync(scene, camera);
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
- A soft contact shadow under the diorama. The background is a clean gradient or the brand's dark colour.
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

## 13. Performance

- Scene < 200k triangles. Repeated things (trees, bricks, particles) as `InstancedMesh`.
- Merge static geometry (`mergeGeometries`). Shadows only on the objects that need them.
- Frame draw < 150 ms at 1080×1920. Measure the heaviest moment once (`hyperframes` review).
- Prepare shaders and geometry inside `buildReady`, so nothing compiles on the first seek.

## 14. Checklist

- [ ] 3D was chosen for a reason: inner structure or a process is visible
- [ ] One style; brand colours only as accents
- [ ] Everything from `t`: snapshotting a frame twice gives the same result (`ffmpeg … -lavfi psnr` → `inf`)
- [ ] One named camera move per shot; cuts only when the topic changes
- [ ] At every "This is…" moment the label sticks to the object (checked in 3 camera positions)
- [ ] HUD values in sync with the 3D state
- [ ] Built objects stay until the end; the ending shows the whole world + diagram
- [ ] The object is in the y 420–1150 zone, with room for captions and HUD
- [ ] No z-fighting, shadow flicker or NaN black frames
- [ ] Frame < 150 ms, triangles < 200k
- [ ] The `foydali-reels` checklist passed too (hook, captions, voice, CTA)
