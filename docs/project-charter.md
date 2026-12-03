# Loyiha xartiyasi — Xodimlarni boshqarish tizimi (XBT)

| Band | Mazmuni |
|---|---|
| Loyiha nomi | Xodimlarni boshqarish tizimi (XBT) |
| Loyiha rahbari | Xajinazarova Mahliyo |
| Buyurtmachi (homiy) | Kompaniya rahbariyati va HR bo'limi |
| Boshlanish sanasi | 07.12.2026 |
| Davomiyligi | 4 hafta (MVP) |
| Repozitoriya | https://github.com/xajinazarovamahliyo3-eng/xodimlarni-boshqarish-tizimi |

## 1. Muammo

Kadrlar ma'lumoti bir nechta Excel faylda yuritiladi va ular bir-biriga mos kelmaydi. Ta'til arizalari qog'ozda beriladi, HR menejeri qolgan ta'til kunlarini qo'lda hisoblaydi va xato qiladi. Rahbariyat xodimlar soni, ishga kirgan va ketganlarni tezda ko'ra olmaydi.

## 2. Maqsad

4 hafta ichida xodim, HR menejer va administrator rollari uchun ishlaydigan MVP yaratish: xodim kartalari, ta'til arizasini onlayn yuborish va tasdiqlash, shaxsiy kabinet va kadrlar hisoboti.

## 3. Asosiy natijalar (deliverables)

1. Xodimlar ro'yxati va xodim kartasi (qo'shish, tahrirlash, qidirish)
2. Login va rollar (xodim, HR menejer, administrator)
3. Ta'til arizasi va tasdiqlash jarayoni
4. Shaxsiy kabinet va kadrlar hisoboti (Excel eksport)
5. README, xartiya, testlar va GitHub repozitoriyasi

## 4. Qamrov (scope)

**Kiradi:** tizimga kirish va rollar, xodim kartalari, bo'lim va lavozimlar ma'lumotnomasi, ta'til arizalari va tasdiqlash, qolgan ta'til kunlarini hisoblash, shaxsiy kabinet, kadrlar hisoboti, eski Excel ro'yxatini import qilish.

**Kirmaydi (out of scope):** ish haqini hisoblash (buxgalteriya), 1C bilan integratsiya, mobil ilova, yuzni tanib davomat olish, elektron imzo.

## 5. Manfaatdor tomonlar

| Manfaatdor tomon | Manfaati | Ta'siri |
|---|---|---|
| Kompaniya rahbariyati | Kadrlar holatini real vaqtda ko'rish | Yuqori — loyihani moliyalashtiradi |
| HR bo'limi | Qo'lda ishni kamaytirish, xatolarsiz hisob | Yuqori — asosiy foydalanuvchi |
| Xodimlar | Arizani tez berish, ta'til qoldig'ini bilish | O'rta |
| Bo'lim rahbarlari | Bo'limdagi ta'tillarni rejalashtirish | O'rta |
| IT bo'limi | Tizimni joriy etish va qo'llab-quvvatlash | O'rta |

## 6. Muvaffaqiyat mezonlari

- HR menejeri xodim kartasini 2 daqiqadan kam vaqtda kiritadi
- Ta'til arizasi ko'rib chiqish vaqti o'rtacha 1 ish kunidan oshmaydi
- Qolgan ta'til kunlari hisobida xato 0 ta (test ma'lumotlarida)
- Pilot bo'limda arizalarning kamida 80% i onlayn beriladi

## 7. Bosqichlar (milestones)

| Bosqich | Sana |
|---|---|
| M1 — talablar va maket tasdiqlandi | 13.12.2026 |
| Sprint 1 — karta, login, ta'til arizasi | 07.12–18.12.2026 |
| M2 — MVP topshirildi | 03.01.2027 |

## 8. Cheklovlar va farazlar

- Jamoa: 1 dasturchi (talaba), maslahatchi — HR bo'limi vakili
- Byudjet: bepul vositalar (GitHub, Python/Flask, SQLite)
- Faraz: HR bo'limi ta'til qoidalarini yozma ravishda beradi
