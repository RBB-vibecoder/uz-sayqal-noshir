import pytest

from sayqal.sinov import tasodif_ehtimoli, xulosa


def test_malum_qiymatlar():
    assert tasodif_ehtimoli(0, 0) == 1
    assert tasodif_ehtimoli(5, 5) == 1
    assert tasodif_ehtimoli(10, 0) == pytest.approx(2 / 1024)
    assert tasodif_ehtimoli(33, 27) == tasodif_ehtimoli(27, 33) == pytest.approx(0.519, abs=0.001)


def test_xulosa():
    assert "ishonchli emas" in xulosa(33, 27)
    assert xulosa(25, 5).startswith("Farq ishonchli:")
