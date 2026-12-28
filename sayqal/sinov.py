"""Ko'r solishtirish natijasi tasodifmi: belgilar testi (aniq binomial, ikki tomonlama).

33 : 27 kabi natija ishonchli ko'rinadi, lekin tanga tashlaganda ham bunday farq tez-tez chiqadi.
«Teng» va javobsiz juftliklar hisobga olinmaydi.
"""

from __future__ import annotations

from math import comb


def tasodif_ehtimoli(a_yutdi: int, b_yutdi: int) -> float:
    """Variantlar aslida teng bo'lsa, shunday yoki bundan katta farq chiqish ehtimoli (0–1)."""
    jami = a_yutdi + b_yutdi
    if jami == 0:
        return 1.0
    kichigi = min(a_yutdi, b_yutdi)
    return min(1.0, 2 * sum(comb(jami, son) for son in range(kichigi + 1)) / 2 ** jami)


def xulosa(a_yutdi: int, b_yutdi: int) -> str:
    ehtimol = tasodif_ehtimoli(a_yutdi, b_yutdi)
    foiz = "1 % dan kam" if ehtimol < 0.01 else f"{ehtimol:.0%}".replace("%", " %")
    if ehtimol < 0.05:
        return f"Farq ishonchli: tasodif boʻlish ehtimoli {foiz}."
    return f"Farq ishonchli emas: teng variantlarda ham {foiz} hollarda shunday natija chiqadi."
