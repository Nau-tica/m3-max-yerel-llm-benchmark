import unittest
from sayfa import sayfa_sayisi, sayfala


class Test(unittest.TestCase):
    def test_sayi(self):
        self.assertEqual(sayfa_sayisi(0, 10), 0)
        self.assertEqual(sayfa_sayisi(10, 10), 1)
        self.assertEqual(sayfa_sayisi(11, 10), 2)
        self.assertEqual(sayfa_sayisi(25, 7), 4)

    def test_sayfala(self):
        x = list(range(1, 24))
        self.assertEqual(sayfala(x, 1, 10), list(range(1, 11)))
        self.assertEqual(sayfala(x, 3, 10), [21, 22, 23])
        self.assertEqual(sayfala(x, 4, 10), [])
        self.assertEqual(sayfala(x, 0, 10), [])
