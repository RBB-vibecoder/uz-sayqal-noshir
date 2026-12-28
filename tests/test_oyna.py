"""Brauzer oynasi Python tekshirgichi bilan bir xil natija berishi kerak."""

import json
import shutil
import subprocess
from pathlib import Path

import pytest

from sayqal.oyna import oyna_yarat
from sayqal.tekshirgich import json_uchun, tekshir

ILDIZ = Path(__file__).resolve().parent.parent
MATNLAR = [
    (ILDIZ / "namuna" / "sariq-gulqogoz" / "tarjima.txt").read_text(encoding="utf-8"),
    "O'ZBEKISTON va O'Bauer, ma‘no; bog' ichida. Nima deb o'ylaysiz? Bu yetarli\ndarajada shunday hisoblanadi.",
    "Бу етарли даражада рост, ЎЗБЕКИСТОН объект эмас.\n\nЦирк, милиция ва Ер.",
    "Kelgan edi. Ketgan edik. Yotgan edilar. " + "soʻz " * 40 + ". Akamning doʻstining uyining tomi…",
    "",
]


def test_oyna_yigiladi(tmp_path):
    sahifa = oyna_yarat(tmp_path / "oyna.html").read_text(encoding="utf-8")
    assert "__QOIDALAR__" not in sahifa
    assert "src=" not in sahifa and "@import" not in sahifa  # internetga murojaat yo'q


@pytest.mark.skipif(not shutil.which("node"), reason="node oʻrnatilmagan")
def test_brauzer_va_python_bir_xil(tmp_path):
    sahifa = oyna_yarat(tmp_path / "oyna.html").read_text(encoding="utf-8")
    qoidalar = sahifa.split('type="application/json">')[1].split("</script>")[0]
    kod = sahifa.split("<script>\n")[1].split("// --- Word fayli")[0]
    kod = kod.replace('document.getElementById("qoidalar").textContent', json.dumps(json.loads(qoidalar)).join(["JSON.stringify(", ")"]))
    skript = tmp_path / "oyna.js"
    skript.write_text(kod + f"\nprocess.stdout.write(JSON.stringify({json.dumps(MATNLAR)}.map(tekshir)));", encoding="utf-8")
    chiqish = subprocess.run(["node", str(skript)], capture_output=True, check=True, encoding="utf-8").stdout
    for matn, brauzer in zip(MATNLAR, json.loads(chiqish), strict=True):
        assert brauzer == json_uchun(tekshir(matn))


def test_docs_yangi(tmp_path):
    """docs/index.html — shu oynaning nusxasi. Yangilash: python sayqal.py oyna --chiqish docs/index.html"""
    kutilgan = oyna_yarat(tmp_path / "oyna.html").read_text(encoding="utf-8")
    assert (ILDIZ / "docs" / "index.html").read_text(encoding="utf-8") == kutilgan
