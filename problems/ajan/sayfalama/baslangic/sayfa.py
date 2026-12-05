"""Basit sayfalama yardımcıları. Sayfalar 1'den başlar."""


def sayfa_sayisi(toplam: int, boyut: int) -> int:
    """`toplam` öğe `boyut`'luk sayfalara bölününce kaç sayfa olur? 0 öğe = 0 sayfa."""
    return toplam // boyut


def sayfala(ogeler: list, sayfa: int, boyut: int) -> list:
    """`sayfa` numaralı sayfadaki öğeleri döndür. Aralık dışı sayfa boş liste döner."""
    bas = sayfa * boyut
    return ogeler[bas:bas + boyut]
