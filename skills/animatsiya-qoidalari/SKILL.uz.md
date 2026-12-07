> O'zbekcha asl matn. Agent o'qiydigan asosiy fayl: `SKILL.md` (inglizcha).
> Original Uzbek text. The file agents read is `SKILL.md` (English).
>
> **Tavsif / Description:** Generik bo'lmagan animatsiya qoidalari: motion thesis, easing, vaqt, titr kirishi, sahna o'tishi, seek(t) video, 6 tegli brief. Har qanday animation, motion graphics, video, web dizayn ishida o'qing.

# Animatsiya qoidalari

Bu skill boshqa animatsiya skillari ustidan turadigan "uslub qo'llanmasi". Har qanday animatsiya, motion grafika, video yoki web dizayn ishida oldin shu qoidalarni o'qing, keyin kerakli texnik skillni chaqiring (pastdagi jadval).

Foydalanuvchi o'zbek tilida yozsa, o'zbekcha javob bering.

## 1. Nima "AI qilgan" deb ko'rinadi (taqiqlar)

1. Har bir bo'lim bir xil **fade + pastdan yuqoriga siljish** bilan kiradi.
2. Hamma joyda bir xil `ease` va 0.5 s.
3. Bir xil stagger (`i * 0.1`): metronom, to'lqin emas.
4. Sarlavha va UI'da nafas olish, suzish, pulsatsiya looplari.
5. Sarlavha joyiga tushgandan keyin ham siljishda yoki kattalashishda davom etadi.
6. Faqat `opacity` ishlatiladi, yoki fazoviy harakatda `linear` easing.
7. Ikkinchi darajali va fon qatlamlari yo'q, sahna "tekis".
8. Fokus nuqtasi yo'q: 10 ta kichik effekt, bittasi ham esda qolmaydi.
9. Har bir kartada hover-lift, har bir sahnada bir xil kirish.

Motion grafikada qo'shimcha taqiqlar: particle portlash, glow, lens flare, kamera titrashi, RGB split, crossfade, umumiy gradient fon, sakrovchi easing hamma joyda, 1 s dan uzun "o'lik" to'xtash.

## 2. Koddan oldin: motion thesis

Kod yozishdan oldin 4 qatorda yozing:
- **Fokus moment**: bitta mualliflik sekvensiyasi, butun ish shunga olib boradi.
- **Uzluksizlik**: nima nimaga aylanadi.
- **Feedback**: foydalanuvchi harakatiga qanday javob beriladi.
- **Budjet**: nimalar umuman qimirlamaydi.

Rollarni taqsimlang: **Lead** (eng ko'p yuradi, birinchi) → **Support** (qisqaroq) → **Decoration** (faqat fade) → **Static** (qimirlamaydi). Ikkita lead bo'lsa, bu ierarxiya xatosi.

Chastota darvozasi: kuniga 100+ marta ishlatiladigan narsada animatsiya yo'q yoki juda qisqa. Kamdan-kam bo'ladigan joyda (onboarding, muvaffaqiyat) "delight" shu yerda.

## 3. Harakat tili (bitta ish = bitta til)

| Xususiyat | Bittasini tanlang |
|---|---|
| Easing oilasi | harakatlarning ~90% uchun bitta egri (ko'pi bilan 2: kirish + chiqish) |
| Asosiy vaqt birligi | masalan 0.4 s; qolganlari uning karralisi |
| O'tish oilasi | masalan faqat match-cut + morf |
| Stagger ritmi | masalan 60 ms, notekis (kamayib boruvchi) |
| Intensivlik budjeti | yo'l ≤ 24px, scale 0.96→1, overshoot ≤ 2% |
| Jimlik | har bir zarbadan keyin ≥ 0.3 s jimlik |

Xarakter tanlanadi va aralashtirilmaydi:

| Xarakter | Davomiylik | Egri | Overshoot |
|---|---|---|---|
| Premium | 350–600 ms | `cubic-bezier(0.4,0,0.2,1)` | 0% |
| Korporativ | 200–400 ms | `cubic-bezier(0.2,0,0,1)` | 0–3% |
| O'yinqaroq | 150–300 ms | `cubic-bezier(0.34,1.56,0.64,1)` | 10–20% |
| Energetik | 100–250 ms | expo-out | 15–30% |

## 4. Easing — rol bo'yicha

| Rol | Easing |
|---|---|
| Kirish | uzun dumli ease-out: `cubic-bezier(0.16,1,0.3,1)`, GSAP `expo.out` / `power4.out` |
| Ekrandagi harakat, kamera | `cubic-bezier(0.77,0,0.175,1)`, `power2.inOut` |
| Chiqish | tezlashuvchi `power3.in` |
| Drawer | `cubic-bezier(0.32,0.72,0,1)` |
| Prujina | damping 0.7–0.85 premium, 0.4–0.6 o'yinqaroq; opacity va rang hech qachon sakramaydi |
| `linear` | faqat aylanish, progress, doimiy tezlik |

UI'da ease-in kirishda hech qachon ishlatilmaydi.

## 5. Vaqt

| Element | Davomiylik |
|---|---|
| Bosish, hover | 100–160 ms |
| Tooltip | 125–200 ms |
| Dropdown | 150–250 ms |
| Modal, drawer, sahifa | 300–500 ms |
| Fokus kirishi | 500–800 ms |

- Chiqish kirishdan 40–50% qisqa: "sekin kel, toza ket".
- Overlap: keyingi element oldingisi 30–50% tugaganda boshlanadi.
- Stagger: harf ~1 kadr, so'z 60–120 ms, ro'yxat 30–80 ms; jami ≤ 300 ms (UI), ≤ 600 ms (hero).
- Bir vaqtda elementlarning ko'pi bilan 1/3 qismi harakatda.

## 6. Sarlavha kirishlari (har ishda boshqacha)

- so'zma-so'z `blur(6px)→0` + opacity, siljishsiz;
- so'zma-so'z och kulrangdan to'q rangga;
- butun qator `blur(8px)→0`;
- mask reveal: `overflow:hidden` + `translateY(110%)→0` (eng premium: qatorma-qator);
- bitta so'z "slot machine" kabi variantlar ichidan aylanib to'xtaydi;
- variable font: `wght`/`wdth` animatsiyasi.

Sarlavha qo'ngandan keyin **jim turadi**. Harakat keyingi elementga, kameraga yoki fonga o'tadi. Faqat ma'no tashiydigan so'zlar harakatlanadi.

## 7. O'tishlar sababli bo'ladi

Ekrandagi obyekt keyingi sahnani "keltirib chiqaradi". 3–5 xilini aralashtiring:
tugma orqali zoom · obyekt dunyoga aylanadi · shakl morfi · natijani keyingi sahnaga olib o'tish · rang oqimi · whip · bosilgan nuqtadan iris (`clip-path: circle()`) · dip cut · blur almashinuvi.

**Premium = bitta obyekt shaklini o'zgartiradi** (tugma pleyerga, ustunlar chiziqqa, karta oynaga). Boshlang'ich holatning xira "arvohi" qoladi. Rasmdan rasmga crossfade har doim arzon ko'rinadi. Grafikda qiymatlar o'zgarmaydi; chiziq chiziladi, paydo bo'lmaydi.

## 8. Qatlamlar va material

- Uch qatlam: **primary** + **secondary** (soya kechikib keladi) + **ambient** (fon hayoti, lekin sarlavhada emas).
- Disney: anticipation (0.97 ga siqilish), squash & stretch, follow-through, egri yo'l.
- `scale(0)` dan emas: `scale(0.95)` + opacity. Popover trigger'dan o'sadi (`transform-origin`).
- transform/opacity'dan tashqari: `filter: blur()` (≤ 20px), `clip-path`, `mask`, `backdrop-filter`, `@property` bilan gradient, SVG chizish, morf, SplitText, View Transitions, scroll-driven `animation-timeline`, shaderlar.

## 9. Matn zarbasi: reveal → hold → exit

Har bir matn zarbasi uch holatga ega. Hold paytida bitta kichik narsa tirik qoladi (progress, kursor, yorug'lik to'lqini), aks holda kadr "o'lik".

Harakat ma'no beradi: ko'tarilish = optimizm · tushish = og'irlik · blur→fokus = kashfiyot · wipe = isbot · type-on = jarayon · tracking kengayishi = hashamat · to'qnashuv = urg'u.

## 10. Video uchun HTML (seek(t) shartnomasi)

- **Bitta soat**: `window.seek(t)` istalgan vaqt uchun aynan o'sha kadrni chizadi.
- `setTimeout`, o'zi yuradigan CSS animatsiya, seed'siz `Math.random`, `Date.now()` yo'q.
- Shriftlar birinchi `seek(0)` dan oldin yuklanadi.
- Loop bo'lsa: oxirgi kadr birinchisiga piksel-piksel teng.
- Prujina yopiq formula bilan; nishon o'zgarsa, prujinalar yig'iladi.
- Ritm: 120 BPM = 500 ms zarba; muhim kadrlar zarbaga tushadi. Musiqasiz: har 500–800 ms da bitta asosiy hodisa.
- Energiya: past boshlanish → o'sish → cho'qqi → tinch yakun. Bitta ishda bitta "voy" moment.
- Renderdan oldin har bir beatdan bittadan kadr olib ko'ring; qo'shnilaridan 3 barobar katta kadr farqi = sakrash xatosi.

## 11. Video brief: 6 tegli qolip

Yangi video so'ralganda avval o'zingiz uchun shu brief'ni yozing:

1. `<inputs>`: foydalanuvchidan nima kerak (brend, rasmlar, musiqa BPM, rang).
2. `<direction>`: bitta nomli g'oya; har sahna oldingisidan yasaladi; bitta shrift, ≤ 3 rang, bitta kamera tili; **taqiqlar ro'yxati nomma-nom**.
3. `<structure>`: beat panjarasi; har beatda nimadir sodir bo'ladi; birinchi takt ilmoq, oxirgi takt eng kuchli lahza.
4. `<build>`: texnika (seek(t), prujina, motion blur, musiqa tahlili, −14 LUFS).
5. `<gotchas>`: ma'lum tuzoqlar (kattalashadigan matnda `will-change` yo'q, loop'da kursor holati ham teng).
6. `<start>`: avval konsepsiya + beatma-beat storyboard, keyin qurish va MP4.

## 12. Ovoz (diktor)

- Har qanday TTS xizmati yoki mahalliy model: WAV, 48 kHz.
- Loudness: ijtimoiy tarmoq uchun −16…−14 LUFS, true peak ≤ −1 dBTP.
- Jim yozuv bo'lsa: highpass 70 Hz → kompressor → gain → limiter (oddiy gain clipping beradi).
- Ovozdagi urg'uli so'z animatsiyaning qo'nish kadriga tushadi.
- Pullik generatsiyadan oldin narxni ayting va ruxsat so'rang. Ovozni faqat egasining roziligi bilan klonlang.

## 13. Sifat poli

- `prefers-reduced-motion`: kamroq va yumshoqroq (siljish yo'q, opacity qoladi), nol emas.
- Hover faqat `@media (hover:hover) and (pointer:fine)`.
- Tez-tez ishga tushadigan narsalarda keyframe emas, transition (to'xtatib qayta yo'naltiriladi).
- Faqat `transform/opacity/clip-path/filter`; `width/height/top/left` emas.
- Soniyasiga ≤ 3 chaqnash. Ovozsiz ham tushunarli. 9:16 da xavfsiz zonalar.
- Tekshirish: sekin (2–5×) ijro, kadrma-kadr skrinshot.

## 14. Qaysi skill qachon

| Vazifa | Skill |
|---|---|
| UI animatsiyasi, his | `animate`, `emil-design-eng`, `choreograph`, `review-animations`, `improve-animations` |
| Dizayn yo'nalishi | `impeccable`, `frontend-design`, `design-taste-frontend` |
| Taymlayn, scroll, SVG, matn | `gsap-core`, `gsap-timeline`, `gsap-scrolltrigger`, `gsap-plugins` |
| Zamonaviy CSS | `modern-web-guidance` |
| 3D, shader | `threejs-*` |
| HTML → MP4 video | `hyperframes` (+ `hyperframes-cli`, `hyperframes-registry`, `media-use`) |
| React video | `remotion-video`, `cinetic`, `product-film` |
| Harakat tili, kompozitsiya | `motion-art-direction`, `animation-principles`, `shot-composition`, `motion-graphics-direction` |
| Matn animatsiyasi | `kinetic-typography`, `title-kinetic-typography`, `title-sequence-3d` |
| Logo, chart, explainer | `logo-animation`, `animated-chart`, `vox-explainer`, `milestone-reveal` |
| Lottie, Manim | `text-to-lottie`, `lottie-bodymovin`, `manim-composer` |
| Generativ san'at | `algorithmic-art`, `generative-film`, `p5-paint-animation` |
| Brief yozish | `motion-brief-writer`, `motion-prompt-writer`, `brand-intake` |
| Reel, shorts, montaj | `ghost-editor`, `claude-shorts`, `shorts`, `ffmpeg`, `video-edit` |
| Personaj | `svg-character-animation`, `character-rigging`, `pose-library-design` |

Vosita tanlash zanjiri: CSS transition → `@starting-style` → CSS keyframes → WAAPI → GSAP → Motion (React) → Three.js → HyperFrames / Remotion (MP4) → p5.js.
