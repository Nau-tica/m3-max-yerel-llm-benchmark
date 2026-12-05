from decimal import Decimal, ROUND_HALF_UP

KURUS = Decimal("0.01")
GECERLI_ORANLAR = (0, 1, 10, 20)


def kalem_tutari(adet: int, birim_fiyat: str) -> Decimal:
    """KDV hariç satır tutarı, kuruşa yuvarlanmış (yarım yukarı)."""
    return (Decimal(adet) * Decimal(birim_fiyat)).quantize(KURUS, rounding=ROUND_HALF_UP)


def fatura_ozeti(kalemler: list[dict]) -> dict:
    """Fatura özetini hesapla.

    Her kalem: {"ad": str, "adet": int, "birim_fiyat": str, "kdv_orani": int}.
    - Satır tutarı `kalem_tutari` ile hesaplanır.
    - KDV her satır için ayrı hesaplanır ve kuruşa yuvarlanır (yarım yukarı),
      sonra orana göre toplanır.
    - kdv_orani GECERLI_ORANLAR dışındaysa ya da adet < 1 ise ValueError.
    Dönüş: {"ara_toplam": Decimal, "kdv": {oran: Decimal, ...}, "genel_toplam": Decimal}
    "kdv" sözlüğünde yalnızca faturada geçen oranlar bulunur.
    """
    raise NotImplementedError
