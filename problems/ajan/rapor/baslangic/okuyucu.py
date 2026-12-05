import csv
import io


def satislari_oku(metin: str) -> list[dict]:
    """'il,urun,adet' başlıklı CSV metnini okur. Her satır: {"il": str, "urun": str, "adet": int}.
    Boş satırlar atlanır; il ve ürün adlarının başındaki/sonundaki boşluklar temizlenir."""
    return [dict(r) for r in csv.DictReader(io.StringIO(metin))]
