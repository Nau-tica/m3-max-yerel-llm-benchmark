import unittest
from decimal import Decimal as D
from fatura import fatura_ozeti


class Test(unittest.TestCase):
    def test_ozet(self):
        r = fatura_ozeti([
            {"ad": "Kalem", "adet": 3, "birim_fiyat": "12.335", "kdv_orani": 20},
            {"ad": "Kitap", "adet": 2, "birim_fiyat": "45.50", "kdv_orani": 0},
            {"ad": "Ekmek", "adet": 5, "birim_fiyat": "7.25", "kdv_orani": 1},
            {"ad": "Silgi", "adet": 1, "birim_fiyat": "3.33", "kdv_orani": 20},
        ])
        self.assertEqual(r["ara_toplam"], D("167.59"))
        self.assertEqual(r["kdv"], {20: D("8.07"), 0: D("0.00"), 1: D("0.36")})
        self.assertEqual(r["genel_toplam"], D("176.02"))

    def test_hatalar(self):
        with self.assertRaises(ValueError):
            fatura_ozeti([{"ad": "x", "adet": 1, "birim_fiyat": "1", "kdv_orani": 18}])
        with self.assertRaises(ValueError):
            fatura_ozeti([{"ad": "x", "adet": 0, "birim_fiyat": "1", "kdv_orani": 20}])

    def test_bos(self):
        self.assertEqual(fatura_ozeti([]), {"ara_toplam": D("0"), "kdv": {}, "genel_toplam": D("0")})
