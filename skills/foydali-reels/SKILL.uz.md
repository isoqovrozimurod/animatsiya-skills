> O'zbekcha asl matn. Agent o'qiydigan asosiy fayl: `SKILL.md` (inglizcha).
> Original Uzbek text. The file agents read is `SKILL.md` (English).
>
> **Tavsif / Description:** foydali.dev Instagram Reels formulasi: 3 soniyalik ilmoq, 5 format (funksiya, qoida, zanjir, AI dialog, UI qadamlar), karaoke va dialog titr, HUD, sababli o'tishlar, CTA, ovoz. AI va texnologiya bo'yicha o'zbekcha 9:16 video qilishda o'qing.

# foydali.dev Reels formulasi

Bu skill foydali.dev Instagram blogi uchun qisqa video (Reels) tayyorlash qoidalari. U beshta namuna videoning kadrma-kadr tahlilidan olingan:
- **v1**: 2.5D motion grafika, 11 bob × 4 s (qoida, xavf);
- **v2**: telefon va ilova funksiyalarini ko'rsatish, 2 bob;
- **v3**: 3D kesma diorama, "muammo → yechim" zanjiri;
- **v4**: 3D personaj va AI-shar murabbiy dialogi, yorug'lik kim gapirayotganini bildiradi, natija lahzasi, halqa yakun;
- **v5**: och rangli UI qo'llanma, 7 qadam, bitta blur-fokus harakat tili, musiqasiz, kalit so'zli CTA.

Har yangi Reels'da avval shu skillni o'qing. Keyin:
- `animatsiya-qoidalari` (harakat qoidalari);
- `hyperframes` (`references/types/vertical.md` va `explainer.md`);
- 3D bo'lsa `3d-explainer-reels`.

To'liq tahlillar va kadrlar muallif kompyuterida saqlanadi, bu repoga kiritilmagan.

## 1. Blog

- **Profil**: @foydali.dev. Mavzu: AI, texnologiya, digital. Bio g'oyasi: "Bilimni imkoniyatga aylantir!"
- **Auditoriya**: o'zbek tilida so'zlashuvchi, telefon va AI dan foydalanadigan yoshlar. Ular amaliy narsani qadrlaydi: "buni hozir telefonimda qila olaman".
- **Til**: o'zbek lotin. Ekrandagi matnda `oʻ`, `gʻ` uchun U+02BB `ʻ`, tutuq belgisi uchun U+02BC `ʼ` ishlatiladi. Shrift bu belgilarni ko'rsatishini tekshiring. Murojaat "siz" bilan.
- **Brend**: to'q fon (#070B1A atrofida), elektr ko'k (#2F6BFF), binafsha (#7C3AED), moviy aksent (#22D3EE). Logotip: neon halqadagi "F". Har videoda bitta brend chizig'i yetarli (handle yoki yakuniy karta). Logotip bilan intro qilinmaydi.
- **Taqiqlangan**: namuna mualliflarining nomi, handle'i, futbolka yozuvi, avatarini ko'chirish; to'qima statistika, soxta followers soni, soxta sharhlar. Raqam faqat haqiqiy manbadan olinadi.

## 2. Beshta format: mavzuga qarab bittasini tanlang

| Format | Qachon | Davomiylik | Asosi |
|---|---|---|---|
| **A. "N ta yashirin funksiya"** | Telefon, ilova, AI vosita, sozlama, lifehack | 45–70 s | v2 |
| **B. "Qoida / xavf / afsona"** | Qoida, jarima, xato, afsonani buzish, statistika | 35–50 s | v1 |
| **C. "Muammo → yechim zanjiri"** | Jarayon, tizim, "qanday ishlaydi", qurilish | 60–150 s | v3 (3D) |
| **D. "AI murabbiy dialogi"** | "AI bilan X qilish": bot, sayt, avtomatlashtirish; boshlovchi uchun qo'rqinchli mavzu | 60–75 s | v4 (3D yoki 2.5D) |
| **E. "N qadamda qo'llanma"** | Ilova, terminal yoki AI vositada aniq ish tartibi; tez va arzon video | 35–45 s | v5 (UI maketlar) |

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

### D. "AI murabbiy dialogi" (v4)

Ikki qahramon bor: **o'quvchi** (odam) va **AI** (nurli shar yoki boshqa belgi). Ular gaplashadi, AI yo'l ko'rsatadi, ishni o'quvchi o'zi bajaradi.

| Akt | Vaqt (75 s da) | Nima bo'ladi |
|---|---|---|
| Ilmoq | 0–3 s | 3 qatorli savol-sarlavha ("…bilmaysizmi?") va o'quvchining e'tirozi ("Bu men uchun emas!") |
| ⚡ | ~3 s | Kichik chaqnash, AI paydo bo'ladi |
| Murabbiy | 3–12 s | AI: "Shoshilma." O'quvchi muammoni aytadi |
| Yechim va sabab | 12–23 s | "Bilish shart emas, men yordam beraman" + **shaxsiy sabab** (yaqin odam, do'kon, ish) |
| ⚡ | ~23 s | Chaqnash va zarracha portlashi, dunyo almashadi |
| Qadamlar | 23–35 s | 3 qadam, tepada qadam paneli; har qadam musiqa zarbida almashadi |
| ⚡ → qora | ~35 s | Eng katta harakat (tugma bosish), keyin 0,5 s qora ekran va jimlik |
| **Natija** | 36–38 s | Aniq, ko'rinadigan natija: bildirishnoma, tushgan buyurtma, ishlagan fayl |
| Ma'no | 38–48 s | "Ishladi?!" va "Bu — sening ishing, men yo'l ko'rsatdim" |
| Burilish | 48–54 s | Yorug'lik rangi o'zgaradi, to'rtinchi devor buziladi: "Keyingisini ular tanlaydi" (tomoshabin) |
| Challenge | 54–61 s | "Izohga yozing: qanday X kerak?" |
| CTA va halqa | 61–75 s | Obuna yoki Telegram, oxirgi kadr birinchi sahnaga qaytadi |

- **Yorug'lik kim gapirayotganini ko'rsatadi.** O'quvchi gapirganda sovuq ko'k (#2F6BFF oilasi), AI gapirganda yoki harakat qilganda AI rangidagi yorug'lik yuzga tushadi. Burilish lahzasida binafsha (#7C3AED). AI rangi: binafsha yoki foydalanuvchi tasdiqlagan bitta iliq aksent (v4 da to'q sariq #F09673). Iliq aksent brendga hali qo'shilmagan, avval so'rang.
- Titr "Dialog" uslubida (§6).
- Personaj va AI-shar 3D'da: `3d-explainer-reels` §13.
- Soxta izoh yoki layk raqamlari ko'rsatilmaydi (v4 dagi to'qima izohlar takrorlanmaydi).

### E. "N qadamda qo'llanma" (v5)

| Bo'lak | Vaqt (41 s da) | Nima bo'ladi |
|---|---|---|
| Ilmoq | 0–5 s | "X bilan Y" sarlavha (bitta so'z brend rangida) + jarayonning mini-demosi (masalan timeline'da jim qism kesiladi) + katta "7 qadam" |
| Qadamlar | 5–32 s | Har qadam 2,5–6,5 s (o'rtacha 3,9 s): "N-QADAM" yorlig'i, 2 so'zli fe'l sarlavha ("Claude'ni **oching**"), bitta UI maketi |
| Bonus | 32–35 s | "Yoqmadimi? Qayta so'rang": tuzatish ham oson ekanini ko'rsatadi |
| Saqlash | 35–36 s | "Saqlab qo'ying", xatcho'p ikonkasi to'ladi |
| CTA | 36–41 s | "Izohga **KALIT** deb yozing": katta tugma + nima yuborilishi chiplari ("Ikkalasini DM'ga yuboraman") |

- UI maketlari: terminal oynasi, qoidalar kartasi, fayl kartalari, papka ro'yxati, progress halqasi, telefon, chat pufagi (§7).
- Butun video **bitta harakat tilida**: blur-fokus (§8).
- Tepada N bo'lakli progress chizig'i, har qadamda bittasi to'ladi.
- Musiqasiz bo'lishi mumkin: o'qituvchi ohangi, diqqat so'zda. Unda qadam almashishi ovozdagi pauzaga qo'yiladi (§9).
- Rang: v5 ning krem va terrakota palitrasi **ko'chirilmaydi** (begona brendga o'xshaydi). foydali.dev to'q fonida, brend ranglarida yasaladi.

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
- **Jimlik yo'q**: diktor ovozi uzluksiz, 0.3 s dan uzun pauza yo'q. Ikki istisno bor:
  - format E: qadamlar orasida 0,3–0,6 s pauza bor, o'tish shu pauzaga tushadi;
  - natija lahzasidan oldin ataylab 0,5 s qora ekran va jimlik (format D).
- **Natija lahzasi**: va'da qilingan narsa ekranda haqiqatan ko'rinadi (bildirishnoma keladi, fayl ochiladi, raqam o'zgaradi). Undan oldin 2–3 s riser, eng baland nuqtada chaqnash, keyin jimlik va natija.
- **Yakun boshiga qaytadi** (callback), oxirgi kadr qayta ko'rishga undaydi. v4 da oxirgi chaqnash videoni birinchi sahnaga qaytaradi: video halqa bo'ladi.
- **Izohga undash**: to'rtinchi devorni buzib ("hozir bizni ko'rib turganlar"), keyin aniq savol ("qanday bot kerak?") yoki kalit so'z ("izohga KALIT deb yozing"). Izoh kartalarida faqat haqiqiy izohlar yoki raqamsiz, "namuna" deb belgilangan kartalar bo'ladi.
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

Har videoda bitta uslub ishlatiladi:

| | "Toza" (v2) | "Qalin" (v3) | "Dialog" (v4) |
|---|---|---|---|
| Qachon | Texnologiya, ilova, to'q fon; format E | 3D sahna, yorqin va rang-barang fon | Ikki gapiruvchi (format D) |
| Shrift | Qalin grotesk, 60–72 px | Juda qalin (800–900), 64–76 px | Juda qalin, katta harflar (Montserrat ExtraBold/Black uslubi), 60–70 px |
| Fon | Yo'q | Yo'q. 6–8 px qora kontur + yumshoq soya | Yo'q. Yumshoq soya. Ustida kichik to'q pill: "● SIZ" yoki "● AI" (18–20 px, keng harf oralig'i) |
| Karaoke | Kelayotgan so'z kulrang (40%), aytilgani oq. Format E da so'z 0,15 s blur-in bilan chiqadi | Hammasi oq, aytilayotgan so'z to'q sariq yoki brend rangida | Qolgan so'zlar oq, faol so'z **gapiruvchi rangida**: odam moviy (#22D3EE oilasi, v4 da #88E2F4), AI o'z rangida (v4 da #F09673) |
| Kalit so'z | Bob rangida (moviy, sariq) | — | Gapiruvchi rangida |

Dialog titri v4 da butun video davomida bir joyda turadi: kadr balandligining ~67% ida (1080×1920 da y ≈ 1290, titr zonasi ichida). Gapiruvchi pill undan ~40 px yuqorida. Kamera yuzni titr ustiga joylaydi.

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

v4 va v5 dan qo'shilgan komponentlar:

| Komponent | Ko'rinishi | Animatsiya |
|---|---|---|
| **Qadam paneli** (v4) | Tepada 3 ta chip qatori: "1 TOKEN", "2 KOD", "3 ISHGA", har birida kichik izoh | Holatlar: kutilmoqda (xira), faol (brend rangi + nur), bajarildi (yashil ✓). Almashish **musiqa zarbida**. Panel 0,2 s blur-in bilan kiradi |
| **Progress segmentlari** (v5) | Eng tepada N ta ingichka bo'lak | Har qadam boshlanganda bittasi to'ladi |
| **Qadam sarlavhasi** (v5) | "1-QADAM" kichik rangli katta harflar + 2 so'zli fe'l sarlavha, bir so'z brend rangida | Blur-fokus bilan kiradi |
| **Terminal oynasi** (v5) | To'q oyna, 3 nuqta, sarlavhada papka nomi, monospace matn | Belgima-belgi yozish **30 belgi/s** (har kadrda 1), kursor. Javob qatorlari blur-in bilan |
| **Qoidalar kartasi** (v5) | Rangli shapka + ✓ qatorlar | Qatorlar ovozga mos ketma-ket (~0,3 s oraliq) |
| **Referens kartalari** (v5) | 3 ta qiyshiq video karta yelpig'ich bo'lib turadi | O'ngdan siljib, burilib kiradi, har biri 0,2–0,27 s, **0,27 s** oraliq bilan |
| **Progress halqasi** (v5) | Katta foiz + halqa, ostida ✓ ro'yxat | 0 → 100% ~1,5 s `power2.inOut`, keyin raqam ✓ belgiga almashadi; ro'yxat qatorlari foizga mos belgilanadi |
| **Izoh kartalari** (v4) | To'q shisha karta: avatar harfi, ism, matn, layk | 0,2 s blur-in, 0,4 s oraliq. **Faqat haqiqiy izohlar**; raqam bo'lsa, haqiqiy |
| **Kalit so'z CTA** (v5) | "Izohga yozing" + katta rangli tugma (KALIT) + 2 ta chip (nima yuboriladi) + izoh qatori | Tugma 0,2 s blur-in va kichik masshtab, rangli yumshoq soya; chiplar 0,4 s keyin. Telegram lead-magnetiga ulanadi |
| **Xatcho'p** (v5) | "Saqlab qo'ying" + ikonka | Bo'sh kontur → to'la rang (0,2 s) |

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
| Akt chegarasi, "dunyo almashadi" (format D) | **Rangli chaqnash** (pastda), kerak bo'lsa zarracha portlashi bilan |
| Bir xil uslubdagi qadamlar (format E) | **Blur-fokus almashish** (pastda), butun videoda bitta |

**Rangli chaqnash** (v4 dan o'lchangan). Oq emas, sahna yorug'ligiga mos rang. v4 da shaftoli #C5A595, `screen` aralashma, 70–90%, rasm ostidan ko'rinib turadi. Videoda ko'pi bilan 3–4 marta, faqat aktlar chegarasida:
- kichik (kesimni yashiradi): 0→1 2 kadr, ushlab turish 3 kadr, 1→0 2 kadr (jami 0,23 s);
- dunyo almashishi: 0,4 s chaqnash + 0,4 s zarracha portlashi (yorug' iplar markazdan tarqalib so'nadi);
- eng katta lahza: 1 kadrda 0→1, 8 kadr ushlab turish, 6 kadrda qoraga, keyin 0,5 s qora ekran va jimlik, so'ng natija.

**Blur-fokus almashish** (v5 dan o'lchangan). Overshoot ham, sakrash ham yo'q:
- chiqish: `blur 0→8px`, `opacity 1→0`, 0,27 s;
- kirish: `blur 12px→0`, `opacity 0→1`, `y 10→0`, 0,2 s, `power2.out`;
- ikkalasi ~0,13 s ustma-ust tushadi, jami ~0,4 s;
- kartalar va ro'yxat qatorlari shu harakatda 0,27–0,3 s oraliq bilan kiradi.
- GSAP `filter: blur()` tween'i deterministik, render uchun xavfsiz.

**Joylash**:
- Musiqa bo'lsa, qadam yoki bob almashishi musiqa zarbiga tushadi. v4 da 120 BPM, qadamlar 25,02 / 27,02 / 31,02 s da.
- Musiqasiz (format E) almashish ovozdagi pauza boshlanganidan 0,2–0,4 s keyin bo'ladi. Pauzalar `silencedetect=n=-40dB:d=0.25` bilan topiladi.

## 9. Ovoz

- **Diktor**: NeuronAI o'zbek ovozlari. Generatsiyadan oldin narxni ayting va ruxsat so'rang: 0.3 so'm/belgi, 60 s ≈ 900–1100 belgi.
- **Temp**: 60 s da 140–170 so'z. Jumlalar qisqa, har jumla bitta fikr.
- **Loudness**: yakuniy miks −14 LUFS, true peak ≤ −1 dBTP.
- **Musiqa foni** ovozdan 18–22 dB past, butun video bo'yi uzluksiz. Oxirida 1–2 s da fade.
  - Format D: musiqa aktlarga bo'linadi: tinch kirish, qadamlarda ritmli "build" (v4 da 120 BPM), natijadan oldin 2–3 s **riser**, natijada jimlik va bildirishnoma "ding"i, keyin bayram qismi, burilishda past va sirli tovush.
  - Format E: musiqasiz bo'lishi mumkin (v5). Ovoz aniq va tez, pauzalar 0,3–0,6 s.
- **SFX** (ovoz ustida +3…6 dB, fondan baland):
  - o'tishda whoosh;
  - chipga pop;
  - hisoblagichga tick;
  - muhrga zarba;
  - bosishga click;
  - CTA'da "ding".
- Bir xil SFX'ning 2–3 varianti almashtirib ishlatiladi.

## 10. Ish tartibi

1. **Mavzu va format** (A, B, C, D yoki E). Bitta jumlada va'da: "Tomoshabin oxirida nimani biladi yoki qila oladi?"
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
- [ ] Format D: titr va yorug'lik rangi gapiruvchiga mos; natija lahzasi aniq ko'rinadi; chaqnash ≤ 4 marta va faqat akt chegarasida
- [ ] Format E: bitta harakat tili (blur-fokus); qadam almashishi pauza yoki zarbga tushadi; progress segmentlari qadamlar soniga teng
- [ ] Izoh kartalari va layk raqamlari haqiqiy (yoki raqamsiz "namuna" deb belgilangan)
