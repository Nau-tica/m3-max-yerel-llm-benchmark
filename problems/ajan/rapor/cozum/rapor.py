from okuyucu import satislari_oku

ALFABE = "abcçdefgğhıijklmnoöprsştuüvyz"


def _anahtar(ad: str):
    kucuk = ad.replace("İ", "i").replace("I", "ı").lower()
    return [ALFABE.index(c) if c in ALFABE else 100 + ord(c) for c in kucuk]


def il_toplamlari(metin: str) -> list[tuple[str, int]]:
    """İl başına toplam adet; Türk alfabesine göre il adına sıralı."""
    toplam = {}
    for s in satislari_oku(metin):
        toplam[s["il"]] = toplam.get(s["il"], 0) + s["adet"]
    return sorted(toplam.items(), key=lambda kv: _anahtar(kv[0]))
