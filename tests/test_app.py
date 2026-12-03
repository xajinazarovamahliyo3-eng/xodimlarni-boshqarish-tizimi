from datetime import date

import pytest

from app import YILLIK_TATIL, ariza_tekshir, qolgan_kunlar, tatil_kunlari

D = date


@pytest.mark.parametrize("bosh, tug, kutilgan", [
    (D(2026, 12, 7), D(2026, 12, 7), 1),     # bir kunlik ta'til
    (D(2026, 12, 7), D(2026, 12, 20), 14),   # ikki hafta
    (D(2026, 12, 28), D(2027, 1, 4), 8),     # yil almashinuvi
    (D(2028, 2, 27), D(2028, 3, 1), 4),      # kabisa yili, 29-fevral
])
def test_tatil_kunlari(bosh, tug, kutilgan):
    assert tatil_kunlari(bosh, tug) == kutilgan


def test_tatil_kunlari_teskari_sana():
    with pytest.raises(ValueError):
        tatil_kunlari(D(2026, 12, 20), D(2026, 12, 7))


@pytest.mark.parametrize("noto_gri", ["2026-12-07", None, 20261207])
def test_tatil_kunlari_noto_gri_tur(noto_gri):
    with pytest.raises(TypeError):
        tatil_kunlari(noto_gri, D(2026, 12, 20))


@pytest.mark.parametrize("olingan, kutilgan", [(0, 21), (7, 14), (21, 0)])
def test_qolgan_kunlar(olingan, kutilgan):
    assert qolgan_kunlar(olingan) == kutilgan


@pytest.mark.parametrize("olingan", [-1, 22])
def test_qolgan_kunlar_chegaradan_tashqari(olingan):
    with pytest.raises(ValueError):
        qolgan_kunlar(olingan)


@pytest.mark.parametrize("olingan", [True, 3.5, "7"])
def test_qolgan_kunlar_noto_gri_tur(olingan):
    with pytest.raises(TypeError):
        qolgan_kunlar(olingan)


def test_ariza_oddiy():
    assert ariza_tekshir(D(2026, 12, 7), D(2026, 12, 11), olingan=0) == 5


def test_ariza_qoldiqqa_teng():
    # 7 kun olingan, 14 kun qolgan: aynan 14 kunlik ariza qabul qilinadi
    assert ariza_tekshir(D(2026, 12, 7), D(2026, 12, 20), olingan=7) == 14


def test_ariza_qoldiqdan_kop():
    with pytest.raises(ValueError):
        ariza_tekshir(D(2026, 12, 7), D(2026, 12, 21), olingan=7)


def test_yillik_me_yor():
    assert YILLIK_TATIL == 21
