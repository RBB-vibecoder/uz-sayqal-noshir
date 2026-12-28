import pytest

from sayqal.tekshiruv import tekshir

OGOHLANTIRISH = "oʻ/gʻ harfida noto'g'ri belgi (kerak: ʻ U+02BB)"


@pytest.mark.parametrize(
    ("matn", "xato_bor"),
    [
        ("OʻZBEKISTON", False),
        ("OʼZBEKISTON", True),
        ("GʼOYA", True),
        ("OʼBauer", False),
        ("oʼzbek", True),
    ],
)
def test_apostrof_ogohlantirishi(matn, xato_bor):
    ogohlantirishlar = tekshir({"tarjima": matn}, {"taklif": matn}, [])
    assert (OGOHLANTIRISH in ogohlantirishlar) == xato_bor
