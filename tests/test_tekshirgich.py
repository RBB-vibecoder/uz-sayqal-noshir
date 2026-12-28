from sayqal.tekshirgich import EDI_KOPI, UZUN_GAP, abzatslar, izlar, tekshir


def turlar(matn):
    return [(topilma.tur, topilma.parcha) for topilma in tekshir(matn)["topilmalar"]]


def test_royxat_yaroqli():
    assert len(izlar()) > 100
    for birikma, nisbat in izlar().items():
        assert birikma == birikma.lower() and 2 <= len(birikma.split()) <= 3 and nisbat >= 2.5


def test_tarjima_izi_va_orni():
    birikma = "yetarli darajada"
    matn = f"Bu {birikma} rost."
    topilma = tekshir(matn)["topilmalar"][0]
    assert topilma.tur == "tarjima izi"
    assert matn[topilma.joy:topilma.joy + topilma.uzunlik] == birikma


def test_bosh_harf_va_oddiy_apostrof_bilan_ham_topiladi():
    natija = turlar("Yetarli darajada o'zgardi")
    assert ("tarjima izi", "Yetarli darajada") in natija
    assert ("imlo", "o'zgardi") in natija


def test_tinish_belgisidan_otmaydi():
    assert turlar("Buni yetarli, darajada farq bor.") == []


def test_kalka_soz_ichida_topilmaydi():
    assert turlar("Bu asar tomonidan yozilgan")[0] == ("kalka", "tomonidan")
    assert turlar("Otatomonidan gap ketdi") == []


def test_uzun_gap_va_ning_zanjiri():
    assert turlar(" ".join(["soʻz"] * UZUN_GAP) + ".") == []
    assert turlar(" ".join(["soʻz"] * (UZUN_GAP + 1)) + ".")[0][0] == "uzun gap"
    assert turlar("Akamning doʻstining uyining eshigi ochiq.")[0][0] == "ning zanjiri"


def test_edi_faqat_kop_bolsa():
    assert turlar("Kelgan edi. " * EDI_KOPI) == []
    assert len(turlar("Kelgan edi. " * (EDI_KOPI + 1))) == EDI_KOPI + 1


def test_kirill_matn():
    natija = tekshir("Бу етарли даражада рост.")
    assert natija["kirill"] and natija["sanoq"]["tarjima izi"] == 1


def test_abzatslar():
    assert abzatslar("bir\nikki\n\nuch\n") == ["bir ikki", "uch"]
    assert abzatslar("bir\nikki\n") == ["bir", "ikki"]
    assert tekshir("")["sozlar"] == 0
