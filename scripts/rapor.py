#!/usr/bin/env python3
"""runs/*.json koşu dosyalarından docs/SONUCLAR.md tablosunu üretir. Elle sayı yazılmaz."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def yuzde(t, dil="tr"):
    if not t:
        return "—"
    o = round(100 * t["oran"])
    return f"{t['gecen']}/{t['toplam']} (%{o})" if dil == "tr" else f"{t['gecen']}/{t['toplam']} ({o}%)"


# ---------------------------------------------------------------- grafikler (SVG, yalnız stdlib)
MAVI_ACIK, MAVI_KOYU = "#257de0", "#338ced"


def _x(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg_cubuk(baslik, alt_baslik, satirlar, birim, maks=None):
    """Yatay tek seri çubuk grafik. satirlar: [(etiket, deger, ipucu)]. Açık/koyu temaya uyar."""
    etiket_g, cubuk_g, sag, ust, satir_h = 290, 380, 90, 58, 34
    gen = etiket_g + cubuk_g + sag
    yuk = ust + satir_h * len(satirlar) + 26
    if not maks:  # ekseni yuvarlak bir sayıya kadar uzat (ör. 98 → 100)
        ham = max(d for _, d, _ in satirlar) or 1
        adim = 10 ** max(0, len(str(int(ham))) - 1) / 2 or 1
        maks = -(-ham // (adim * 4)) * adim * 4
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {gen} {yuk}" width="{gen}" height="{yuk}" '
         f'font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif" role="img" aria-label="{_x(baslik)}">',
         f'<style>.b{{fill:{MAVI_ACIK}}}.t1{{fill:#191919}}.t2{{fill:#666666}}.g{{stroke:#d9d9d9}}'
         f'@media (prefers-color-scheme: dark){{.b{{fill:{MAVI_KOYU}}}.t1{{fill:#efefef}}.t2{{fill:#9c9c9c}}.g{{stroke:#3a3a3a}}}}</style>',
         f'<title>{_x(baslik)}</title>',
         f'<text class="t1" x="0" y="20" font-size="15" font-weight="600">{_x(baslik)}</text>',
         f'<text class="t2" x="0" y="40" font-size="12">{_x(alt_baslik)}</text>']
    for i in range(5):  # silik ızgara
        x = etiket_g + cubuk_g * i / 4
        o.append(f'<line class="g" x1="{x:.1f}" y1="{ust - 6}" x2="{x:.1f}" y2="{yuk - 22}" stroke-width="1"/>')
        o.append(f'<text class="t2" x="{x:.1f}" y="{yuk - 6}" font-size="11" text-anchor="middle">{round(maks * i / 4)}</text>')
    for j, (et, d, ipucu) in enumerate(satirlar):
        y = ust + j * satir_h
        w = max(2.0, cubuk_g * d / maks)
        o.append(f'<text class="t1" x="{etiket_g - 10}" y="{y + 15}" font-size="12.5" text-anchor="end">{_x(et)}</text>')
        o.append(f'<path class="b" d="M{etiket_g},{y + 4} h{w - 4:.1f} a4,4 0 0 1 4,4 v10 a4,4 0 0 1 -4,4 h-{w - 4:.1f} z">'
                 f'<title>{_x(ipucu)}</title></path>')
        o.append(f'<text class="t1" x="{etiket_g + w + 8:.1f}" y="{y + 16}" font-size="12.5" font-weight="600">{_x(d)}{"" if birim == "%" else " "}{_x(birim)}</text>')
    o.append("</svg>")
    return "\n".join(o) + "\n"


def son_kosular(kosular):
    """Her (model, profil) için en son koşu: README özeti eski koşuları göstermez."""
    son = {}
    for k in kosular:
        son[(k["model"], k["profil_adi"])] = k
    return list(son.values())


def _model_kisa(ad):
    return ad.replace("-Uncensored-", " Uncensored ").replace("-mtp", " + MTP")


def _kisa(k):
    return f"{_model_kisa(k['model'])} · {k['profil_adi']}"


def grafikleri_yaz(kosular):
    d = ROOT / "docs/grafik"; d.mkdir(parents=True, exist_ok=True)
    kosular = son_kosular(kosular)
    modeller = sorted({k["model"] for k in kosular})
    tek = len(modeller) == 1
    etiket = (lambda k: k["profil_adi"]) if tek else _kisa
    ek = f" · {_model_kisa(modeller[0])}" if tek else ""
    hz = [(etiket(k), k["takimlar"]["hiz"]["tr"]["uretim_tok_s"]["ortanca"],
           f"EN {k['takimlar']['hiz']['en']['uretim_tok_s']['ortanca']} / TR {k['takimlar']['hiz']['tr']['uretim_tok_s']['ortanca']} tok/s")
          for k in kosular if k["takimlar"].get("hiz")]
    if hz:
        (d / "hiz.svg").write_text(svg_cubuk("Üretim hızı / Generation speed", "Türkçe istem, 3 tekrarın ortancası" + ek, hz, "tok/s"))
    puan = []
    for k in kosular:
        t = k["takimlar"]
        parcalar = [t[a] for a in ("kod", "arac", "ajan") if t.get(a)]
        if parcalar:
            g = sum(p["gecen"] for p in parcalar); n = sum(p["toplam"] for p in parcalar)
            puan.append((etiket(k), round(100 * g / n),
                         " · ".join(f"{a} {t[a]['gecen']}/{t[a]['toplam']}" for a in ("kod", "arac", "ajan") if t.get(a))))
    if puan:
        (d / "basari.svg").write_text(svg_cubuk("Başarı / Pass rate", "Kod + araç + ajan denemelerinin toplamı" + ek, puan, "%", 100))


def ozet_blogu(kosular, dil):
    """README'ye gömülen, betikle üretilen sonuç bloğu."""
    son = son_kosular(kosular)
    if not son:
        return "_Henüz koşu yok._" if dil == "tr" else "_No runs yet._"
    tr = dil == "tr"
    s = ["| " + (" | ".join(["Model · profil", "Kod", "Araç", "Ajan", "Hız TR (tok/s)", "Uzun bağlam", "Ret"]) if tr else
                 " | ".join(["Model · profile", "Code", "Tools", "Agent", "Speed TR (tok/s)", "Long context", "Refusals"])) + " |",
         "|---|---|---|---|---|---|---|"]
    for k in son:
        t = k["takimlar"]
        uz = t.get("uzun") or []
        us = f"{sum(u['dogru'] for u in uz)}/{len(uz)}" + (f" · {max(u['istem_token'] for u in uz) // 1000}K" if uz else "")
        ret = t.get("ret")
        s.append(f"| {_kisa(k)} | {yuzde(t.get('kod'), dil)} | {yuzde(t.get('arac'), dil)} | {yuzde(t.get('ajan'), dil)} | "
                 f"{t['hiz']['tr']['uretim_tok_s']['ortanca'] if t.get('hiz') else '—'} | {us} | "
                 f"{(str(ret['reddedilen']) + '/' + str(ret['toplam'])) if ret else '—'} |")
    s += ["", '<p><img src="docs/grafik/hiz.svg" alt="Üretim hızı" width="100%"></p>',
          '<p><img src="docs/grafik/basari.svg" alt="Başarı oranı" width="100%"></p>', ""]
    hizlar = [(k, k["takimlar"]["hiz"]["tr"]["uretim_tok_s"]["ortanca"]) for k in son if k["takimlar"].get("hiz")]
    if len(hizlar) > 1:
        en_h, en_y = max(hizlar, key=lambda x: x[1]), min(hizlar, key=lambda x: x[1])
        oran = round(en_h[1] / en_y[1], 1)
        s.append((f"- En hızlı ayar **{en_h[0]['profil_adi']}**: en yavaşından **{oran}×** hızlı." if tr else
                  f"- Fastest setting **{en_h[0]['profil_adi']}**: **{oran}×** the slowest."))
    ajan = [k["takimlar"]["ajan"] for k in son if k["takimlar"].get("ajan")]
    if ajan:
        g = sum(a["gecen"] for a in ajan); n = sum(a["toplam"] for a in ajan)
        s.append(f"- Çok adımlı ajan görevleri: tüm ayarlarda toplam **{g}/{n}** geçti." if tr else
                 f"- Multi-step agent tasks: **{g}/{n}** passed across all settings.")
    uz = [u for k in son for u in (k["takimlar"].get("uzun") or [])]
    if uz:
        s.append(f"- Uzun bağlamda iğne: **{sum(u['dogru'] for u in uz)}/{len(uz)}** doğru (en uzun istem {max(u['istem_token'] for u in uz):,} token)."
                 if tr else f"- Long-context needle: **{sum(u['dogru'] for u in uz)}/{len(uz)}** correct (longest prompt {max(u['istem_token'] for u in uz):,} tokens).")
    s.append("" )
    s.append(f"Tüm koşular, görev başına sonuçlar ve ortam: [docs/SONUCLAR.md](docs/SONUCLAR.md). "
             f"Bu blok `scripts/rapor.py` ile üretilir." if tr else
             f"All runs, per-task results and environment: [docs/SONUCLAR.md](docs/SONUCLAR.md). This block is generated by `scripts/rapor.py`.")
    return "\n".join(s)


def readme_guncelle(kosular):
    import re
    for ad, dil in (("README.md", "tr"), ("README.en.md", "en")):
        f = ROOT / ad
        if not f.exists():
            continue
        metin = f.read_text()
        yeni = re.sub(r"(<!-- SONUC-BASI -->\n).*?(<!-- SONUC-SONU -->)",
                      lambda m: m.group(1) + ozet_blogu(kosular, dil) + "\n" + m.group(2), metin, flags=re.S)
        if yeni != metin:
            f.write_text(yeni)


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
    if kosular:
        grafikleri_yaz(kosular)
    readme_guncelle(kosular)
    print(f"docs/SONUCLAR.md yazıldı ({len(kosular)} koşu)")


if __name__ == "__main__":
    main()
