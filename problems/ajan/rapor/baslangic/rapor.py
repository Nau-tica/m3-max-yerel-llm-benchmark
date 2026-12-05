from okuyucu import satislari_oku

ALFABE = "abcçdefgğhıijklmnoöprsştuüvyz"


def il_toplamlari(metin: str) -> list[tuple[str, int]]:
    """İl başına toplam adet; Türk alfabesine göre il adına sıralı."""
    toplam = {}
    for s in satislari_oku(metin):
        toplam[s["il"]] = toplam.get(s["il"], 0) + s["adet"]
    return sorted(toplam.items())
