---
name: foydali-reels
description: "foydali.dev Instagram Reels formulasi: 3 soniyalik ilmoq, bob tuzilishi, karaoke titr, HUD, sababli o'tishlar, CTA, ovoz. AI va texnologiya bo'yicha o'zbekcha 9:16 video qilishda o'qing."
license: MIT
metadata:
  author: isoqovrozimurod
  source: https://github.com/isoqovrozimurod/animatsiya-skills
---

# foydali.dev Reels formulasi

Bu skill foydali.dev Instagram blogi uchun qisqa video (Reels) tayyorlash qoidalari. U uchta namuna videoning kadrma-kadr tahlilidan olingan:
- **v1**: 2.5D motion grafika, 11 bob × 4 s (qoida, xavf);
- **v2**: telefon va ilova funksiyalarini ko'rsatish, 2 bob;
- **v3**: 3D kesma diorama, "muammo → yechim" zanjiri.

Har yangi Reels'da avval shu skillni o'qing. Keyin:
- `animatsiya-qoidalari` (harakat qoidalari);
- `hyperframes` (`references/types/vertical.md` va `explainer.md`);
- 3D bo'lsa `3d-explainer-reels`.

To'liq tahlillar foydalanuvchi kompyuterida: `T:\Claude\Skil\Animatsiya\namuna-tahlil\` (`NAMUNA-V1-TAHLIL.md`, `NAMUNA-V2-V3-TAHLIL.md`, kadrlar).

## 1. Blog

- **Profil**: @foydali.dev. Mavzu: AI, texnologiya, digital. Bio g'oyasi: "Bilimni imkoniyatga aylantir!"
- **Auditoriya**: o'zbek tilida so'zlashuvchi, telefon va AI dan foydalanadigan yoshlar. Ular amaliy narsani qadrlaydi: "buni hozir telefonimda qila olaman".
- **Til**: o'zbek lotin. Ekrandagi matnda `oʻ`, `gʻ` uchun U+02BB `ʻ`, tutuq belgisi uchun U+02BC `ʼ` ishlatiladi. Shrift bu belgilarni ko'rsatishini tekshiring. Murojaat "siz" bilan.
- **Brend**: to'q fon (#070B1A atrofida), elektr ko'k (#2F6BFF), binafsha (#7C3AED), moviy aksent (#22D3EE). Logotip: neon halqadagi "F". Har videoda bitta brend chizig'i yetarli (handle yoki yakuniy karta). Logotip bilan intro qilinmaydi.
- **Taqiqlangan**: namuna mualliflarining nomi, handle'i, futbolka yozuvi, avatarini ko'chirish; to'qima statistika, soxta followers soni, soxta sharhlar. Raqam faqat haqiqiy manbadan olinadi.

## 2. Uchta format: mavzuga qarab bittasini tanlang

| Format | Qachon | Davomiylik | Asosi |
|---|---|---|---|
| **A. "N ta yashirin funksiya"** | Telefon, ilova, AI vosita, sozlama, lifehack | 45–70 s | v2 |
| **B. "Qoida / xavf / afsona"** | Qoida, jarima, xato, afsonani buzish, statistika | 35–50 s | v1 |
| **C. "Muammo → yechim zanjiri"** | Jarayon, tizim, "qanday ishlaydi", qurilish | 60–150 s | v3 (3D) |

### A. "N ta yashirin funksiya" (v2)

| Bo'lak | Vaqt | Nima bo'ladi |
|---|---|---|
| Ilmoq | 0–4 s | Asosiy obyekt (telefon, ilova ikonkasi) + katta raqam "2" + har funksiya nomi chip bo'lib chiqadi. Savol: "…borligini bilarmidingiz?" |
| Teaser | 4–13 s | Har funksiyaning natijasi 3–5 s da ko'rsatiladi. Nima qilishi ko'rinadi, qanday yoqilishi hali aytilmaydi |
| Bob kartasi | 2–2.5 s | Fonda konturli katta "01", pill "1-FUNKSIYA", tor qalin sarlavha |
| Demo | 10–15 s | Haqiqiy ekran telefon maketida. Yo'l chiplari (breadcrumb), bosish doiralari, tumbler yonadi |
| Keyingi bob | … | Boshqa rang dunyosi, boshqa o'tish |
| Xulosa | 4–5 s | Rangli fonda kinetik matn: butun foydani bir gapda aytadi |
| CTA | 5–8 s | Profil kartasi + "Follow" |

### B. "Qoida / xavf / afsona" (v1)

- 8–11 bob, har biri ~4 s, har bobda 2–3 so'zli sarlavha. Sarlavha ikki rangda: oq + bob rangi.
- Tartib: ilmoq (tahdid) → dalil (rasmiy manba) → mexanizm → oqibat 1 → oqibat 2 → aniq raqam → afsonani buzish → yechim → amaliy qadam (haqiqiy ekran) → CTA.
- Tepada bo'lakli progress bar.

### C. "Muammo → yechim zanjiri" (v3)

- Bitta dunyo, har yechim unda qoladi va dunyo yig'ilib boradi.
- Har halqa 6–15 s va bir xil og'zaki formulada:
  - **"Lekin …"**: yangi muammo, birinchi so'z rangli;
  - **"Shuning uchun …"**: yechim;
  - **"Mana bu… [nomi]"**: yechim nomi yorliq bilan ochiladi.
- Oxirida tizim sxemasi (egri strelkalar aylanasi) va sarlavhaga qaytish: "Bularning hammasi… [ilmoqdagi va'da]".
- 3D texnikasi: `3d-explainer-reels`.

## 3. Birinchi 3 soniya

- Logotip, salom va "bugun gaplashamiz" bo'lmaydi. Birinchi kadrdayoq asosiy obyekt va savol yoki va'da turadi.
- Ilmoq turlari:
  - savol ("…borligini bilarmidingiz?");
  - katta va'da ("Bitta chuqurdan — butun ferma");
  - tahdid ("Bu xato akkauntingizni yopadi");
  - raqam ("2 ta funksiya", "30 kunda 10 ta").
- Va'daning tasviri ham ko'rinadi: chiplar ro'yxati, yakuniy natija yoki raqam.
- Birinchi kadr qora yoki bo'sh bo'lmaydi. U muqova (cover) bo'lishi ham mumkin.
- Ilmoq ostidagi titr 1–2 s ichida to'liq o'qiladi.

## 4. Ushlab turish (retention) mexanikasi

- **Ritm**: har 0.5–1 s da ekranda nimadir o'zgaradi (so'z, chip, raqam, kamera). Har 3–8 s da yangi fikr.
- **Ochiq halqa**: "ikkinchisi esa…", "Lekin…", "bu hali yarmi". Har javob yangi savol ochadi.
- **Qayerdaligini ko'rsatish**: bob yorlig'i ("● 01 · NOMI"), progress bar yoki yo'l chiplari.
- **Jimlik yo'q**: diktor ovozi uzluksiz, 0.3 s dan uzun pauza yo'q.
- **Yakun boshiga qaytadi** (callback), oxirgi kadr qayta ko'rishga undaydi.
- **Yuborish (send) sababi**: "Buni do'stingizga yuboring", foydali ro'yxat va saqlashga arziydigan qadamlar.

## 5. Kadr tuzilishi (1080×1920)

| Zona | Joy | Nima turadi |
|---|---|---|
| Yuqori xavfsiz chiziq | y 0–200 | Hech narsa muhim emas (IG sarlavhasi) |
| Bob yorlig'i va handle | y 200–260 | "● 01 · NOMI" chapda, handle o'ngda, 22–26 px |
| HUD chiplari | y 280–420, markazda | Hisoblagich, holat, vaqt |
| Asosiy obyekt | y 420–1150 | Telefon, 3D sahna, karta |
| Titr | y 1150–1350 | 1–2 qator |
| Pastki xavfsiz zona | y 1500–1920 | Faqat fon (IG tugmalari, izoh) |
| O'ng chet | x 960–1080 | Muhim matn yo'q (like, comment tugmalari) |

Hamma matn 80% title-safe ichida. v2 dagidek 4 burchakdagi vizir burchaklari kamera yoki telefon mavzusida yaxshi ishlaydi.

## 6. Titr

Har videoda ikki uslubdan bittasi ishlatiladi:

| | "Toza" (v2) | "Qalin" (v3) |
|---|---|---|
| Qachon | Texnologiya, ilova, to'q fon | 3D sahna, yorqin va rang-barang fon |
| Shrift | Qalin grotesk, 60–72 px | Juda qalin (800–900), 64–76 px |
| Fon | Yo'q | Yo'q. 6–8 px qora kontur + yumshoq soya |
| Karaoke | Kelayotgan so'z kulrang (40%), aytilgani oq | Hammasi oq, aytilayotgan so'z to'q sariq yoki brend rangida |
| Kalit so'z | Bob rangida (moviy, sariq) | — |

Qoidalar:
- 1–3 so'zlik bo'laklar, ko'pi bilan 2 qator, qatorda 20–26 belgi.
- So'z vaqtlari ovozdan olinadi (TTS vaqtlari yoki STT). Taxminiy vaqt ishlatilmaydi.
- Kalit so'z bu raqam, nom, harakat fe'li yoki inkor ("yo'q", "ochilmaydi"). Har bo'lakda ko'pi bilan bitta.
- Titr obyektni yopmaydi. Obyekt pastga tushsa, titr ko'tariladi.

## 7. Grafik komponentlar

Har biri HyperFrames'da alohida, qayta ishlatiladigan blok bo'lib yasaladi.

| Komponent | Ko'rinishi | Animatsiya |
|---|---|---|
| **HUD chip** | Kichik izoh + katta qiymat + ikonka, yumaloq to'rtburchak | Pop-in 0.25 s; qiymat sanaladi; rang holatga qarab almashadi |
| **Holat chipi** | "✕ Ochilmaydi" qizil, "✓ Yoqildi" yashil | Muhr kabi tushadi (scale 1.15→1, 0.2 s) |
| **Vaqt chipi** | To'q pill + ikonka: "⏩ 28 kundan keyin", "☀ Ertasi kuni" | Fade + 8 px tushish |
| **Yorliq (callout)** | Pill, katta harflar + ingichka chiziq + obyektdagi yorug' nuqta | Nuqta → chiziq chiziladi → pill ochiladi; obyekt bilan birga yuradi |
| **Yo'l chiplari** | "Sozlamalar → Kamera → …" | Har bosishda yangi chip o'ngdan qo'shiladi, faoli to'q rangda |
| **Bosish doirasi** | Oq yarim shaffof doira | 0.9→1.0 bosish, keyin halqa tarqaladi |
| **Funksiya chiplari** | Ikonka + nom | Obyekt atrofida stagger bilan, 80 ms |
| **Bob kartasi** | Konturli ulkan raqam + pill + tor qalin sarlavha | Sarlavha blur→aniq yoki lupa bilan aniqlashadi |
| **Xulosa stack** | Rangli fon, katta tor harflar | Qatorlar yuqoriga suriladi, eskisi xiralashadi, oxirgisi eng katta |
| **Telefon maketi** | Haqiqiy ekran yozuvi ichida | 3D qiyalik bilan kirib, prujina bilan to'xtaydi; kerak joyga zoom |
| **O'lcham chiziqlari** | "30 sm" texnik chizma | Chiziq chiziladi, raqam chiqadi |
| **Profil CTA** | Avatar, @foydali.dev, Follow tugmasi | Kartaga morf → elementlar ketma-ket → Follow → Following + halqa |

Ranglar ma'no beradi: qizil = xavf yoki xarajat, yashil = foyda yoki bepul, ko'k = suv yoki ma'lumot, to'q sariq = issiqlik yoki ogohlantirish, kulrang = vaqt.

## 8. O'tishlar: mavzu sabab bo'ladi

Bitta videoda 3–5 xil o'tish ishlatiladi. Bir xil o'tish ketma-ket ikki marta kelmaydi. 0.1 s dan uzun bo'sh kadr bo'lmaydi.

| Mavzu | O'tish |
|---|---|
| Kamera, foto | Linzaga uchib kirish, diafragma yopilib ochilishi |
| Ovoz, vibratsiya, musiqa | Tekis chiziq to'lqinga aylanadi |
| Ekran, ilova | iOS push (yangi ekran o'ngdan), telefon kadrni to'ldiradi |
| Signal, impuls, tugma | Obyekt markazidan doira o'sib, keyingi sahna rangini beradi |
| Ma'lumot, kod, AI | Skaner chizig'i, CRT chiziqlari, piksel yoyilishi |
| Pul | Tanga aylanib, keyingi sahna tangadan ochiladi |
| Vaqt | Soat mili wipe, kun → tun yorug'ligi |
| Bildirishnoma, karta | Karta ajralib, keyingi sahna kartasiga morf |
| 3D dunyo | Uzluksiz kamera harakati (kesishsiz), ichiga kirish, yuqoriga ko'tarilish |

## 9. Ovoz

- **Diktor**: NeuronAI o'zbek ovozlari. Generatsiyadan oldin narxni ayting va ruxsat so'rang: 0.3 so'm/belgi, 60 s ≈ 900–1100 belgi.
- **Temp**: 60 s da 140–170 so'z. Jumlalar qisqa, har jumla bitta fikr.
- **Loudness**: yakuniy miks −14 LUFS, true peak ≤ −1 dBTP.
- **Musiqa foni** ovozdan 18–22 dB past, butun video bo'yi uzluksiz. Oxirida 1–2 s da fade.
- **SFX** (ovoz ustida +3…6 dB, fondan baland):
  - o'tishda whoosh;
  - chipga pop;
  - hisoblagichga tick;
  - muhrga zarba;
  - bosishga click;
  - CTA'da "ding".
- Bir xil SFX'ning 2–3 varianti almashtirib ishlatiladi.

## 10. Ish tartibi

1. **Mavzu va format** (A, B yoki C). Bitta jumlada va'da: "Tomoshabin oxirida nimani biladi yoki qila oladi?"
2. **Ssenariy** o'zbekcha, bo'lakma-bo'lak: har bo'lakda ovoz matni, ekranda nima, kalit so'z, o'tish. Ilmoq va yakunni alohida tekshiring.
3. **Brief**: `animatsiya-qoidalari` dagi 6 tegli qolip, taqiqlar ro'yxati bilan.
4. **Dalil materiali**: haqiqiy ekran yozuvlari (foydalanuvchidan so'raladi yoki birga yoziladi), haqiqiy raqam va manbalar.
5. **Ovoz**: ruxsat bilan NeuronAI'da yaratiladi → so'z vaqtlari.
6. **Qurish**: HyperFrames, 1080×1920, 30 fps. Har bob alohida kompozitsiya. Komponentlar o'zgaruvchi bilan beriladi.
7. **Tekshirish**: `check`, har bobdan va har o'tishdan snapshot, ovozsiz ko'rib chiqish.
8. **Render** → loudness o'lchash → muqova kadri.
9. **Post matni**: birinchi qatorda ilmoq, 3–5 qatorda foyda, savol bilan tugaydi. Saqlash yoki yuborishga chaqiradi. 3–5 ta mavzuli hashtag.

## 11. Tayyorlikni tekshirish

- [ ] 0–3 s: obyekt + savol yoki va'da; logotip intro yo'q
- [ ] Har 0.5–1 s da o'zgarish bor; 1 s dan uzun "o'lik" kadr yo'q
- [ ] 3–5 xil o'tish, hammasi mavzudan kelib chiqqan
- [ ] Titr so'zma-so'z, vaqtlari ovozga mos, kalit so'zlar rangli
- [ ] Hamma matn xavfsiz zonada; IG tugmalari hech narsani yopmaydi
- [ ] Raqamlar haqiqiy, manbasi bor; soxta UI ma'lumoti yo'q
- [ ] Yakun boshiga qaytadi; CTA @foydali.dev
- [ ] −14 LUFS, TP ≤ −1 dBTP; musiqa fon uzluksiz; SFX harakatlarda
- [ ] Ovozsiz ko'rilganda ham tushunarli
- [ ] Namuna mualliflarining brendi yoki nomi hech qayerda yo'q
