import pytest

from sayqal.kirish import imlo_belgilarini_tekisla


@pytest.mark.parametrize(
    ("matn", "kutilgan"),
    [
        ("o'zbek", "oʻzbek"),
        ("g'oya", "gʻoya"),
        ("ma'no", "maʼno"),
        ("O'Bauer", "OʼBauer"),
        ("O'Brayen", "OʼBrayen"),
        ("D'Artanyan", "DʼArtanyan"),
        ("O'ZBEKISTON", "OʻZBEKISTON"),
        ("G'OYA", "GʻOYA"),
        ("TO'G'RI SO'Z", "TOʻGʻRI SOʻZ"),
        ("OʼZBEKISTON", "OʻZBEKISTON"),
        ("MA'NO", "MAʼNO"),
        ("O'zbekiston", "Oʻzbekiston"),
        ("apostrofsiz matn", "apostrofsiz matn"),
    ],
)
def test_imlo_belgilarini_tekisla(matn, kutilgan):
    assert imlo_belgilarini_tekisla(matn) == kutilgan
