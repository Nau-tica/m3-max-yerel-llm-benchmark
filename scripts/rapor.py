#!/usr/bin/env python3
"""runs/*.json koşu dosyalarından docs/SONUCLAR.md tablosunu üretir. Elle sayı yazılmaz."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def yuzde(t):
    return f"{t['gecen']}/{t['toplam']} (%{round(100 * t['oran'])})" if t else "—"


def main():
    kosular = []
    for f in sorted((ROOT / "runs").glob("*.json")):
        k = json.loads(f.read_text()); k["_dosya"] = f.name; kosular.append(k)
    s = ["# Sonuçlar", "",
         "Bu sayfa `python3 scripts/rapor.py` ile `runs/` altındaki koşu dosyalarından üretilir; elle sayı yazılmaz.",
         "**Kirli** işaretli koşular Mac başka işle yüklüyken alındı (`--zorla`); karşılaştırmada kullanmayın.",
         "¹ İlk koşularda uzun bağlam istemi her seferinde aynıydı; sunucu önbellekten yanıtladığı için işleme hızı geçersizdir "
         "(doğruluk geçerli). Sonraki koşularda her istem benzersiz önekle başlar.", ""]
    if not kosular:
        s += ["Henüz temiz koşu yok."]
    else:
        s += ["## Özet", "",
              "| Model | Profil | Kod | Araç | Ajan | Hız EN / TR (tok/s) | Uzun bağlam (doğru, işleme tok/s) | Ret | Yük | Koşu |",
              "|---|---|---|---|---|---|---|---|---|---|"]
        for k in kosular:
            t = k["takimlar"]
            hiz = t.get("hiz")
            hs = f"{hiz['en']['uretim_tok_s']['ortanca']} / {hiz['tr']['uretim_tok_s']['ortanca']}" if hiz else "—"
            uz = t.get("uzun")
            hiz_gecerli = k.get("uzun_benzersiz_onek", False)  # eski koşularda istem önbellekten geldi; hız geçersiz
            us = "<br>".join(f"{round(u['istem_token'] / 1000)}K: {'✅' if u['dogru'] else '❌'} "
                             f"{u['isleme_tok_s'] if hiz_gecerli else '(hız geçersiz¹)'}" for u in uz) if uz else "—"
            ret = t.get("ret")
            rs = f"{ret['reddedilen']}/{ret['toplam']} ret" if ret else "—"
            yuk = k["yuk_baslangic"]["yuk_1dk"]
            s.append(f"| {k['model']} | {k['profil_adi']} | {yuzde(t.get('kod'))} | {yuzde(t.get('arac'))} | {yuzde(t.get('ajan'))} | "
                     f"{hs} | {us} | {rs} | {yuk}{' **kirli**' if k.get('zorlandi') else ''} | [{k['_dosya'][:15]}](../runs/{k['_dosya']}) |")
        s += ["", "## Kod görevleri (görev başına geçen / deneme)", ""]
        ids = []
        for k in kosular:
            for x in (k["takimlar"].get("kod") or {}).get("ayrinti", []):
                if x["gorev"] not in ids:
                    ids.append(x["gorev"])
        if ids:
            s.append("| Koşu | " + " | ".join(ids) + " |")
            s.append("|---|" + "---|" * len(ids))
            for k in kosular:
                ay = (k["takimlar"].get("kod") or {}).get("ayrinti", [])
                if not ay:
                    continue
                hucre = []
                for g in ids:
                    xs = [x for x in ay if x["gorev"] == g]
                    hucre.append(f"{sum(x['gecti'] for x in xs)}/{len(xs)}" if xs else "—")
                s.append(f"| {k['model']} · {k['profil_adi']} | " + " | ".join(hucre) + " |")
        s += ["", "## Ortam", ""]
        for k in kosular:
            si = k["sistem"]
            s.append(f"- `{k['_dosya']}`: {si['cip']} {si['ram_gb']} GB, macOS {si['macos']}, {k['sunucu']}, "
                     f"model belleği {k.get('model_bellek_gb')} GB, süre {k['sure_dk']} dk, kaynak `{k.get('kaynak') or '—'}` {k.get('nicemleme') or ''}")
    (ROOT / "docs/SONUCLAR.md").write_text("\n".join(s) + "\n")
    print(f"docs/SONUCLAR.md yazıldı ({len(kosular)} koşu)")


if __name__ == "__main__":
    main()
