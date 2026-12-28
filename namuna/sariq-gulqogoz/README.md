# Namuna: «Sariq gulqogʻoz»

Sharlotta Perkins Gilmanning hikoyasi (*The Yellow Wallpaper*, 1892), toʻliq: 267 abzats.
Tayyor hisobot: [docs/namuna-hisobot.html](../../docs/namuna-hisobot.html) — yuklab olib, brauzerda oching.

| Fayl | Nima |
|---|---|
| `asliyat.txt` | inglizcha asl matn, [Project Gutenberg #1952](https://www.gutenberg.org/ebooks/1952) |
| `tarjima.txt` | nashriyotning tayyor oʻzbekcha tarjimasi, asl matn bilan abzatsma-abzats juft |
| `glossariy.txt`, `kitob-qoidalari.md` | muzlatilgan soʻzlar va kitob qoidalari |
| `natijalar/` | Sayqal takliflari (2026-12-28, Claude Code agentlari) |

## Hisobotni oʻzingiz yigʻing

Repo ildizidan, API kalitsiz va korpussiz:

```powershell
python sayqal.py tayyorla namuna/sariq-gulqogoz --bolak 67
Copy-Item namuna/sariq-gulqogoz/natijalar/*.json ish/sariq-gulqogoz/natijalar/
python sayqal.py hisobot ish/sariq-gulqogoz --korpussiz
```

Keyin `ish/sariq-gulqogoz/hisobot.html` ni oching. Takliflarni qaytadan olish uchun `natijalar` ni
koʻchirmang, oʻrniga `sayqal` agentini yoki `python sayqal.py api ish/sariq-gulqogoz` ni ishlating.

## Nimaga eʼtibor berish kerak

- Tarjima avval tahrirdan oʻtgan, shuning uchun takliflar kam: 267 abzatsdan 26 tasi.
- Sayqal asl matnni koʻrmagan. Takliflar keyin asl matn bilan solishtirildi va bittasi olib tashlandi:
  kitob qoidalarida «orqadagi naqsh» atamasi yozilmagani uchun Sayqal uni notoʻgʻri almashtirgan edi.
- Korpus ulanmagan: «korpus darvozasi» bu namunada ishlamagan.
- Baʼzi takliflar bahsli, masalan 152- va 185-abzatslar. Qaror muharrirniki.

## Huquq

Asl matn jamoat mulki. Oʻzbekcha tarjima (`tarjima.txt` va undan olingan parchalar) Apache-2.0
litsenziyasiga **kirmaydi**: u huquq egasining ruxsati bilan faqat Sayqalni sinash va koʻrsatish uchun
qoʻyilgan. Alohida nashr qilish yoki boshqa maqsadda tarqatish uchun ruxsat soʻrang.
