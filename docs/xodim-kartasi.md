# US-01: Yangi xodim kartasini kiritish — spetsifikatsiya

**Issue:** #6 · **Sprint:** Sprint 1 · **Story point:** 5

## User story

HR menejer sifatida yangi xodim kartasini kiritmoqchiman, shunda barcha kadrlar ma'lumoti bitta bazada saqlanadi.

## Forma maydonlari

| Maydon | Turi | Majburiy | Tekshiruv |
|---|---|---|---|
| Familiya, ism, otasining ismi | matn | ha | 2–100 belgi |
| Tug'ilgan sana | sana | ha | xodim 16 yoshdan katta |
| Bo'lim | ro'yxatdan tanlanadi | ha | mavjud bo'lim |
| Lavozim | ro'yxatdan tanlanadi | ha | tanlangan bo'limga tegishli |
| Ishga qabul sanasi | sana | ha | kelajakdagi sana emas |
| Telefon | matn | yo'q | +998 XX XXX XX XX |
| Maosh | son | ha | 0 dan katta; faqat HR menejer ko'radi |

## Tabel raqami qoidasi

- Format: `T-0001`, `T-0002`, ... — har bir yangi xodimga ketma-ket beriladi.
- Raqam karta saqlangan paytda tizim tomonidan beriladi, qo'lda o'zgartirilmaydi.
- Ishdan ketgan xodimning raqami qayta ishlatilmaydi.

## Ekran oqimi

1. HR menejer «Xodimlar» → «Yangi xodim» tugmasini bosadi.
2. Formani to'ldiradi va «Saqlash» ni bosadi.
3. Xato bo'lsa, xato maydon qizil rangda belgilanadi va sababi yoziladi.
4. Muvaffaqiyatli saqlansa, «T-0012 raqamli karta yaratildi» xabari chiqadi va xodimlar ro'yxati ochiladi.

## Qabul mezonlari

- [ ] Majburiy maydonlar to'ldirilmasa karta saqlanmaydi
- [ ] Har bir xodimga takrorlanmaydigan tabel raqami beriladi (T-0001)
- [ ] Saqlangan karta xodimlar ro'yxatida darhol ko'rinadi

## Cheklovlar (review natijasida qo'shildi)

- Bir xil F.I.Sh. va tug'ilgan sanaga ega xodim allaqachon bo'lsa, tizim ogohlantiradi: «Bunday xodim mavjud (T-0005). Baribir saqlansinmi?»
- Tabel raqami 4 xonali; T-9999 dan keyin format T-10000 ko'rinishida davom etadi.
- Xodimlarni qidirish va filtrlash bu story'ga kirmaydi — u US-02 (#7) da bajariladi.
