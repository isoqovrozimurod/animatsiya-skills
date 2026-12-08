> O'zbekcha asl matn. Agent o'qiydigan asosiy fayl: `SKILL.md` (inglizcha).
> Original Uzbek text. The file agents read is `SKILL.md` (English).
>
> **Tavsif / Description:** foydali.dev Instagram Reels formulasi: 3 soniyalik ilmoq, 7 format (funksiya, qoida, zanjir, AI dialog, UI qadamlar, 3D ishora simulyatsiyasi, slash-buyruq demo), karaoke va dialog titr, HUD, sababli o'tishlar, mavzuga qarab palitra, CTA, ovoz. AI va texnologiya bo'yicha o'zbekcha 9:16 video qilishda o'qing.

# foydali.dev Reels formulasi

Bu skill foydali.dev Instagram blogi uchun qisqa video (Reels) tayyorlash qoidalari. U yettita namuna videoning kadrma-kadr tahlilidan olingan:
- **v1**: 2.5D motion grafika, 11 bob × 4 s (qoida, xavf);
- **v2**: telefon va ilova funksiyalarini ko'rsatish, 2 bob;
- **v3**: 3D kesma diorama, "muammo → yechim" zanjiri;
- **v4**: 3D personaj va AI-shar murabbiy dialogi, yorug'lik kim gapirayotganini bildiradi, natija lahzasi, halqa yakun;
- **v5**: och rangli UI qo'llanma, 7 qadam, bitta blur-fokus harakat tili, musiqasiz, kalit so'zli CTA;
- **v6**: low-poly 3D tungi trassa simulyatsiyasi, har bob bitta ishora, dunyoga bog'langan rangli yorliqlar, savol kartasi CTA;
- **v7**: chat UI ichida slash-buyruq demo, nuqtali eritish, kartadan to'liq ekranga snap, okklyuziya kesimi.

Har yangi Reels'da avval shu skillni o'qing. Keyin:
- `animatsiya-qoidalari` (harakat qoidalari);
- `hyperframes` (`references/types/vertical.md` va `explainer.md`);
- 3D bo'lsa `3d-explainer-reels`.

To'liq tahlillar va kadrlar muallif kompyuterida saqlanadi, bu repoga kiritilmagan.

## 1. Blog

- **Profil**: @foydali.dev. Mavzu: AI, texnologiya, digital. Bio g'oyasi: "Bilimni imkoniyatga aylantir!"
- **Auditoriya**: o'zbek tilida so'zlashuvchi, telefon va AI dan foydalanadigan yoshlar. Ular amaliy narsani qadrlaydi: "buni hozir telefonimda qila olaman".
- **Til**: o'zbek lotin. Ekrandagi matnda `oʻ`, `gʻ` uchun U+02BB `ʻ`, tutuq belgisi uchun U+02BC `ʼ` ishlatiladi. Shrift bu belgilarni ko'rsatishini tekshiring. Murojaat "siz" bilan.
- **Brend**: logotip — neon halqadagi "F". Har videoda bitta brend chizig'i yetarli (handle yoki yakuniy karta). Logotip bilan intro qilinmaydi.
- **Rang brenddan emas, mavzudan**: har Reels palitrasi mavzu, personaj va ssenariydan tanlanadi (§12). Brend ranglari (to'q #070B1A, elektr ko'k #2F6BFF, binafsha #7C3AED, moviy #22D3EE) majburiy emas: ular katalogdagi bitta variant ("Tungi kiber"). Hamma video bitta palitrada bo'lsa, lenta zerikarli bo'ladi.
- **Taqiqlangan**: namuna mualliflarining nomi, handle'i, futbolka yozuvi, avatarini ko'chirish; to'qima statistika, soxta followers soni, soxta sharhlar. Raqam faqat haqiqiy manbadan olinadi.

## 2. Yettita format: mavzuga qarab bittasini tanlang

| Format | Qachon | Davomiylik | Asosi |
|---|---|---|---|
| **A. "N ta yashirin funksiya"** | Telefon, ilova, AI vosita, sozlama, lifehack | 45–70 s | v2 |
| **B. "Qoida / xavf / afsona"** | Qoida, jarima, xato, afsonani buzish, statistika | 35–50 s | v1 |
| **C. "Muammo → yechim zanjiri"** | Jarayon, tizim, "qanday ishlaydi", qurilish | 60–150 s | v3 (3D) |
| **D. "AI murabbiy dialogi"** | "AI bilan X qilish": bot, sayt, avtomatlashtirish; boshlovchi uchun qo'rqinchli mavzu | 60–75 s | v4 (3D yoki 2.5D) |
| **E. "N qadamda qo'llanma"** | Ilova, terminal yoki AI vositada aniq ish tartibi; tez va arzon video | 35–45 s | v5 (UI maketlar) |
| **F. "Ishora / qoida simulyatsiyasi"** | Bir tizimning "tili" yoki qoidalari: signal, holat, ruxsat va taqiq; har qoida bitta ko'rinadigan hodisa | 40–60 s | v6 (3D low-poly sim) |
| **G. "Slash-buyruq demo"** | Bitta vosita ko'p natija beradi: buyruqlar, effektlar, promptlar katalogi | 25–35 s | v7 (UI maket + natija) |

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

- **Yorug'lik kim gapirayotganini ko'rsatadi.** O'quvchi va AI har biri o'z rangida (§12, 3-qadam): ikki tus bir-biridan uzoq, odatda biri sovuq, biri iliq. Gapirayotganning rangidagi yorug'lik yuzga tushadi; burilish lahzasida uchinchi rang. v4 da: odam sovuq ko'k, AI to'q sariq #F09673, burilish binafsha. Ranglar shu videoning palitrasidan olinadi.
- Titr "Dialog" uslubida (§6).
- Personaj va AI-shar 3D'da: `3d-explainer-reels` §13.
- Soxta izoh yoki layk raqamlari ko'rsatilmaydi (v4 dagi to'qima izohlar takrorlanmaydi).

### E. "N qadamda qo'llanma" (v5)

| Bo'lak | Vaqt (41 s da) | Nima bo'ladi |
|---|---|---|
| Ilmoq | 0–5 s | "X bilan Y" sarlavha (bitta so'z aksent rangida) + jarayonning mini-demosi (masalan timeline'da jim qism kesiladi) + katta "7 qadam" |
| Qadamlar | 5–32 s | Har qadam 2,5–6,5 s (o'rtacha 3,9 s): "N-QADAM" yorlig'i, 2 so'zli fe'l sarlavha ("Claude'ni **oching**"), bitta UI maketi |
| Bonus | 32–35 s | "Yoqmadimi? Qayta so'rang": tuzatish ham oson ekanini ko'rsatadi |
| Saqlash | 35–36 s | "Saqlab qo'ying", xatcho'p ikonkasi to'ladi |
| CTA | 36–41 s | "Izohga **KALIT** deb yozing": katta tugma + nima yuborilishi chiplari ("Ikkalasini DM'ga yuboraman") |

- UI maketlari: terminal oynasi, qoidalar kartasi, fayl kartalari, papka ro'yxati, progress halqasi, telefon, chat pufagi (§7).
- Butun video **bitta harakat tilida**: blur-fokus (§8).
- Tepada N bo'lakli progress chizig'i, har qadamda bittasi to'ladi.
- Musiqasiz bo'lishi mumkin: o'qituvchi ohangi, diqqat so'zda. Unda qadam almashishi ovozdagi pauzaga qo'yiladi (§9).
- Rang mavzuga qarab (§12). v5 ning krem va terrakota palitrasi mavzuga mos kelsa ishlatilishi mumkin; faqat begona ilovaning logotipi va interfeysi ko'chirilmaydi.

### F. "Ishora / qoida simulyatsiyasi" (v6)

Bitta 3D dunyo (sodda low-poly), kamera uzluksiz suzadi, **har bob = bitta ishora yoki qoida**. Tomoshabin hodisani ko'radi, keyin uning nomini o'qiydi, keyin oqibatini ko'radi.

| Bo'lak | Vaqt (60 s da) | Nima bo'ladi |
|---|---|---|
| Ilmoq | 0–3 s | Hodisa 3 marta takrorlanadi (v6 da fara 0,6 s oraliqda 3 marta chaqnaydi) + sarlavha kartasi: eyebrow ("TRASSA SIRLARI") + bir so'zi rangli satr |
| Bob | 6–10 s | Eyebrow + ikonka ("→ O'NGGA SIGNAL") → hodisa 3D'da → puls halqa → **2 kadrdan keyin** nomi (pill) → oqibat (yo'lak bo'yog'i, sanovchi chip, banner) |
| Kuchaytirish | bob ichida | Hisoblagich: "1 ta / 2 ta / 3 ta …" — bir xil hodisa ko'payib, ma'nosi o'zgaradi |
| Legend | 3–4 s | Barcha ishoralar chiplari: "x2 = rahmat", "x1 = arzimaydi" |
| Savol CTA | 4–6 s | Oq savol kartasi ("…qaysi birini ko'p uchratasiz?") + "Kommentariyada yozing" + obuna pill |

- AI mavzusiga moslash: "token yo'li" trassasi, agentlar chorrahasi, API so'rovlari oqimi, model "fara"si = diqqat (attention) konusi.
- **Rang = ma'no** (o'lchangan v6 qiymatlari): to'q sariq #ED8526 = hodisa/ishora, qizil #B51E17 (banner #D5231A) = xavf, yashil #2E6C49 / ikonka #31B65A = ruxsat, eyebrow oltin #E9C736. Hodisa rangi shu videoning aksentidan olinadi (§12); qizil = xavf, yashil = ruxsat ma'nosi saqlanadi.
- Fon monoxrom (tun: osmon #040812, asfalt #2D2D32); to'yingan rang faqat chiroq va HUD'da.
- Kamera: orqadan kuzatish yoki 60° yuqoridan; bob ichida kesim yo'q.
- 3D texnikasi (fara konusi, anamorfik chaqnash, dunyoga bog'langan pill): `3d-explainer-reels` §14.

### G. "Slash-buyruq demo" (v7)

UI maketi (chat yoki terminal) ichida buyruq yoziladi, natija kartada tug'iladi va to'liq ekranga "otilib" chiqadi. **Har sikl ≈3,2 s**, 6–8 sikl.

| Bo'lak | Vaqt | Nima bo'ladi |
|---|---|---|
| Ilmoq | 0–2 s | Bo'sh UI + birinchi buyruq yozilyapti (klaviatura ko'rinadi) |
| Sikl | ≈3,2 s | `/buyruq nomi` → bubble → "Ishlanmoqda: nomi…" qatori → kartada **nuqtali eritish** (0,47 s) → tayyor natija kartada → **1–2 kadrda to'liq ekranga snap** → natija 1–1,5 s ijro etiladi |
| Kuchaytirish | o'rtada | Eng ta'sirli natija (okklyuziya kesimi, obyekt ortidagi matn) videoning 45–70% ida |
| CTA | 3–5 s | Natijalar mozaikasi (hammasi to'r bo'lib pastdan suriladi) + "Izohga **KALIT** deb yozing" |

- UI maketi **o'zimizniki**, ranglari shu videoning palitrasidan (§12). Begona ilovaning logotipi va salomlashuv matni ko'chirilmaydi.
- Natijalar haqiqiy bo'lishi kerak (haqiqiy ekran yozuvi yoki haqiqiy render). Soxta "effekt" ko'rsatilmaydi.
- Siklni musiqaga bog'lang: v7 da ≈144 BPM, sikl ≈ 8 zarb.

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
| Karaoke | Kelayotgan so'z kulrang (40%), aytilgani oq. Format E da so'z 0,15 s blur-in bilan chiqadi | Hammasi oq, aytilayotgan so'z videoning aksent rangida | Qolgan so'zlar oq, faol so'z **gapiruvchi rangida**: odam moviy (#22D3EE oilasi, v4 da #88E2F4), AI o'z rangida (v4 da #F09673) |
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
| **Qadam paneli** (v4) | Tepada 3 ta chip qatori: "1 TOKEN", "2 KOD", "3 ISHGA", har birida kichik izoh | Holatlar: kutilmoqda (xira), faol (aksent + nur), bajarildi (yashil ✓). Almashish **musiqa zarbida**. Panel 0,2 s blur-in bilan kiradi |
| **Progress segmentlari** (v5) | Eng tepada N ta ingichka bo'lak | Har qadam boshlanganda bittasi to'ladi |
| **Qadam sarlavhasi** (v5) | "1-QADAM" kichik rangli katta harflar + 2 so'zli fe'l sarlavha, bir so'z aksentda | Blur-fokus bilan kiradi |
| **Terminal oynasi** (v5) | To'q oyna, 3 nuqta, sarlavhada papka nomi, monospace matn | Belgima-belgi yozish **30 belgi/s** (har kadrda 1), kursor. Javob qatorlari blur-in bilan |
| **Qoidalar kartasi** (v5) | Rangli shapka + ✓ qatorlar | Qatorlar ovozga mos ketma-ket (~0,3 s oraliq) |
| **Referens kartalari** (v5) | 3 ta qiyshiq video karta yelpig'ich bo'lib turadi | O'ngdan siljib, burilib kiradi, har biri 0,2–0,27 s, **0,27 s** oraliq bilan |
| **Progress halqasi** (v5) | Katta foiz + halqa, ostida ✓ ro'yxat | 0 → 100% ~1,5 s `power2.inOut`, keyin raqam ✓ belgiga almashadi; ro'yxat qatorlari foizga mos belgilanadi |
| **Izoh kartalari** (v4) | To'q shisha karta: avatar harfi, ism, matn, layk | 0,2 s blur-in, 0,4 s oraliq. **Faqat haqiqiy izohlar**; raqam bo'lsa, haqiqiy |
| **Kalit so'z CTA** (v5) | "Izohga yozing" + katta rangli tugma (KALIT) + 2 ta chip (nima yuboriladi) + izoh qatori | Tugma 0,2 s blur-in va kichik masshtab, rangli yumshoq soya; chiplar 0,4 s keyin. Telegram lead-magnetiga ulanadi |
| **Xatcho'p** (v5) | "Saqlab qo'ying" + ikonka | Bo'sh kontur → to'la rang (0,2 s) |

v6 va v7 dan qo'shilgan komponentlar:

| Komponent | Ko'rinishi | Animatsiya |
|---|---|---|
| **Sarlavha kartasi + eyebrow** (v6) | Tepada to'q shisha karta: kichik CAPS eyebrow (oltin) + oq qalin satr, bitta so'z aksentda; chapda ishora ikonkasi (doira + strelka) | Bob almashganda faqat matn almashadi, karta joyida qoladi |
| **Dunyoga bog'langan pill** (v6) | 3D obyekt ustidagi pill: "UZOQ FARA", "YO'L OCHIQ ✓"; rangi ma'noga qarab | Obyekt bilan birga har kadrda proyeksiya qilinadi; ~60% → 100% 2 kadrda |
| **Puls halqa** (v6) | Hodisa joyida aksent rangli halqa | Hodisa bilan bir kadrda chiqadi, 3–8 kadr turadi; yorliq undan 2 kadr kech |
| **Ruxsat yo'lagi** (v6) | Yashil yarim shaffof yo'lak + punktir strelka (yo'l chizig'i) | Yo'lak 2 kadrda, yorliq 2 kadr keyin, jami 6 kadr; strelka `stroke-dashoffset` bilan chiziladi |
| **Taqiq yo'lagi** (v6) | Qizil yo'lak + doira ichida ✕ | **2 kadrda qattiq muhr**, overshoot yo'q |
| **Sanovchi chip** (v6) | To'q kvadrat, aksent yoy, katta raqam + birlik (MPH, token, ms) | 4 kadrli fade-in, keyin raqam har 2 kadrda 1 birlik o'zgaradi |
| **Ogohlantirish banneri** (v6) | Qizil to'g'ri burchak, oq CAPS 2 qator ("TEZLIKNI KAMAYTIRING") | 4 kadrli fade-in sanovchi chip bilan birga |
| **Hisoblagich pill** (v6) | "1 ta / 2 ta / 3 ta …" | Raqam almashganda pill o'rnida qoladi, faqat raqam yangilanadi |
| **Legend chiplari** (v6) | "x2 = rahmat", "x1 = arzimaydi" | Stagger 80 ms |
| **Savol kartasi** (v6) | Oq karta (#FBF9F6), qora qalin matn, bitta kalit so'z qizil yoki aksentda; ostida "Kommentariyada yozing" | Karta turadi, orqada 3D sahna harakatda davom etadi |
| **Buyruq bubble'i** (v7) | O'ng tomonda pill: `/buyruq nomi`, monospace | Klaviaturada yozilgach yuqoriga ko'tariladi |
| **"Ishlanmoqda" qatori** (v7) | Kichik logotip + "Ishlanmoqda: nomi…" + o'ngda kichik CAPS yorliq | Bubble'dan keyin darhol, keyin nuqtali eritish |
| **Natijalar mozaikasi** (v7) | 6×N kichik video kartalar to'ri | Pastdan yuqoriga suriladi (~0,25 s), CTA ostida |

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
| AI ishlayapti, natija tug'ilyapti (format G) | **Nuqtali eritish** (pastda) |
| Kartadan to'liq ekranga (format G) | **Snap o'sish**: 1–2 kadr, oraliq kadr ~110% kattalikda |
| Joy yoki dunyo almashadi, kesimni yashirish | **Okklyuziya kesimi**: obyekt (qo'l, karta, 3D obyekt) kamerani 2–4 kadr to'liq yopadi, yopiq kadrda sahna almashadi |
| Ruxsat / taqiq (format F) | Yo'lak bo'yog'i: ruxsat yumshoq (6 kadr), taqiq qattiq (2 kadr) |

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

**Nuqtali eritish** (v7 dan o'lchangan, 30 fps). Kartada bir xil qadamli nuqtalar to'ri (halftone):
- 0-kadr: karta bo'sh (fon rangida);
- 2-kadr: siyrak nuqtalar (~15%);
- 4–8-kadr: nuqtalar zichlashadi (~100%);
- 10-kadr: natija nuqtalar orasidan ko'rina boshlaydi;
- 12–14-kadr: nuqtalar so'nadi, toza natija. Jami **≈14 kadr (0,47 s)**.
- v7 da nuqta rangi #F18E6F–#F68657 (krem ustida). Bizda nuqta = shu videoning aksent rangi.
- Canvas'da: nuqta ko'rinishi `hash(i,j) < progress` bilan deterministik tanlanadi (seedli), `Math.random()` emas.

**Okklyuziya kesimi** (v7 clap-cut): yopuvchi obyekt 2–3 kadrda kadrni to'liq yopadi, 1–2 kadr to'liq yopiq turadi, yangi sahnada 3–4 kadrda ochiladi. Yopilish va ochilish harakat yo'nalishi bir xil bo'lsa, ko'z kesimni sezmaydi.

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
  - Format F: ovoz yetakchi, musiqa juda past (v6: bas −28 dB, o'rta −21 dB); montaj bitga emas, gapga bog'lanadi.
  - Format G: musiqa va ovoz teng (v7: bas −22 dB), tez ritm (≈144 BPM); har sikl musiqa iborasiga tushadi, natija lahzasida yuqori chastota ko'tariladi.
- **SFX** (ovoz ustida +3…6 dB, fondan baland):
  - o'tishda whoosh;
  - chipga pop;
  - hisoblagichga tick;
  - muhrga zarba;
  - bosishga click;
  - CTA'da "ding".
- Bir xil SFX'ning 2–3 varianti almashtirib ishlatiladi.

## 10. Ish tartibi

1. **Mavzu va format** (A–G). Bitta jumlada va'da: "Tomoshabin oxirida nimani biladi yoki qila oladi?"
2. **Ssenariy** o'zbekcha, bo'lakma-bo'lak: har bo'lakda ovoz matni, ekranda nima, kalit so'z, o'tish. Ilmoq va yakunni alohida tekshiring.
3. **Palitra va brief**: palitra §12 bo'yicha tanlanadi (nomi, 4 hex, rang ssenariysi) va jurnalga yoziladi. Keyin `animatsiya-qoidalari` dagi 6 tegli brief, taqiqlar ro'yxati bilan; palitra briefga kiradi.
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
- [ ] Palitra mavzu, personaj va ssenariydan tanlangan (§12); oldingi Reels palitrasidan farq qiladi; jurnalga yozilgan
- [ ] Kontrast: titr / fon ≥ 7:1, aksent / fon ≥ 3:1; aksent 10% atrofida, faqat kalit joylarda
- [ ] Format D: titr va yorug'lik rangi gapiruvchiga mos; natija lahzasi aniq ko'rinadi; chaqnash ≤ 4 marta va faqat akt chegarasida
- [ ] Format E: bitta harakat tili (blur-fokus); qadam almashishi pauza yoki zarbga tushadi; progress segmentlari qadamlar soniga teng
- [ ] Izoh kartalari va layk raqamlari haqiqiy (yoki raqamsiz "namuna" deb belgilangan)
- [ ] Format F: har bobda hodisa → (2 kadr) → nom → oqibat tartibi; rang ma'noga mos (qizil = xavf, yashil = ruxsat); yorliqlar obyekt bilan birga yuradi
- [ ] Format G: UI maketi o'zimizniki (begona ilova logotipi yo'q); natijalar haqiqiy; nuqtali eritish deterministik (seedli)

## 12. Rang: har Reels o'z palitrasida

Palitra **mavzu, personaj va ssenariydan** olinadi. Brend ranglari bitta variant xolos. Har video boshqa rang dunyosida bo'lsa, lentada har Reels yangi ko'rinadi.

### Seriyani rang emas, boshqa narsalar bog'laydi
- shrift oilasi, titr joyi va uslubi, kadr tuzilishi (§5), harakat tili, ovoz va temp;
- handle va yakuniy profil CTA kartasi (haqiqiy IG ko'rinishida, o'zgarmaydi);
- **ma'no ranglari**: qizil = xavf yoki xarajat, yashil = ruxsat yoki foyda. Palitra qizil yoki yashil bo'lsa ham bu ma'no saqlanadi: kerak bo'lsa ma'no rangining tusi yoki yorqinligi siljitiladi;
- davom video: oldingi videodagi obyekt (masalan klaviatura) o'z ranglarini saqlaydi, atrofdagi dunyo yangi palitrada bo'lishi mumkin.

### Tanlash tartibi (ssenariydan keyin, briefdan oldin)
1. **Mavzu dunyosi.** Voqea qayerda bo'ladi: oshxona, trassa, server xonasi, bank, kosmos, maktab? Shu joyning haqiqiy yorug'ligi va materiallaridan 3–4 rang oling (natriy chiroq to'q sariq, monitor moviy, qog'oz krem, oltin, zang).
2. **Kayfiyat.** Tahdid → to'q, sovuq yoki qizil; foyda → iliq va yorqin; o'rgatish → och va tinch; sir → to'q va kam rangli.
3. **Personajlar.** Har personajga bitta tus, tuslar orasi ≥ 60°. Personaj rangi = uning yorug'ligi, titr pill'i va karaoke so'zi (format D tizimi). AI personaji har videoda boshqa rangda bo'lishi mumkin.
4. **Rang ssenariysi** (colour script). Har akt o'z haroratida: muammo sovuq va xira → burilish kontrastli → yechim iliq va to'yingan. Palitraning eng yorqin rangi birinchi marta **natija lahzasida** to'liq chiqadi.
5. **60/30/10.** Fon 60%, ikkinchi rang 30%, aksent 10%. Aksent faqat kalit so'z, harakat va natijada.
6. **Tekshirish.** Titr matni / fon ≥ 7:1, aksent / fon ≥ 3:1. Kadrni kulrangga o'tkazganda ham nima muhimligi o'qiladi. Telefonda, ovozsiz ko'rib chiqiladi.
7. **Jurnal.** Palitra loyihaning palitra jurnaliga yoziladi: sana, mavzu, palitra nomi, 4 hex. **Ketma-ket ikki Reels bir xil palitra oilasida bo'lmaydi.** Brend palitrasi ham shu qoidaga bo'ysunadi.

3D'da palitra faqat materialda emas: `HemisphereLight`, fon gradienti, `Fog` va bloom rangi ham shu palitradan olinadi.

### Boshlang'ich katalog

Kontrast hisoblangan (matn/fon, aksent/fon). Bu boshlang'ich nuqta: mavzuga aniqroq palitra kerak bo'lsa yangisini yasang va jurnalga qo'shing.

| Palitra | Qachon | Fon (60%) | Ikkinchi (30%) | Aksent (10%) | Matn | Kontrast |
|---|---|---|---|---|---|---|
| **Tungi kiber** (brend) | AI, kod, kelajak, sir | #070B1A | #1B2A6B | #22D3EE | #F2F5FF | 18.0 / 10.8 |
| **Iliq uy** | Oila, oshxona, kundalik hayot | #24160F | #7A4326 | #FFB347 | #FFF3E6 | 16.1 / 9.9 |
| **Pul va biznes** | Daromad, savdo, tejash | #0B1F17 | #1F5C45 | #F5C542 | #F1FFF7 | 16.7 / 10.6 |
| **Salomatlik** | Tibbiyot, sport, uyqu | #EAF6F4 | #9ED3CA | #D9363E | #0F2A2E | 13.7 / 4.2 |
| **Qog'oz va ta'lim** | O'qish, maktab, ofis, hujjat | #F4EFE6 | #D9CBB3 | #2952CC | #1E1B16 | 15.0 / 5.8 |
| **Xavf** | Firibgarlik, xavfsizlik, jarima | #140808 | #4A1414 | #FF4D3D | #FFECE9 | 17.3 / 6.0 |
| **Retro o'yin** | O'yinlar, 8-bit, nostalgiya | #1A1033 | #5B2A86 | #3CFFDC | #FFF6CC | 16.6 / 14.2 |
| **Tabiat** | Ferma, qishloq, ekologiya | #10200F | #3F6B28 | #E8B04A | #F7F3E8 | 15.3 / 8.7 |
| **Kosmos va fan** | Koinot, fizika, kashfiyot | #05060F | #2E2470 | #FF8A3D | #EDEBFF | 17.2 / 8.6 |
| **Yorqin pop** | Trend, ijtimoiy tarmoq, qiziqarli fakt | #FFE14D | #FF8FB1 | #E0115F | #141414 | 14.1 / 3.7 |
| **Terminal** | Dasturlash, server, buyruqlar | #0D1117 | #263040 | #3FB950 | #E6EDF3 | 16.0 / 7.4 |
| **Sovuq minimal** | Gadjet, mahsulot, sharh | #F5F5F7 | #D2D2D7 | #0071E3 | #1D1D1F | 15.5 / 4.3 |

Namunalardan o'lchangan palitralar ham ishlatilishi mumkin (faqat rang, muallifning brendi emas):
- v4 tungi xona: #02040F, #2F4BAB, #88E2F4, iliq #F09673;
- v5 krem va terrakota: #EEEDE4, #C05D38;
- v6 tungi trassa: #040812, #2D2D32, to'q sariq #ED8526, oltin #E9C736.
