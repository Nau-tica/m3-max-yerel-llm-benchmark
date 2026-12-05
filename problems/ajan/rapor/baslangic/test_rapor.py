import unittest
from okuyucu import satislari_oku
from rapor import il_toplamlari

CSV = """il,urun,adet
İzmir,kalem,3
Çorum, defter ,2
Bursa,kalem,5

Ankara,silgi,1
Iğdır,kalem,4
Çorum,kalem,6
Istanbul,kalem,1
"""


class Test(unittest.TestCase):
    def test_okuma(self):
        r = satislari_oku(CSV)
        self.assertEqual(len(r), 7)
        self.assertEqual(r[1], {"il": "Çorum", "urun": "defter", "adet": 2})

    def test_toplam(self):
        self.assertEqual(il_toplamlari(CSV), [
            ("Ankara", 1), ("Bursa", 5), ("Çorum", 8), ("Iğdır", 4), ("Istanbul", 1), ("İzmir", 3)])
