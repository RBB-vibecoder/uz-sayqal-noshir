"""Korpussiz tekshirgich: matndagi tarjima izlari, kalkalar va imlo belgilarini topadi.

Model ham, korpus ham kerak emas: tarjima izi birikmalari oldindan hisoblangan kichik ro'yxatdan
(malumot/tarjima_izi.tsv) olinadi. Topilma — hukm emas, e'tibor berish kerak bo'lgan joy.

Xuddi shu qoidalar brauzerdagi oynada ham ishlaydi (oyna.py): qoidalar() ularni JSON qilib beradi.
"""

from __future__ import annotations

import csv
import re
from collections import Counter
from dataclasses import asdict, dataclass
from functools import lru_cache
from pathlib import Path

from uz_imlo import apostrof, apostrof_xatolari, kirill_lotin

IZ_FAYLI = Path(__file__).resolve().parent / "malumot" / "tarjima_izi.tsv"
KIRILL = re.compile(r"[А-Яа-яЁёЎўҚқҒғҲҳ]")
UZUN_GAP = 35       # shundan ko'p so'zli gap belgilanadi
EDI_KOPI = 2        # abzatsda shundan ko'p to'liq «edi» belgilanadi
NING_KAMIDA = 3     # gapda shuncha «-ning» — zanjir

SOZ = r"[\wʻʼ-]+"
GAP = r"[^.!?…]+[.!?…]*"
EDI = r"(?<![\wʻʼ])edi(?:m|ng|k|ngiz|lar)?(?![\wʻʼ])"
NING = r"\w+ning(?![\wʻʼ])"
KALKA = (r"(?<![\wʻʼ])(?:hisoblanadi|hisoblanardi|tomonidan|ega\s+boʻl\w*|taʼsir\s+koʻrsat\w*|yordam\s+koʻrsat\w*|"
         r"olib\s+bor(?:ildi|iladi|ilgan|ilmoqda)|qaysiki|shundayki|mazkur|faoliyat\s+koʻrsat\w*|"
         r"oʻz\s+aksini\s+top\w*|amalga\s+oshir\w*)(?![\wʻʼ])")

TURLAR = {
    "tarjima izi": "tarjimalarda oʻzbek nasridagidan ancha koʻp uchraydigan birikma",
    "kalka": "idoraviy yoki koʻchirma ibora",
    "imlo": "oʻ, gʻ yoki tutuq oʻrnida boshqa belgi",
    "uzun gap": f"{UZUN_GAP} soʻzdan uzun gap",
    "ning zanjiri": f"bitta gapda {NING_KAMIDA} va undan koʻp «-ning»",
    "edi": f"abzatsda {EDI_KOPI} tadan koʻp «edi»",
}


@dataclass
class Topilma:
    abzats: int     # 1 dan boshlab
    joy: int        # abzats ichidagi o'rni
    uzunlik: int
    tur: str
    parcha: str
    izoh: str


@lru_cache
def izlar(yol: Path = IZ_FAYLI) -> dict[str, float]:
    """birikma → tarjimalarda o'zbek nasriga nisbatan necha barobar ko'p."""
    with yol.open(encoding="utf-8", newline="") as fayl:
        qatorlar = (qator for qator in fayl if not qator.startswith("#"))
        return {yozuv["birikma"]: float(yozuv["nisbat"]) for yozuv in csv.DictReader(qatorlar, delimiter="\t")}


def iz_andozasi() -> str:
    """Uzun birikma birinchi: «nima deb oʻylaysiz» «nima deb»dan oldin topilsin."""
    birikmalar = sorted(izlar(), key=lambda birikma: (-len(birikma), birikma))
    return r"(?<![\wʻʼ-])(?:" + "|".join(birikma.replace(" ", r"\s+") for birikma in birikmalar) + r")(?![\wʻʼ-])"


@lru_cache
def _andozalar() -> dict[str, re.Pattern]:
    return {nom: re.compile(andoza) for nom, andoza in
            {"iz": iz_andozasi(), "kalka": KALKA, "soz": SOZ, "gap": GAP, "edi": EDI, "ning": NING}.items()}


def _kichik(matn: str) -> str:
    """Kichik harf, uzunligi o'zgarmaydi (topilma o'rni asl matnga to'g'ri kelishi uchun)."""
    return "".join(harf.lower() if len(harf.lower()) == 1 else harf for harf in matn)


def abzatslar(matn: str) -> list[str]:
    """Bo'sh qator bo'lsa — shu bo'yicha, bo'lmasa har qator alohida abzats."""
    matn = matn.replace("\r\n", "\n").replace("\r", "\n")
    ajratgich = r"\n\s*\n" if re.search(r"\n\s*\n", matn.strip()) else r"\n"
    return [re.sub(r"\s+", " ", abzats).strip() for abzats in re.split(ajratgich, matn) if abzats.strip()]


def abzats_tekshir(abzats: str, raqam: int = 1) -> list[Topilma]:
    andoza = _andozalar()
    natija: list[Topilma] = []

    def qosh(joy: int, oxiri: int, tur: str, izoh: str) -> None:
        natija.append(Topilma(raqam, joy, oxiri - joy, tur, abzats[joy:oxiri], izoh))

    # Bitta so'zdagi bir nechta belgi xatosi — bitta topilma.
    xato_joylari = {joy for joy, _, _ in apostrof_xatolari(abzats)}
    for soz in re.finditer(r"[\wʻʼ'`‘’-]+", abzats):
        if any(joy in xato_joylari for joy in range(soz.start(), soz.end())):
            qosh(soz.start(), soz.end(), "imlo", f"toʻgʻrisi: {apostrof(abzats)[soz.start():soz.end()]}")

    matn = _kichik(apostrof(abzats))
    for topildi in andoza["iz"].finditer(matn):
        nisbat = izlar()[re.sub(r"\s+", " ", topildi.group())]
        qosh(topildi.start(), topildi.end(), "tarjima izi", f"tarjimalarda {nisbat:.1f} barobar koʻp".replace(".", ","))
    for topildi in andoza["kalka"].finditer(matn):
        qosh(topildi.start(), topildi.end(), "kalka", TURLAR["kalka"])
    for gap in andoza["gap"].finditer(matn):
        bosh = gap.start() + len(gap.group()) - len(gap.group().lstrip())
        soni = len(andoza["soz"].findall(gap.group()))
        if soni > UZUN_GAP:
            qosh(bosh, gap.end(), "uzun gap", f"{soni} soʻz")
        ning = len(andoza["ning"].findall(gap.group()))
        if ning >= NING_KAMIDA:
            qosh(bosh, gap.end(), "ning zanjiri", f"{ning} ta «-ning»")
    edilar = list(andoza["edi"].finditer(matn))
    if len(edilar) > EDI_KOPI:
        for topildi in edilar:
            qosh(topildi.start(), topildi.end(), "edi", f"abzatsda {len(edilar)} ta")
    return sorted(natija, key=lambda topilma: (topilma.joy, topilma.uzunlik))


def tekshir(matn: str) -> dict:
    """Butun matn: {"sozlar", "abzatslar", "kirill", "sanoq": {tur: soni}, "topilmalar": [Topilma]}."""
    kirill = bool(KIRILL.search(matn))
    royxat = abzatslar(kirill_lotin(matn) if kirill else matn)
    topilmalar = [topilma for raqam, abzats in enumerate(royxat, start=1) for topilma in abzats_tekshir(abzats, raqam)]
    sanoq = Counter(topilma.tur for topilma in topilmalar)
    return {"sozlar": sum(len(_andozalar()["soz"].findall(abzats)) for abzats in royxat), "abzatslar": royxat,
            "kirill": kirill, "sanoq": {tur: sanoq[tur] for tur in TURLAR}, "topilmalar": topilmalar}


def matn_oqi(yol: Path) -> str:
    if yol.suffix.lower() == ".docx":
        try:
            from docx import Document
        except ImportError:
            raise SystemExit("Word fayli uchun python-docx kerak: pip install \"sayqal[word]\"") from None
        return "\n\n".join(abzats.text for abzats in Document(str(yol)).paragraphs)
    return yol.read_text(encoding="utf-8-sig")


def hisobot_matni(natija: dict, qisqa: bool = False) -> str:
    qatorlar = [f"{len(natija['abzatslar'])} abzats, {natija['sozlar']} soʻz"
                + (" (kirilldan lotinga oʻgirib tekshirildi)" if natija["kirill"] else "")]
    for tur, soni in natija["sanoq"].items():
        zichlik = f"{1000 * soni / max(natija['sozlar'], 1):.1f}".replace(".", ",")
        qatorlar.append(f"  {tur:<13} {soni:>4}   1000 soʻzga {zichlik}")
    if not qisqa:
        for topilma in natija["topilmalar"]:
            parcha = topilma.parcha if len(topilma.parcha) <= 90 else topilma.parcha[:87] + "…"
            qatorlar.append(f"§{topilma.abzats}  [{topilma.tur}] «{parcha}» — {topilma.izoh}")
    return "\n".join(qatorlar)


def json_uchun(natija: dict) -> dict:
    return {**natija, "topilmalar": [asdict(topilma) for topilma in natija["topilmalar"]]}
