"""uz_imlo — o'zbek lotin matni uchun kichik imlo vositalari. Tashqi kutubxona talab qilmaydi.

    >>> from uz_imlo import apostrof, kirill_lotin
    >>> apostrof("O'zbekiston ma'nosi")
    'Oʻzbekiston maʼnosi'
    >>> kirill_lotin("Ўзбекистон")
    'Oʻzbekiston'

Belgilar: oʻ va gʻ harflarida ʻ (U+02BB), tutuq belgisi ʼ (U+02BC).
"""

from __future__ import annotations

import re

__all__ = ["apostrof", "apostrof_xatolari", "kirill_lotin"]

# --- apostrof ------------------------------------------------------------------

# o/g dan keyingi apostrof — oʻ/gʻ harfi, LEKIN keyin bosh + kichik harf kelsa — tutuq (OʼBauer, OʼBrayen).
# Butunlay bosh harfli so'zda (OʻZBEKISTON, GʻOYA) bosh harfdan keyin kichik harf kelmaydi — u oʻ/gʻ bo'lib qoladi.
# Bosh harfli xorijiy ismni (O'BAUER) shaklidan ajratib bo'lmaydi: u ham oʻ bo'ladi.
BOSH_HARF = "A-ZА-ЯЁЎҚҒҲ"
KICHIK_HARF = "a-zа-яёўқғҳ"
XORIJIY_ISM = f"[{BOSH_HARF}][{KICHIK_HARF}]"
OG_APOSTROF = re.compile(rf"([oOgG])['`‘’ʼ](?!{XORIJIY_ISM})")
TUTUQ = re.compile(r"(?<=\w)['`‘’](?=\w)")


def apostrof(matn: str) -> str:
    """o' g' → oʻ gʻ (U+02BB), so'z ichidagi boshqa apostrof → ʼ (U+02BC, tutuq).

    ' ` ‘ ’ belgilarini taniydi. Xorijiy ismdagi apostrof (OʼBauer) tutuq bo'lib qoladi.
    So'z chetidagi qo'shtirnoqlarga tegmaydi. Matn uzunligi o'zgarmaydi.
    """
    return TUTUQ.sub("ʼ", OG_APOSTROF.sub("\\1ʻ", matn))


def apostrof_xatolari(matn: str) -> list[tuple[int, str, str]]:
    """apostrof() o'zgartiradigan joylar: (o'rni, turgan belgi, kerakli belgi)."""
    return [(joy, eski, yangi) for joy, (eski, yangi) in enumerate(zip(matn, apostrof(matn))) if eski != yangi]


# --- kirill → lotin --------------------------------------------------------------

UNLILAR = set("аеёиоуэюяў")
HARFLAR = {
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "ж": "j", "з": "z", "и": "i", "й": "y",
    "к": "k", "л": "l", "м": "m", "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t",
    "у": "u", "ф": "f", "х": "x", "ч": "ch", "ш": "sh", "щ": "sh", "ъ": "ʼ", "ы": "i", "ь": "",
    "э": "e", "ю": "yu", "я": "ya", "ё": "yo", "ў": "oʻ", "қ": "q", "ғ": "gʻ", "ҳ": "h",
}
KIRILL_SOZ = re.compile(r"[А-Яа-яЁёЎўҚқҒғҲҳ]+")


def _soz_lotin(moslik: re.Match) -> str:
    soz = moslik.group(0)
    kichik = soz.lower()
    qismlar = []
    for joy, harf in enumerate(kichik):
        oldingi = kichik[joy - 1] if joy else ""
        if harf == "е":
            qismlar.append("ye" if (not oldingi or oldingi in UNLILAR or oldingi in "ъь") else "e")
        elif harf == "ц":
            qismlar.append("ts" if oldingi in UNLILAR else "s")
        else:
            qismlar.append(HARFLAR.get(harf, harf))
    natija = "".join(qismlar)
    if len(soz) > 1 and soz.isupper():
        return natija.upper()
    if soz[0].isupper() and natija:
        return natija[0].upper() + natija[1:]
    return natija


def kirill_lotin(matn: str) -> str:
    """O'zbek kirill yozuvini lotinga o'giradi; lotincha qismlar o'zgarmaydi.

    So'z bo'yicha ishlaydi va lug'atsiz: «объект» → «obʼyekt» (imlo bo'yicha «obyekt»),
    «Исҳоқ» → «Ishoq» («Isʼhoq») kabi istisnolarni bilmaydi.
    """
    return KIRILL_SOZ.sub(_soz_lotin, matn)
