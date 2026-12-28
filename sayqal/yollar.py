"""Fayl yo'llari: repo nusxasida ham, pip bilan o'rnatilganda ham bir xil ishlaydi.

Ish ma'lumotlari (ish/, bank/, korpus/, jurnal/) quyidagi papkada turadi:
  1. SAYQAL_PAPKA muhit o'zgaruvchisi berilgan bo'lsa — o'sha papka;
  2. repo nusxasidan ishlayotgan bo'lsa — repo ildizi;
  3. pip bilan o'rnatilgan bo'lsa — joriy papka.
"""

import os
from pathlib import Path

PAKET = Path(__file__).resolve().parent


def _ish_ildizi() -> Path:
    if os.environ.get("SAYQAL_PAPKA"):
        return Path(os.environ["SAYQAL_PAPKA"]).expanduser().resolve()
    if (PAKET.parent / "pyproject.toml").exists():
        return PAKET.parent
    return Path.cwd()


ILDIZ = _ish_ildizi()
# Qoidalar repoda ildizda turadi (tahrirlash oson), wheel ichida esa paketga qo'shiladi.
QOIDALAR = next((yol for yol in (ILDIZ / "qoidalar", PAKET.parent / "qoidalar") if yol.exists()), PAKET / "qoidalar")
