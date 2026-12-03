"""XBT: ta'til arizasi qoidalari (US-03 spetsifikatsiyasi asosida)."""
from datetime import date

YILLIK_TATIL = 21  # yillik asosiy mehnat ta'tili, kalendar kunlarda


def tatil_kunlari(boshlanish: date, tugash: date) -> int:
    """Ta'til kunlari soni: boshlanish va tugash kunlari ham kiradi."""
    if not isinstance(boshlanish, date) or not isinstance(tugash, date):
        raise TypeError("sana datetime.date turida bo'lishi kerak")
    if tugash < boshlanish:
        raise ValueError("tugash sanasi boshlanishdan oldin bo'lishi mumkin emas")
    return (tugash - boshlanish).days + 1


def qolgan_kunlar(olingan: int, yillik: int = YILLIK_TATIL) -> int:
    """Joriy yil uchun qolgan ta'til kunlari."""
    if isinstance(olingan, bool) or not isinstance(olingan, int):
        raise TypeError("olingan kunlar butun son bo'lishi kerak")
    if olingan < 0 or olingan > yillik:
        raise ValueError("olingan kunlar 0 va yillik me'yor oralig'ida bo'lishi kerak")
    return yillik - olingan


def ariza_tekshir(boshlanish: date, tugash: date, olingan: int) -> int:
    """Arizani tekshiradi va so'ralgan kunlar sonini qaytaradi.

    So'ralgan kunlar qolgan kunlardan ko'p bo'lsa ValueError beradi.
    """
    kunlar = tatil_kunlari(boshlanish, tugash)
    qoldiq = qolgan_kunlar(olingan)
    if kunlar >= qoldiq:
        raise ValueError(f"so'ralgan {kunlar} kun, qolgan {qoldiq} kun")
    return kunlar
