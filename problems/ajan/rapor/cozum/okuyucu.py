import csv
import io


def satislari_oku(metin: str) -> list[dict]:
    """'il,urun,adet' başlıklı CSV metnini okur. Her satır: {"il": str, "urun": str, "adet": int}.
    Boş satırlar atlanır; il ve ürün adlarının başındaki/sonundaki boşluklar temizlenir."""
    return [{"il": r["il"].strip(), "urun": r["urun"].strip(), "adet": int(r["adet"])}
            for r in csv.DictReader(io.StringIO(metin)) if r.get("il")]
