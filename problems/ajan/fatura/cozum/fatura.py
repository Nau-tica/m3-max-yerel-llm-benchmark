from decimal import Decimal, ROUND_HALF_UP

KURUS = Decimal("0.01")
GECERLI_ORANLAR = (0, 1, 10, 20)


def kalem_tutari(adet: int, birim_fiyat: str) -> Decimal:
    """KDV hariç satır tutarı, kuruşa yuvarlanmış (yarım yukarı)."""
    return (Decimal(adet) * Decimal(birim_fiyat)).quantize(KURUS, rounding=ROUND_HALF_UP)


def fatura_ozeti(kalemler: list[dict]) -> dict:
    ara = Decimal("0"); kdv = {}
    for k in kalemler:
        if k["kdv_orani"] not in GECERLI_ORANLAR or k["adet"] < 1:
            raise ValueError(k)
        t = kalem_tutari(k["adet"], k["birim_fiyat"])
        v = (t * k["kdv_orani"] / Decimal(100)).quantize(KURUS, rounding=ROUND_HALF_UP)
        ara += t; kdv[k["kdv_orani"]] = kdv.get(k["kdv_orani"], Decimal("0.00")) + v
    return {"ara_toplam": ara, "kdv": kdv, "genel_toplam": ara + sum(kdv.values(), Decimal("0"))}
