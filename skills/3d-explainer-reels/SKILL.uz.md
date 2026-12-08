> O'zbekcha asl matn. Agent o'qiydigan asosiy fayl: `SKILL.md` (inglizcha).
> Original Uzbek text. The file agents read is `SKILL.md` (English).
>
> **Tavsif / Description:** 9:16 3D tushuntirish Reels: kesma diorama, portlatilgan ko'rinish, skaner, yig'iluvchi dunyo, AI-shar murabbiy va personaj, yorug'lik dramaturgiyasi, kiber-makon, low-poly trassa simulyatsiyasi (fara konusi, anamorfik chaqnash, yo'lak bo'yog'i), kamera, 3D'ga bog'langan yorliq va HUD. three.js+HyperFrames, Blender yo'li.

# 3D tushuntirish Reels (foydali.dev)

Bu skill 3D sahnali 9:16 tushuntirish videolari uchun:
- v3 namunasi kabi: bitta 3D dunyo, unda muammo → yechim zanjiri, yorliqlar va hisoblagichlar (format C);
- v4 namunasi kabi: personaj va AI-shar murabbiy dialogi, yorug'lik kim gapirayotganini bildiradi (format D, §13);
- v6 namunasi kabi: low-poly tungi trassa simulyatsiyasi, har bob bitta ishora, yorliqlar mashinalar ustida yuradi (format F, §14).

Avval `foydali-reels` o'qiladi (format C, D yoki F, titr, HUD, ovoz, CTA). Bu skill faqat 3D qismini beradi.

Kerak bo'lsa qo'shimcha skillar:
- `hyperframes` (`references/types/3d.md`, `runtimes.md`, `path-tracing.md`);
- `threejs-*` (fundamentals, lighting, materials, geometry, animation, postprocessing, performance, world-generation, shaders);
- `isometric-animation`, `diagram-animation`;
- `3d-construction-sequence`, `3d-survey-scan`, `control-camera-lenses`, `model-threejs-control-icons`, `3d-metal-material`;
- `title-sequence-3d`, `camera-3d-captions`.

## 1. 3D qachon kerak?

3D faqat tomoshabin **ichini, tuzilishini yoki jarayonini** ko'rishi kerak bo'lganda ishlatiladi:
- tizim qanday ishlaydi (ferma, server, internet, quyosh paneli);
- qurilma ichida nima bor (telefon, chip, zaryadlovchi);
- narsa qanday yig'iladi;
- ma'lumot qayoqqa oqadi.

Ilova yoki sozlama ko'rsatilsa 3D kerak emas: haqiqiy ekran yozuvi telefon maketida qoladi (format A). Mahsulot UI hech qachon 3D'da qiyshaytirilmaydi. Faqat yaratilgan kontent qiyshaytiriladi.

## 2. Yo'lni tanlash

| Yo'l | Qachon | Narx/vaqt |
|---|---|---|
| **A. three.js + HyperFrames (raster)**, asosiy yo'l | Stilize 3D: diorama, low-poly, izometrik, neon, loy | Bepul, lokal, kadr millisekundlarda |
| **B. HyperFrames path-traced** | Yumshoq soya va qaytgan yorug'lik asosiy bo'lsa (mahsulot qahramon kadri) | Bepul, lekin rasterdan ~75 baravar sekin. Faqat yakuniy eksportda |
| **C. Blender** (5.3, o'rnatilgan) | Fotoreal material, murakkab model, haqiqiy mexanizm, GLB model tayyorlash | Bepul. Eevee 1080×1920 da ~1 s/kadr (birinchi kadr ~17 s), 60 s video ≈ 30 daqiqa. Cycles ancha sekin |
| **D. Pullik AI 3D yoki video** (Meshy, Hyper3D, AI video) | Tayyor model yoki organik obyekt kerak bo'lsa | Pullik. Narxni aytib, ruxsat so'ralsin |

Odatda A tanlanadi. 3D sahna canvas'da chiziladi. Titr, HUD va yorliqlar HTML qatlamda GSAP bilan, xuddi 2D videodagidek ishlanadi.

## 3. Uslub katalogi: mavzuga qarab tanlang

| Uslub | Ko'rinishi | Qaysi mavzu |
|---|---|---|
| **Kesma diorama** | Yerning to'rtburchak bo'lagi, old tomoni kesilgan, tuproq qatlamlari va ichi ko'rinadi | Infratuzilma, ferma, uy tizimlari, "yer ostida nima bor" (v3) |
| **Portlatilgan ko'rinish** | Detallar bitta o'q bo'ylab ajraladi va qayta yig'iladi | Telefon, noutbuk, zaryadlovchi, chip ichi |
| **Rentgen va skaner** | Korpus shaffoflashadi, skaner to'lqini qirralarni yoritadi | "Ichida nima bor?" ilmog'i, xavfsizlik, tekshiruv |
| **Chizmadan qurilishga** | Ko'k sim karkas → qattiq jism, pastdan yuqoriga | Qurilish, yig'ish, loyiha bosqichlari |
| **Sxema-shahar** | Plata ko'chalari, ma'lumot nurlari yo'llar bo'ylab oqadi | Internet, AI, bulut, to'lov yo'li |
| **Neon va shisha** | Qorong'i fon, nurli qirralar, shisha bloklar | AI, kelajak texnologiyasi, brend kadrlari |
| **Yumshoq loy / puflangan** | Yumaloq mat shakllar, pastel ranglar | Do'stona ilova ikonalari, oddiy maslahatlar |
| **Izometrik bloklar** | Ortografik kamera, yuzlar uch xil soyada | Arxitektura, texnologiya steki, jarayon sxemasi |
| **Low-poly** | Tekis yuzlar, kam detal | Landshaft, xarita, arzon tez sahna |
| **Qog'oz pop-up** | Qatlamli qog'oz, kitobdan ochiladi | Hikoya, tarix, ta'lim |
| **Tungi xona → kiber-makon** (v4) | Yomg'irli deraza, noutbuk nuri; keyin to'r pol, orbital yoylar, yulduzlar, suzuvchi kod | AI bilan dasturlash, bot, avtomatlashtirish (format D, §13) |
| **Tungi trassa simulyatsiyasi** (v6) | Low-poly yo'l, mashinalar, hajmli fara konuslari, monoxrom tun, HUD rangi = ma'no | Signal, protokol, qoida, "tizim tili": token oqimi, agentlar, API so'rovlari (format F, §14) |

Qoidalar:
- Bitta videoda bitta uslub ishlatiladi. Ikkinchisi faqat o'tish uchun keladi (masalan skaner).
- Palitra mavzudan tanlanadi (`foydali-reels` §12), brend ranglari majburiy emas. Sahna 60/30/10: fon va materiallar palitraning to'q ranglarida, aksent faqat yorug'lik, kalit obyekt va HUD'da. `HemisphereLight`, fon gradienti, `Fog` va bloom ham shu palitradan.

## 4. Loyiha va sahna asosi

### Avval registry'dan tayyor 3D blokni qidiring

`npx hyperframes catalog --json` ichida WebGL bloklar bor. `npx hyperframes add <nom>` bilan qo'shiladi va tahrirlanadi:

| Blok | Nima beradi | Qayerda kerak |
|---|---|---|
| `exploded-stack` | Izometrik qatlamlar ajralib, yorliqlar bilan qayta yig'iladi | Texnologiya steki, arxitektura, "qatlamlar" |
| `product-turntable` | Studiyada aylanuvchi mahsulot, GLB/glTF model qo'yiladi | Gadjet, mahsulot qahramon kadri |
| `ios26-liquid-glass` | 3D iPhone, shisha ikonalar, tushuvchi bildirishnomalar | Format A: telefon funksiyalari |
| `macos-tahoe-liquid-glass` | 3D MacBook, kamera harakati | Kompyuter, dastur haqida |
| `extruded-logo`, `code-3d-extrude` | Qalin 3D harflar yoki kod plitasi | Sarlavha, dasturlash mavzusi |
| `glass-hero`, `cosmic-orb` | Shisha obyekt yoki shar | AI, kelajak kadrlari |
| `camera-dolly-zoom`, `rack-focus` | Kamera effektlari | Urg'u lahzasi |

Bloklar 1920×1080 bo'lib keladi. Portret uchun kamera aspect'i va canvas o'lchami 1080×1920 ga o'zgartiriladi. Blokdagi Inter shrifti brend shriftiga almashtiriladi.

### O'z sahnangiz: registry bloklaridagi sinalgan sxema

**Ishlaydigan shablon**: shu skill papkasidagi `starter/index.html`.
- Ichida: kesma diorama (4 tuproq qatlami), uy, tushib o'tiradigan suv baki, push-in kamera, bakka yopishgan yorliq, HUD hisoblagich (0 → 230 L). Ko'rinishi `starter/preview.jpg` da.
- 2026-12-07 da `check` (0 xato) va `snapshot` dan o'tgan. Bir kadr ikki marta render qilinganda piksel-piksel bir xil chiqdi.
- Yangi loyiha `npx hyperframes init <dir> --example blank --resolution portrait` bilan ochiladi va shu fayldan boshlanadi.

- three.js pinlangan versiyada import qilinadi, registry bloklari kabi: `https://cdn.jsdelivr.net/npm/three@0.184.0/+esm`. Kerakli addonlar ham shu versiyadan (`examples/jsm/.../+esm`). Oflayn ishlash kerak bo'lsa, xuddi shu fayllar `assets/lib/` ga qo'yiladi.
- Soatni kompozitsiyaning GSAP timeline'i yuritadi. Shunda vaqt shu kompozitsiyaga nisbatan keladi:

```html
<script>  // oddiy skript: timeline va soat
  const clock = { t: 0 }, host = { render: null };
  window.__scene3d = host;
  window.__hf = window.__hf || {}; window.__hf.buildReady = window.__hf.buildReady || {};
  window.__hf.buildReady["world"] = new Promise((r) => (host.ready = r));
  const tl = gsap.timeline({ paused: true });
  tl.to(clock, { t: DURATION, duration: DURATION, ease: "none",
                 onUpdate: () => host.render && host.render(clock.t) }, 0);
  window.__timelines["world"] = tl;   // yorliq/HUD tweenlari ham shu tl ga qo'shiladi
</script>
<script type="module">
  import * as THREE from "https://cdn.jsdelivr.net/npm/three@0.184.0/+esm";
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(1); renderer.setSize(1080, 1920, false);
  // ... sahna, yorug'lik, obyektlar ...
  renderer.compile(scene, camera);   // compileAsync emas: snapshot va render ichida u hech qachon tugamaydi
  window.__scene3d.render = (t) => {
    updateWorld(t); updateCamera(t); updateLights(t);   // hammasi faqat t dan
    renderer.render(scene, camera);
    updateAnchors();                                     // 3D → ekran yorliqlari
  };
  window.__scene3d.render(0);
  window.__scene3d.ready();
</script>
```

- Render sozlamalari: `outputColorSpace = SRGBColorSpace`, `ACESFilmicToneMapping` (exposure ~1.0), soyalar uchun `PCFSoftShadowMap`.
- Taqiqlangan: `requestAnimationFrame`, `setAnimationLoop`, taymerlar, `Date.now()`. Kadrlar tartibsiz render qilinadi, har bir ko'rinadigan narsa `t` ning sof funksiyasi.
- Tasodif faqat seed bilan (mulberry32). Zarrachalar yuklanishda massivga hisoblanadi, `t` bo'yicha o'qiladi.
- Yordamchilar:
  - `const ease = gsap.parseEase("power2.inOut")`;
  - `const seg = (t, a, b) => Math.min(1, Math.max(0, (t - a) / (b - a)))` — 0..1 oraliq.
- v3 uslubida butun dunyo bitta uzluksiz canvas: uni bitta kompozitsiyada, butun video davomida ushlang. Titr va CTA alohida qatlamlarda turadi.
- Fotoreal yumshoq soya kerak bo'lsa `hyperframes` → `references/path-tracing.md` o'qiladi. U ~75 baravar sekin, faqat yakuniy eksportda ishlatiladi.
  - Hujjatdagi `--example path-traced-3d` namunasi 2026-12-07 holatida registry'da yo'q (`init` "not found" deydi). three-gpu-pathtracer qo'lda ulanadi.

## 5. Kesma diorama texnikasi (v3)

- Yer bo'lagi **tayyor kesilgan** holda modellanadi: old yuzi tekis quti.
  - 3–5 tuproq qatlami ustma-ust qutilar: tepada to'q jigarrang chim, keyin loy (oxra), qum, kulrang tosh.
  - Qatlamlar orasida 1–2% yorqinlik farqi bo'ladi.
  - Ustki qirraga seed'li kichik shovqin beriladi.
- Kesilgan yuz biroz to'qroq, qirrasi ingichka och chiziq bilan ajratiladi. Shunda "bu kesim" deb o'qiladi.
- Chuqur, quvur, bak kabi ichki narsalar kesim yuzidan ko'rinadigan qilib, old tekislikka tegib turadi.
- Yaxlit obyektni kesish kerak bo'lsa (uy, bak, telefon):
  - `renderer.localClippingEnabled = true`, materialga `clippingPlanes = [new THREE.Plane(new THREE.Vector3(0,0,-1), 0)]` (kameraga qaragan yarmi olib tashlanadi);
  - kesim joyiga to'qroq rangli "qopqoq" tekislik qo'yiladi, aks holda ichi bo'sh qobiq ko'rinadi.
- Dioramaning ostida yumshoq kontakt soya bo'ladi. Fon toza gradient yoki palitraning to'q rangi.
- Masshtab hissi uchun kichik odam figurasi, daraxt yoki eshik qo'shiladi.

## 6. Yig'iluvchi dunyo

- Har bir yechim obyekti uchun `{ id, appear, settle, travel }` yoziladi.
  - Obyekt `appear` da paydo bo'lib, `settle` gacha o'rniga tushadi (`back.out(1.4)` yoki `expo.out`) va **oxirigacha qoladi**.
- Paydo bo'lish usullari (bittasini tanlab izchil ishlating):
  - yuqoridan tushib o'tirish;
  - yerdan o'sib chiqish (`scale.y` 0→1, pivot pastda);
  - sim karkas → qattiq jism (`3d-construction-sequence`: sim oldin chiqadi, jism keyin o'tiradi).
- Holat o'zgarishlari `t` dan hisoblanadi:
  - suv sathi (`scale.y`);
  - harorat rangi (ko'k → to'q sariq);
  - chiroq yonishi (emissive 0 → 1.5);
  - aylanayotgan parraklar (`angle = speed * t`).
- Oxirida butun dunyo bir kadrda ko'rinadi. Kamera chekinadi va tizim sxemasi (egri strelkalar aylanasi) ustiga chiziladi.

## 7. Kamera tili

- 9:16 uchun vertikal FOV 35–45°. Gorizontal FOV ancha tor (~0.56 baravar).
  - Dioramani kenglik bo'yicha sig'diring: `d = (kenglik / 2) / tan(gorizontalFOV / 2)`.
  - Obyekt kadrning y 420–1150 zonasida turadi. Tepada HUD, pastda titr uchun joy qoladi.
- **Har shotda bitta nomli harakat**:

| Harakat | Qachon | Parametrlar |
|---|---|---|
| Push-in (yaqinlashish) | Muammo yoki detalga e'tibor | 2–4 s, masofa −25…−40%, `power2.inOut` |
| Pull-out (ochilish) | Yechim joyiga tushdi, umumiy ko'rinish | 2–3 s, `power2.inOut` |
| Crane up (ko'tarilish) | Yer ostidan yer ustiga o'tish | 1.5–2.5 s |
| Qisqa orbit | Hajmni ko'rsatish | ≤ 30°, 3–5 s, `sine.inOut` |
| Dive (ichiga sho'ng'ish) | Qurilma ichiga kirish, bob almashishi | 1–1.5 s, `expo.in` → keyingi sahna `expo.out` |

- Kamera yo'li `CatmullRomCurve3` bilan quriladi: pozitsiya va qarash nuqtasi alohida egri chiziq. Progress shot vaqtidan `ease(seg(t, a, b))` bilan olinadi.
- Kesish (cut) faqat mavzu almashganda bo'ladi. Bitta dunyo ichida harakat uzluksiz.
- Kamera hech qachon to'xtamaydi: "dam olish" paytida ham 1–2% juda sekin drift bo'ladi.
- Fokus masofasi va ob'ektiv (24→58 mm) kerak bo'lsa: `control-camera-lenses`.
- Taqiq: cheksiz aylanish (turntable), sababsiz silkinish, har 1 s da kamera burchagini almashtirish.

## 8. Yorug'lik va material

- **Asos**:
  - `HemisphereLight` (osmon #cfe8ff, yer #6b5a45, 0.5–0.7);
  - quyosh `DirectionalLight` (2.5–3, soya xaritasi 2048, soya kamerasi sahnaga zich);
  - sovuq rim nuri orqadan.
- **Muhit**: `PMREMGenerator.fromScene(new RoomEnvironment(), 0.04)` → `scene.environment`, `envMapIntensity` ~0.5.
- **Metall**: roughness ≥ 0.45, aks holda oq chiziqlar chiqadi. Real metall kerak bo'lsa `3d-metal-material`.
- **Low-poly va diorama**: `flatShading: true`, roughness 0.7–0.9.
  - Bir xil rangdagi narsalarning roughness'i har xil bo'ladi (chim 0.95, plastik 0.5, shisha 0.1).
- **Kun/tun**: quyosh rangi, intensivligi, fon gradienti va oyna emissive'i `t` bo'yicha lerp qilinadi. Bu "vaqt o'tdi" hissini beradi.
- **Bloom** faqat eng yorqin nuqtalarga, past kuch bilan. NaN beradigan qiymatlar clamp qilinadi: bitta NaN piksel bloom orqali butun kadrni qora qiladi.
- Chuqurlik uchun yengil tuman (`Fog`) ishlatiladi. Fon rangi tuman rangi bilan bir xil.

## 9. 3D'ga bog'langan yorliqlar va HUD

Yorliq (callout) 3D obyektga yopishib, kamera bilan birga yuradi. Usul:

```js
const v = new THREE.Vector3();
function project(obj, offset) {               // offset: obyekt ichidagi nuqta
  v.copy(offset).applyMatrix4(obj.matrixWorld).project(camera);
  return { x: (v.x * 0.5 + 0.5) * 1080, y: (-v.y * 0.5 + 0.5) * 1920,
           on: v.z < 1 && Math.abs(v.x) < 1.05 && Math.abs(v.y) < 1.05 };
}
function updateAnchors() {
  for (const a of anchors) {                 // a.el = tashqi o'ram, a.dot, a.line
    const p = project(a.obj, a.offset);
    a.el.style.transform = `translate(${p.x}px, ${p.y}px)`;   // faqat tashqi o'ramni siljitamiz
    a.el.style.opacity = p.on ? 1 : 0;
  }
}
```

- Tashqi o'ramni kod siljitadi. Ichidagi pill, nuqta va chiziqni GSAP animatsiya qiladi: nuqta → chiziq chiziladi → pill ochiladi. Bitta elementga ikkala manba transform bermaydi.
- **Sinovda topilgan tuzoq**: HyperFrames `.clip` elementini kompozitsiya o'lchamiga (1080×1920) cho'zadi.
  - Shuning uchun `bottom: …` bilan joylashgan bolalar ekrandan pastga tushib ketadi.
  - Yechim: clip ichiga 0×0 "nuqta" o'rami qo'ying (`.pt { position:absolute; left:0; top:0; width:0; height:0 }`), nuqta, chiziq va pill shuning ichida turadi.

```html
<div id="tank-anchor" class="anchor clip" data-start="0" data-duration="…">
  <div class="pt"><div class="dot"></div><div class="line"></div>
    <div class="pill-wrap"><div class="pill">SUV BAKI</div></div></div>
</div>
```

- `render(t)` soat tween'ining `onUpdate` ida ishlaydi va keyingi tweenlardan **oldin** bajariladi. Shuning uchun `render` ichida GSAP animatsiya qilgan DOM qiymatlarini o'qimang: hammasi `t` dan hisoblanadi.
- Pill HUD zonasiga (y < 440) chiqib qolsa, chiziq qisqartiriladi yoki pill obyektning yon tomoniga o'tkaziladi. Bu `updateAnchors` ichida proyeksiya qilingan y bo'yicha qilinadi.
- Pill obyektdan 120–220 px yuqorida yoki yonda, chiziq 1.5–2 px. Pill xavfsiz zonadan chiqsa, tomoni almashtiriladi.
- Bir vaqtda ekranda ko'pi bilan 2 ta yorliq bo'ladi. Eskisi yangisi chiqqanda 0.3 s da so'nadi.
- HUD chiplari (hisoblagich, holat, vaqt) 3D'ga bog'lanmaydi, ekranning HUD zonasida turadi (`foydali-reels` §7). Qiymatlar 3D holat bilan bir xil vaqtda o'zgaradi: suv sathi ko'tarilsa, litr hisoblagichi ham sanaydi.
- O'lcham chiziqlari ("30 sm") ham 3D nuqtalardan proyeksiya qilinadi: ikki uchi va o'rtadagi raqam.

## 10. Effektlar kutubxonasi

| Effekt | Qanday | Qaysi skill |
|---|---|---|
| Skaner to'lqini | Dunyo nuqtasidan tarqaladigan moviy halqa, qirralarni yoritadi | `3d-survey-scan` |
| Sim → jism qurilishi | Har detal sim bilan joylashadi, keyin jism o'tiradi | `3d-construction-sequence` |
| Portlatish va yig'ish | Detallar umumiy `gap` o'zgaruvchisi bilan ajraladi, `power3.inOut`, 0.7–1 s | `isometric-animation` |
| Oqim (suv, tok, ma'lumot) | Yo'l bo'ylab seed'li zarrachalar: `pos = curve.getPointAt((i/N + speed*t) % 1)` | `threejs-animation` |
| Rentgen | Korpus opacity 1 → 0.15, ichki detallar emissive qirralar bilan | `threejs-materials` |
| Kichik 3D ikonalar | Ortografik kamera, tornalangan profil, PBR | `model-threejs-control-icons` |
| Tizim sxemasi | SVG egri strelkalar, nuqta yo'l bo'ylab yuguradi | `diagram-animation` |

## 11. Hikoya zanjiri → 3D voqealar

Har bir halqa (format C) uch qismga bo'linadi va har birida 3D'da aniq nimadir sodir bo'ladi:

| Halqa qismi | 3D'da | Grafika | Ovoz |
|---|---|---|---|
| **"Lekin …"** (muammo) | Kamera muammo joyiga push-in; muammo ko'rinadi (quriq, qorong'i, qizil porlash, titrash) | Qizil holat chipi yoki HUD qizarishi | Past zarba |
| **"Shuning uchun …"** (yechim) | Yangi obyekt quriladi yoki o'sib chiqadi | Yorliq chizig'i chiziladi | Whoosh + pop |
| **"Mana bu… [nom]"** | Kamera biroz chekinadi, obyekt dunyo bilan birga ko'rinadi | Pill nomi ochiladi, HUD yashilga o'tadi | Ding yoki muhr |

- Har halqa 6–15 s. Bitta videoda 5–13 halqa.
- Har 3–4 halqadan keyin pull-out bilan butun dunyo ko'rsatiladi: tomoshabin "qancha narsa yig'ildi" deb ko'radi.
- Yakun: hamma narsa ko'rinadigan keng kadr + tizim sxemasi + sarlavhaga qaytish. Keyin fon xiralashib, profil CTA chiqadi.

## 12. Blender yo'li

### Sozlash (2026-12-07 da sinalgan)

- **Blender 5.3.0**. NVIDIA RTX GPU bo'lsa, Cycles OptiX ishlatadi.
- **MCP add-on** "MCP for Blender" (ahujasid/blender-mcp), Blender sozlamalarida yoqiladi.
  - Blender ochilishi bilan serverni o'zi ishga tushiradi: `127.0.0.1:9876`, faqat lokal.
- **MCP server** Claude Code'da `blender` nomi bilan ro'yxatdan o'tgan (user scope): `uvx mcp-for-blender@2.5.0`, `DISABLE_TELEMETRY=true`.
  - Uning vositalari (`mcp__blender__*`) faqat Blender oynasi ochiq bo'lganda va yangi Claude sessiyasida ishlaydi.
  - Telemetriya so'roviga hech qachon foydalanuvchi o'rniga rozilik berilmaydi.
- **Skillar**: `text-to-blender` (faqat Blender so'ralganda), `blender-modeling`, `-materials`, `-lighting`, `-cameras`, `-rendering`, `-animation`, `-pro-workflow`, `-export`, `animation-quality-gate`, `orbital-hud-motion`.
  - RobLe3/cc-blender-skill'ning qolgan skillari (logotip va maskot rekonstruksiyasi) bu to'plamga kiritilmagan.

### Ikki usul

- **Fon rejimi (video uchun asosiy)**: sahna Python skriptda yoziladi va `blender -b --factory-startup --python sahna.py -- <papka>` bilan render qilinadi.
  - MCP kerak emas, natija takrorlanadi.
  - Shablon: `starter/blender_diorama.py` — kesma diorama, tushib o'tiradigan bak, push-in kamera, AgX. Har kadr uchun yorliq koordinatalari `anchors.json` ga yoziladi (`world_to_camera_view`).
  - Sinovda JSON nuqtasi bak qopqog'iga aniq tushdi (`starter/blender_preview.jpg`).
- **MCP (jonli)**: Blender oynasi ochiq bo'ladi, Claude sahnani qadamma-qadam quradi va skrinshot bilan tekshiradi. Modellash va look-dev uchun qulay.
  - Tayyor sahna `.blend` qilib saqlanadi, keyin fon rejimida render qilinadi.

Sinovdan saboq: faqat quyosh + rim bo'lsa soyalar qop-qora chiqadi. Fill nur qo'shing yoki world kuchini 1.0 atrofida ushlang.

### Ish tartibi
1. Avval ovoz → so'z vaqtlari → kesish kadrlari (`cuts`). Animatsiya ovozga moslanadi, aksincha emas.
2. Sahna: Eevee (tez) yoki Cycles (fotoreal), 1080×1920, 30 fps.
3. **Preview darvozasi**: to'liq renderdan oldin har bob uchun 1 ta past sample'li kadr.
   - Kesilib qolish, ranglarning oqarishi, yorliq va titr joyi tekshiriladi.
4. Ranglar AgX'da: emissive kuchi 2.0–4.5 oralig'ida. Undan yuqorisi qizilni pushtiga, to'q sariqni oqqa aylantiradi.
5. Yarim shaffof materiallarda Eevee blend va soya sozlamalari to'g'rilanadi.
6. Ota Empty'ning ko'rinishini kalitlash bolalarini yashirmaydi. Har bir bolaga alohida beriladi.
7. PNG ketma-ketlik ffmpeg bilan MP4 (yoki alfa kerak bo'lsa ProRes 4444/WebM) qilinadi va HyperFrames'ga `<video>` sifatida qo'yiladi.
   - Titr, HUD va yorliqlar ustidan HTML'da qo'shiladi.
   - Yorliq o'rami har kadrda `anchors.json` dan siljitiladi: `frame = Math.round(t * 30) + 1`.
8. Muqobil: Blender'da model yasab, `blender-export` bilan GLB qilinadi va three.js sahnasida yoki registry'dagi `product-turntable` blokida ishlatiladi.

## 13. AI-shar murabbiy, personaj va kiber-makon (v4, format D)

Namuna kadrlari va tahlil muallif kompyuterida saqlanadi, bu repoga kiritilmagan.

### AI-shar

- **Yadro**: kichik sfera (personaj boshining ~1/3 i), `MeshBasicMaterial({ color: 0xffffff, toneMapped: false })`. Unga `UnrealBloomPass` beriladi: strength 1.2–1.8, radius 0.5–0.7, threshold 0.85.
- **Chigal aura**: 20–40 ta seed'li egri chiziq.
  - Har biri `CatmullRomCurve3`: sfera atrofida, radiusi yadroning 1,5–2,5 barobari bo'lgan 6–10 ta tasodifiy nuqtadan o'tadi.
  - `THREE.Line` va `LineBasicMaterial`: opacity 0.25–0.5, `AdditiveBlending`, `depthWrite: false`.
  - Butun aura `t` bo'yicha sekin aylanadi: `rotation.y = 0.2 * t`.
- **Uchqunlar**: 150–300 ta `Points`, joylari seed bilan. Miltillashi `t` dan: `size = base * (0.6 + 0.4 * sin(7.3 * t + phase))`.
- **Yorug'lik manbai**: sharga `PointLight` biriktiriladi (AI rangi, intensity 2–6, distance ~3, decay 2). Shar yaqinlashganda yuz o'z-o'zidan shu rangga bo'yaladi. Yorug'lik dramaturgiyasi shundan chiqadi.
- **Harakat**:
  - tinch turganda suzadi: `y += 0.02 * sin(1.6 * t)`;
  - kadr bo'ylab uchib o'tish 0,2 s, `power3.inOut`;
  - orqasida 4–6 ta xiralashib boruvchi "arvoh" nusxa (avvalgi kadrlardagi pozitsiyalar) qoladi.

### Yorug'lik dramaturgiyasi: kim gapirsa, o'sha yoritadi

```js
// speakers: ovoz vaqtlaridan, titr bilan bir manba
const speakers = [{ t0: 0, t1: 3.2, who: "odam" }, { t0: 3.5, t1: 4.6, who: "ai" } /* … */];
function lightRig(t) {
  const ai = speakerWeight(t, "ai", 0.3);        // 0..1, almashishda 0,3 s lerp
  coolKey.intensity = lerp(1.0, 0.4, ai);       // odam rangi (sovuq): noutbuk + deraza konturi
  orbLight.intensity = lerp(1.5, 5.0, ai);      // AI rangi
}
```

- Titr rangi ham shu `speakers` ro'yxatidan olinadi. Titr va yorug'lik hech qachon ajralmaydi.
- Burilish lahzasida (format D, "biz tanlamaymiz") `HemisphereLight` va fon burilish rangiga lerp qilinadi (v4 da binafsha #7C3AED), shar kadr markaziga o'tib kattalashadi.

### Personaj (protsedural, three.js)

- **Shakllar**:
  - bosh `SphereGeometry`, tana `CapsuleGeometry`;
  - qo'llar ikki bo'g'imli capsule, tirsakda pivot;
  - soch: bosh yuqori yarmida seed bilan 30–60 ta sfera, `InstancedMesh`;
  - ko'zoynak: ikkita `TorusGeometry` va ko'prik, `MeshPhysicalMaterial` (roughness 0.1, clearcoat 1);
  - yonoqlar: tekis pushti `CircleGeometry`;
  - og'iz: 3–4 shakl (yopiq, tabassum, ochiq, "O"), `visible` almashtiriladi.
- **Material**: "vinil o'yinchoq" ko'rinishi uchun mat (roughness 0.6–0.8). Ko'zoynak esa yaltiroq: blik shundan keladi.
- **Imzo detal**: bitta emissive element (v4 da kapyushon bog'ichlari). Rangi personajning o'z rangida (`foydali-reels` §12).
- **Harakat**:
  - nafas: `scale.y = 1 + 0.01 * sin(2π t / 4)`;
  - bosh biroz egiladi;
  - bayramda qo'llar ko'tariladi, 0,4 s `back.out(1.2)`.
- **Og'iz sinxroni (soddalashtirilgan)**: so'z vaqtlari ichida og'iz shakli har ~0,1 s da seed bilan almashadi, pauzada yopiq. Titr bilan mos tushadi.
- Haqiqiy lab sinxroni yoki murakkab personaj kerak bo'lsa: Blender, shape key'lar (`blender-animation`), keyin GLB (§12).
- Kamera: yaqin va pastdan, sayoz DOF (bokeh). Personajning yuzi titr ustida turadi (titr y ≈ 1290).

### Kiber-makon

- **To'r pol**: `GridHelper(40, 40)` yoki masofaga qarab so'nadigan shader to'r. Chiziq ranglari: palitraning aksenti ~35% va ikkinchi rangi ~15% (masalan "Tungi kiber"da #22D3EE va #1B2A6B). `Fog` fon rangida.
- **Orbital yoylar**: 2–4 ta `EllipseCurve`, `Line` qilib chiziladi, har xil qiyalikda, sekin aylanadi.
- **Yulduzlar**: ~2000 ta seed'li `Points`, o'lchami 0.02–0.05.
- **Suzuvchi kod**:
  - har qator alohida `PlaneGeometry`, matni `CanvasTexture` da monospace bilan chiziladi;
  - qatorlar kamera atrofida yarim aylana bo'ylab turadi, additive, opacity ~0.6;
  - qator `t` ga qarab ochiladi: `scale.x` yoki UV mask `seg(t, a, b)`.
- **Golopanellar**: yarim shaffof tekislik va `EdgesGeometry` moviy qirralar.
- **Dunyo almashishi**: xona elementlari chaqnash ichida (eng yorqin 3–6 kadrda) almashtiriladi. Tomoshabin kesimni ko'rmaydi.

### Chaqnash va zarracha portlashi

- **Chaqnash** HTML qatlamda: to'liq ekran `div`, sahna yorug'ligiga mos rang, `mix-blend-mode: screen`. Vaqtlari `foydali-reels` §8 da.
- **Zarracha portlashi** 3D'da:
  - 40–80 ta seed'li qisqa yorug' "chiziq" (kichik egri chiziqlar) markazdan chiqadi;
  - joyi: `dir * R * expoOut(seg(t, t0, t0 + 0.4))`;
  - opacity 1 → 0, additive, bloom ularni ushlaydi.

### Fizika

v4 da fizika simulyatsiyasi yo'q: hammasi kalit kadr va yorug'lik. `three-physics-rapier` faqat **mazmuni bor** lahzada ishlatiladi:
- buyurtma kartalari yoki tokenlar stolga yog'ilib, uyum bo'ladi;
- "eski usul" bloklari qulaydi.

Usul: 1/60 qadam, Node'da `assets/physics-bake.js` ga yoziladi, `seek(t)` da o'qiladi.

## 14. Low-poly trassa simulyatsiyasi (v6, format F)

Maqsad: bitta uzluksiz 3D dunyo, unda **hodisa → nom → oqibat** ko'rinadi. Realizm emas, o'qiluvchanlik.

### Dunyo
- **Yo'l**: uzun `PlaneGeometry` (masalan 12×400), asfalt #2D2D32 (roughness 0.9). Chiziqlar alohida yupqa mesh: sariq uzuq o'q chiziq `InstancedMesh` (har 6 m da 3 m), oq chekka chiziq. Yo'l bo'yi tuproq #2E2B2D.
- **Atrof**: tog' siluetlari (past poligonli `ConeGeometry` yoki ekstruziya qilingan siluet, juda to'q), elektr ustunlari va yo'l ustunchalari `InstancedMesh`, osmon #040812 va bir nechta seedli yulduz.
- **Mashinalar**: primitivlardan yig'iladi (korpus `BoxGeometry` + bevel, kabina, g'ildirak `CylinderGeometry`), 300–2000 uchburchak. Qahramon mashina bitta to'yingan rangda (v6 da ko'k #375291), qolganlari oq/kulrang yoki bitta qizil yuk mashinasi.
- **Harakat**: yo'l harakatlanmaydi — mashinalar `z(t) = z0 + v·t` bilan, quvib o'tish `x(t)` bo'yicha `smoothstep` yo'lak almashish (1–1,5 s). Hammasi `t` dan.

### Fara konusi (asosiy 3D effekt)
- `SpotLight` (angle 0.35–0.45, penumbra 0.6, decay 2) yo'lni yoritadi + ko'rinadigan **hajm konusi**: ochiq uchli `ConeGeometry`, `MeshBasicMaterial` additive, opacity 0.08–0.15, uzunlik bo'ylab gradient (shader yoki alpha texture: farada 1, uchida 0).
- Orqa chiroqlar: kichik emissive qizil mesh, bloom ushlaydi.
- **Uzoq fara**: konus uzunligi ×1.6, burchak ×1.2, intensivlik ×2, 6–8 kadrda.

### Fara chaqnashi (o'lchangan v6)
- Puls: ko'tarilish **2 kadr**, yarim kenglik **8 kadr**, so'nish ~6 kadr; ketma-ket 3 ta puls **0,6 s** oraliqda. Kadr yorqinligi Y ≈ +19 (55 → 75).
- Ko'rinishi: fara joyida bloom (UnrealBloomPass threshold 0.8, strength 1.2–1.8 puls paytida) + **anamorfik gorizontal chiziq**: faraga yopishgan juda ingichka, keng `PlaneGeometry` (en ≈ kadr kengligi, bo'yi 2–4 px), additive oq-moviy, opacity pulsga ergashadi. Kameraga qaratilgan (billboard).
- Chaqnash bilan bir kadrda aksent rangli **puls halqa** (HTML qatlamda, mashinaga proyeksiya qilingan); yorliq undan 2 kadr keyin.

### Dunyoga bog'langan yorliqlar va yo'lak bo'yog'i
- Pill joyi har kadrda: `obj.getWorldPosition(v).add(offsetY).project(camera)` → piksel → HTML `transform`. §9 dagi yorliq qoidalari amal qiladi; pill mashina ustida 40–80 px yuqorida.
- **Yo'lak bo'yog'i** 3D'da: yo'lak ustida 2 sm balandlikda yupqa `PlaneGeometry`, `MeshBasicMaterial` yashil/qizil, opacity 0.35–0.5, `depthWrite: false`, oldi tomonga qarab alpha so'nadi.
  - Ruxsat: opacity 0 → 0.45, 2 kadr; yorliq 2 kadr keyin; to'q sariq punktir strelka `Line2` (dashed) bilan yoki HTML SVG proyeksiyada chiziladi.
  - Taqiq: 2 kadrda to'liq; yo'lak ustida doira ✕ (HTML, proyeksiya qilingan), overshoot yo'q.
- **Kamera**: orqadan kuzatish (masofa 6–8 m, balandlik 2–3 m, FOV 40–50) yoki 60° yuqoridan. Kamera mashina bilan bir xil tezlikda yuradi, ozgina kechikadi (`lerp` emas — `t` dan hisoblangan siljish: `camZ = carZ(t - 0.15) - 7`).

### Ranglar
- Fon monoxrom ko'k-kulrang; to'yingan rang faqat chiroqlar va HUD'da.
- HUD ma'no ranglari `foydali-reels` §2-F va §7 da.

### Fizika
Simulyatsiya kerak emas: tezlik, tormoz va quvib o'tish kinematik funksiyalar. Spidometr = `v(t)` dan hisoblanadi (raqam har 2 kadrda 1 birlik o'zgaradi), shuning uchun HUD va 3D doim sinxron.

## 15. Unumdorlik

- Sahna < 200k uchburchak. Takrorlanuvchi narsalar (daraxt, g'isht, zarracha) `InstancedMesh` bilan.
- Statik geometriya birlashtiriladi (`mergeGeometries`). Soya faqat kerakli obyektlarda.
- Kadr chizish 1080×1920 da < 150 ms. Eng og'ir paytni bir marta o'lchang (`hyperframes` review).
- Shader va geometriya `buildReady` ichida tayyorlanadi, birinchi seek'da kompilyatsiya bo'lmaydi.

## 16. Tekshirish ro'yxati

- [ ] 3D mavzuga sabab bilan tanlangan: ichki tuzilish yoki jarayon ko'rinadi
- [ ] Bitta uslub; palitra mavzudan (60/30/10), aksent faqat kalit joylarda
- [ ] Hamma narsa `t` dan: bir kadrni ikki marta snapshot qilsa, bir xil chiqadi (`ffmpeg … -lavfi psnr` → `inf`)
- [ ] Har shotda bitta nomli kamera harakati; kesish faqat mavzu almashganda
- [ ] Har "Mana bu…" lahzasida yorliq obyektga yopishgan (3 xil kamera holatida tekshirilgan)
- [ ] HUD qiymatlari 3D holat bilan sinxron
- [ ] Yig'ilgan obyektlar oxirigacha qoladi; yakunda butun dunyo + sxema
- [ ] Obyekt y 420–1150 zonasida, titr va HUD uchun joy bor
- [ ] Z-fighting, soya titrashi, NaN qora kadr yo'q
- [ ] Kadr < 150 ms, uchburchak < 200k
- [ ] Format D: yorug'lik va titr rangi bitta `speakers` ro'yxatidan; AI-shar haqiqatan sahnani yoritadi (PointLight)
- [ ] Dunyo almashishi chaqnashning eng yorqin kadrlarida; kamera yo'li geometriya ichidan o'tmaydi
- [ ] Format F: chaqnash 2 kadrda ko'tariladi; halqa → yorliq 2 kadr; yorliqlar mashina bilan yuradi (3 kamera holatida tekshirilgan); spidometr `v(t)` dan
- [ ] `renderer.compile` ishlatilgan (`compileAsync` emas); og'ir 3D uchun uzun timeout'lar berilgan
- [ ] `foydali-reels` tekshiruv ro'yxati ham o'tdi (ilmoq, titr, ovoz, CTA)
