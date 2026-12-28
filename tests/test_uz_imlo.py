import pytest

from uz_imlo import apostrof, apostrof_xatolari, kirill_lotin


@pytest.mark.parametrize(
    ("matn", "kutilgan"),
    [
        ("o‘zbek o’zbek o`zbek oʼzbek", "oʻzbek oʻzbek oʻzbek oʻzbek"),
        ("ma’no ma‘no ma`no", "maʼno maʼno maʼno"),
        ("O‘Bauer O’Bauer", "OʼBauer OʼBauer"),
        ("'olma' ‘olma’", "'olma' ‘olma’"),
        ("«bog'»", "«bogʻ»"),
    ],
)
def test_apostrof(matn, kutilgan):
    assert apostrof(matn) == kutilgan
    assert apostrof(kutilgan) == kutilgan


def test_apostrof_xatolari_orni():
    assert apostrof_xatolari("bu o'zbek") == [(4, "'", "ʻ")]
    assert apostrof_xatolari("bu oʻzbek maʼno") == []


@pytest.mark.parametrize(
    ("matn", "kutilgan"),
    [
        ("Ўзбекистон", "Oʻzbekiston"),
        ("ЎЗБЕКИСТОН", "OʻZBEKISTON"),
        ("ғоя, маъно", "gʻoya, maʼno"),
        ("Ер ва дунё", "Yer va dunyo"),
        ("Шаҳар чеккаси", "Shahar chekkasi"),
        ("милиция, цирк", "militsiya, sirk"),
        ("lotincha matn", "lotincha matn"),
    ],
)
def test_kirill_lotin(matn, kutilgan):
    assert kirill_lotin(matn) == kutilgan
