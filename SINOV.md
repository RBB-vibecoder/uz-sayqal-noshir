# Koʻr solishtirish: qanday oʻtkaziladi

Sayqal foyda beradimi — buni avtomatik koʻrsatkich emas, oʻquvchi aytadi. Hozirgacha bitta hikoya va
bitta muharrir bilan sinalgan: 60 juftlikda **33 : 27**. Bu ishonchli natija emas: ikki variant
aslida teng boʻlsa ham, 52 % hollarda shunday yoki bundan katta farq chiqadi.

Ishonchli xulosa uchun kerak:

| | Hozir | Maqsad |
|---|---|---|
| Matnlar | 1 | 3–5, har xil janr va muallif |
| Muharrirlar | 1 | 2–3, bir-biridan mustaqil |
| Juftliklar | 60 | har muharrirga matn boshiga 30 |

Haqiqiy ustunlik 60 : 40 boʻlsa, uni 200 ta baho 5 holatdan 4 tasida aniqlaydi. Farq bundan kichik boʻlsa,
koʻproq baho kerak.

## Tartib

1. **Solishtiriladigan savolni oldindan yozing.** Masalan: «Sayqal bilan (A) tahrirsiz tarjimadan (B)
   yaxshimi?» Hamma matnda A va B bir xil narsani bildirsin.
2. **Juftliklarni tayyorlang.** Tomonlar aralashtiriladi, qaysi biri A ekani faqat `kalit.json` da:

   ```powershell
   python sayqal.py ab-tayyorla ish/matn1-sayqal ish/matn1-tarjima --chiqish ish/ab/matn1-muharrir1 --urug 1
   python sayqal.py ab-tayyorla ish/matn1-sayqal ish/matn1-tarjima --chiqish ish/ab/matn1-muharrir2 --urug 2
   ```

3. **Muharrirga faqat `juftlar.docx` ni bering.** `kalit.json` ni koʻrsatmang. Muharrir oxirgi ustunga
   `1`, `2` yoki `=` yozadi. Muharrirlar bir-birining javobini koʻrmasin.
4. **Hisoblang.** Toʻldirilgan faylni oʻsha papkaga qaytaring:

   ```powershell
   python sayqal.py ab-hisobla ish/ab/matn1-muharrir1 ish/ab/matn1-muharrir2 ish/ab/matn2-muharrir1
   ```

   Har papka va jami uchun gʻalabalar soni va natija tasodif boʻlishi mumkinligi chiqadi.
5. **Natijani toʻliq yozing**: yomon chiqqanini ham. Baho yigʻilayotganda toʻxtab-toʻxtab qaramang va
   natija yoqqan joyda toʻxtamang: bu ehtimollik hisobini buzadi.

Hisob — belgilar testi (aniq binomial, ikki tomonlama), `=` javoblar kirmaydi: [sayqal/sinov.py](sayqal/sinov.py).
Bir muharrirning baholari bir-biriga oʻxshash boʻlgani uchun jami natijani ehtiyot boʻlib oʻqing: har
muharrirning natijasini alohida ham koʻrsating.
