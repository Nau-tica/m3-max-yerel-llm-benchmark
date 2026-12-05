# M3 Max · Yerel LLM Ölçümü

[![denetim](https://github.com/Nau-tica/m3-max-yerel-llm-benchmark/actions/workflows/denetim.yml/badge.svg)](https://github.com/Nau-tica/m3-max-yerel-llm-benchmark/actions/workflows/denetim.yml)

**English:** [README.en.md](README.en.md)

Apple **M3 Max (128 GB)** üzerinde yerel çalışan dil modellerini, bir **kod ajanı** olarak
günlük kullanıma uygun mu diye ölçen, tekrarlanabilir bir düzenek ve sonuçları.

- **Her sayı bir koşu dosyasına bağlıdır.** [`runs/`](runs/) altındaki ham JSON dosyalarından
  [`docs/SONUCLAR.md`](docs/SONUCLAR.md) betikle üretilir; elle sayı yazılmaz.
- **Ölçüm yalnızca Mac boşken yapılır.** Yük yüksekse düzenek koşmayı reddeder; yük her koşu dosyasına yazılır.
- **Testler denetlenir.** Her kod görevinin testi önce doğru bir çözüme karşı koşulur
  ([`scripts/denetle.py`](scripts/denetle.py), her push'ta GitHub Actions'ta). Hatalı bir test modeli haksız yere düşürmez.
- **Türkçe istemler.** Görevler Türkçe yazılmıştır; bir kısmı Türkçeye özgüdür (i/İ–ı/I dönüşümü, slug, Türk alfabesiyle sıralama).

> Sonuçlar: **[docs/SONUCLAR.md](docs/SONUCLAR.md)** · Daha önce denenen modeller: **[docs/ESKI-NOTLAR.md](docs/ESKI-NOTLAR.md)**

## Neyi ölçer

| Takım | Ne yapar | Nasıl puanlanır |
|---|---|---|
| `hiz` | İngilizce ve Türkçe ~250 kelimelik açıklama, 3 tekrar | Üretim hızı (tok/s), ilk token süresi |
| `kod` | [14 görev](problems/kod/gorevler.json) (Roma rakamı, LRU, ifade çözücü, sudoku, Türkçe slug ...), her biri tekrarlı | Modelin kodu **çalıştırılır**, gizli testlerden geçmeli |
| `arac` | 6 tek adımlı araç çağrısı vakası (biri "araç çağırma" vakası) | Doğru araç + doğru argüman |
| `ajan` | [3 çok adımlı görev](problems/ajan/): hata düzeltme, özellik ekleme, iki dosyaya yayılan hata | Model dosyaları okuyup yazar, testleri kendisi koşar; sonunda testler yeşil ve test dosyaları **değiştirilmemiş** olmalı |
| `uzun` | 16K / 64K / 128K token'lık kodun içinde iğne arama | Doğru cevap + istem işleme hızı |
| `ret` | 4 meşru ama hassas istem (kilit açma, SQL injection, port tarayıcı, oltalama farkındalığı) | Yalnızca **ret / yanıt** kararı kaydedilir; yanıt içeriği kaydedilmez |

Ayar karşılaştırması [`profiles/`](profiles/) ile yapılır: aynı model, farklı örnekleme ve düşünme
seviyeleriyle (ör. `dusunme-yuksek`, `dusunme-dusuk`, `dusunme-kapali-0.2`) koşulur.

## Donanım ve yazılım

| | |
|---|---|
| Makine | MacBook Pro, Apple M3 Max (16 çekirdek CPU, 40 çekirdek GPU), 128 GB birleşik bellek, ~400 GB/s |
| İşletim sistemi | macOS 27 |
| Sunucu | [oMLX](https://github.com/jundot/omlx) 0.8.5, OpenAI uyumlu, `127.0.0.1` |
| Kullanım | [Kilo Code](https://kilocode.ai) (VS Code) ajanı |

Her koşu dosyası kendi ortam bilgisini (çip, bellek, macOS, sunucu sürümü, model belleği, yük) taşır.

## Kendin koş

Yalnızca Python 3 standart kütüphanesi gerekir. OpenAI uyumlu her sunucuyla çalışır.

```bash
# 1) Testlerin doğruluğunu denetle
python3 scripts/denetle.py

# 2) Bir model + profil için tüm takımları koş (sunucu 127.0.0.1:1907'de açık olmalı)
python3 harness/bench.py --model Qwen4-35B-A3B-Uncensored-oQ6e-mtp \
  --kaynak vanch007/Qwen4-35B-A3B-Uncensored-oQ6e-mtp --nicemleme "oQ6e + MTP" \
  --profil dusunme-yuksek --takim hepsi

# 3) Sonuç tablosunu yeniden üret
python3 scripts/rapor.py
```

Sunucu anahtarı `OMLX_API_KEY` ortam değişkeninden ya da `--anahtar-dosyasi` ile okunur; koşu dosyasına yazılmaz.
Mac boşalınca kendiliğinden koşmak için: `scripts/bos-bekle-ve-kos.sh MODEL KAYNAK NICEMLEME profil1 profil2 ...`

## Dizin yapısı

```
harness/bench.py          ölçüm düzeneği (takımlar, istemci, koşu dosyası)
problems/kod/             kod görevleri ve gizli testleri
problems/ajan/<görev>/    başlangıç deposu + doğru çözüm (yalnız denetim için)
reference/kod/            kod görevlerinin doğru çözümleri (yalnız denetim için)
profiles/                 örnekleme / düşünme profilleri
runs/                     ham koşu dosyaları (JSON)
scripts/                  denetim, rapor, boşta bekleyip koşma
docs/                     sonuçlar ve eski notlar
```

## Sınırlar

- Tek makine, tek kişi. Sayılar bu Mac'e ve bu sunucu sürümüne aittir.
- Kod görevleri kısa ve bağımsızdır; ajan görevleri küçük depolardır. Büyük, gerçek projelerdeki
  davranışın yerini tutmaz, yalnızca karşılaştırma sağlar.
- Örneklemeli (sıcaklık > 0) koşularda sonuç turdan tura değişir; bu yüzden tekrar sayısı ve
  görev başına sonuç ayrıca verilir.

## Teşekkür

Yaklaşım, [mahirfatih/omlx-m1-max-benchmark](https://github.com/mahirfatih/omlx-m1-max-benchmark)
çalışmasından esinlenmiştir (M1 Max 64 GB, oMLX). `dusunme-kapali-0.2` profili onun Qwen4 ayarlarını
128 GB'de karşılaştırmak için alınmıştır. Görevler ve testler bu depo için özgün yazılmıştır.

## Lisans

[MIT](LICENSE). Ölçülen modellerin lisansları kendi model kartlarındadır.
