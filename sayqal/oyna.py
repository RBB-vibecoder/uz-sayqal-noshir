"""Muharrir oynasi: bitta HTML fayl — o'rnatishsiz, internetsiz, brauzerda ishlaydi.

Matn brauzerdan chiqmaydi: qoidalar va tarjima izi ro'yxati sahifaning ichiga yoziladi.
Qoidalar tekshirgich.py dagi bilan bitta manbadan olinadi (qoidalar()).
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import uz_imlo

from . import tekshirgich

SHABLON = Path(__file__).resolve().parent / "oyna.html"
# Python \w — har qanday yozuvdagi harf; JavaScript'da esa faqat lotin. Shuning uchun almashtiriladi.
JS_HARF = r"\p{L}\p{N}_"


def _js(andoza: str) -> str:
    """Python andozasini JavaScript (u bayrog'i) andozasiga: \\w → harf sinfi, keraksiz ekranlar olib tashlanadi."""
    natija, sinf_ichida, joy = [], False, 0
    while joy < len(andoza):
        belgi = andoza[joy]
        if belgi == "\\" and joy + 1 < len(andoza):
            juft = andoza[joy:joy + 2]
            natija.append((JS_HARF if sinf_ichida else f"[{JS_HARF}]") if juft == r"\w" else juft)
            joy += 2
            continue
        if belgi == "[":
            sinf_ichida = True
        elif belgi == "]":
            sinf_ichida = False
        natija.append(belgi)
        joy += 1
    return re.sub(r"(?<!\\)-\]", r"\\-]", "".join(natija))


def qoidalar() -> dict:
    return {
        "izlar": tekshirgich.izlar(),
        "andozalar": {nom: _js(andoza) for nom, andoza in {
            "iz": tekshirgich.iz_andozasi(), "kalka": tekshirgich.KALKA, "soz": tekshirgich.SOZ,
            "gap": tekshirgich.GAP, "edi": tekshirgich.EDI, "ning": tekshirgich.NING,
            "og": uz_imlo.OG_APOSTROF.pattern, "tutuq": uz_imlo.TUTUQ.pattern}.items()},
        "chegaralar": {"uzunGap": tekshirgich.UZUN_GAP, "edi": tekshirgich.EDI_KOPI, "ning": tekshirgich.NING_KAMIDA},
        "turlar": tekshirgich.TURLAR,
        "harflar": uz_imlo.HARFLAR,
        "unlilar": "".join(sorted(uz_imlo.UNLILAR)),
    }


def oyna_yarat(chiqish: Path) -> Path:
    malumot = json.dumps(qoidalar(), ensure_ascii=False).replace("</", "<\\/")
    chiqish.parent.mkdir(parents=True, exist_ok=True)
    chiqish.write_text(SHABLON.read_text(encoding="utf-8").replace("__QOIDALAR__", malumot), encoding="utf-8", newline="\n")
    return chiqish
