"""Repodagi namuna: tayyorla → natijalar → hisobot → birlashtir to'liq yo'lini korpussiz bosib o'tadi."""

import json
import shutil
from pathlib import Path

import pytest

from sayqal import yakun
from sayqal.hisobot import hisobot_yarat
from sayqal.kirish import abzatslarga_ajrat, hammasini_yukla, matn_oqi, tayyorla
from sayqal.yollar import QOIDALAR

NAMUNA = Path(__file__).resolve().parent.parent / "namuna" / "sariq-gulqogoz"


@pytest.fixture
def ish(tmp_path):
    papka = tmp_path / "ish"
    tayyorla(NAMUNA, papka, "tabiiy", "sayqal", 67, QOIDALAR / "nashriyot-qoidalari.md")
    shutil.copytree(NAMUNA / "natijalar", papka / "natijalar", dirs_exist_ok=True)
    return papka


def test_abzatslar_juft():
    asl, tarjima = (abzatslarga_ajrat(matn_oqi(NAMUNA / nom)) for nom in ("asliyat.txt", "tarjima.txt"))
    assert len(asl) == len(tarjima) == 267


def test_takliflar_qollanadi(ish):
    _, bandlar, natijalar = hammasini_yukla(ish)
    assert set(natijalar) == {band["id"] for band in bandlar}
    assert not [raqam for raqam, natija in natijalar.items() if natija.get("qollanmagan")]


def test_hisobot_va_birlashtirish(ish, tmp_path, monkeypatch):
    monkeypatch.setattr(yakun, "JURNAL_PAPKA", tmp_path / "jurnal")
    assert "Arvohli uy" in hisobot_yarat(ish, korpus=False).read_text(encoding="utf-8")
    (ish / "qarorlar.json").write_text(json.dumps({"4": {"qaror": "qabul", "matn": ""}, "9": {"qaror": "rad", "matn": ""}}))
    yakun.birlashtir(ish, ish / "qarorlar.json")
    eski = abzatslarga_ajrat(matn_oqi(NAMUNA / "tarjima.txt"))
    yangi = abzatslarga_ajrat(matn_oqi(ish / "yakuniy-tarjima.txt"))
    assert [raqam for raqam, juft in enumerate(zip(eski, yangi), start=1) if juft[0] != juft[1]] == [4]
