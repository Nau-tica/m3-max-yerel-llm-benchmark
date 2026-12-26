# DeepSeek V4.1 Flash 1214 (2-bit) — M3 Max 128 GB Hız ve Hibrit SSD Denemesi

> **Not:** Bu belge, `harness/bench.py` otomasyonu dışındaki 26 Aralık 2026 tarihli özel hız, hibrit disk ve canlı `XHigh` ajan denemelerinin özetidir. Tekrarlanabilir otomatik koşu dosyaları ve tabloları için: [SONUCLAR.md](SONUCLAR.md).

<p><img src="grafik/deepseek-1214-xhigh.png" alt="DeepSeek V4.1 Flash 1214 Hibrit ve XHigh canlı ölçüm özeti" width="100%"></p>

## Donanım ve Model

| Bileşen | Ayrıntı |
|---|---|
| Bilgisayar | Apple M3 Max · 128 GB birleşik bellek · macOS |
| Harici SSD | 1 TB Kingston NV3 NVMe, 10 Gbps JMicron USB kutu (APFS) |
| Ölçülen harici disk hızı (`F_NOCACHE`, 8 GiB × 2 tur) | ~955 MB/sn yazma · ~900 MB/sn sıralı okuma · ~719–735 MB/sn 1 MiB rastgele okuma |
| Model | [AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-DwarfStar-GGUF](https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-DwarfStar-GGUF) (`IQ2_XXS-Q2_K-imatrix`, tek dosya **365,71 GB**) |
| Motorlar | [antirez/ds4](https://github.com/antirez/ds4) → [Chida82/sf-ds4-1flash](https://github.com/Chida82/sf-ds4-1flash) (yerel hibrit okuma yamalı) |

Modelin tamamı 128 GB birleşik belleğe sığmadığı için tüm denemeler Metal + SSD akışı (`--metal --ssd-streaming`) ile yapıldı.

---

## 1. Adım Adım Hız Artışı (Aynı Donanım, Ek Masraf Yok)

| Aşama | Kurulum | İlk yanıt / Prefill | Üretim hızı | Temel gözlem |
|---|---|---:|---:|---|
| 1. İlk kurulum | `antirez/ds4`, arka planda Qwen4-35B açık (~30 GB RAM), RAM uzman önbelleği **35,3 GiB** (`3.810` uzman) | ~323–420 sn (taze prefill) | **2,51 – 3,02 tok/sn** | Koşu başına 311–478 GB SSD okundu; 10 Gbps USB hattı %100 tavan yaptı. |
| 2. Tam RAM önbelleği | Qwen kapatıldı, RAM uzman önbelleği **73,5 GiB** (`7.930` uzman) | ~159–168 sn (taze prefill) | **6,57 – 7,94 tok/sn** (tepe `11,03`) | Prefill ~2,5×, üretim ~2,7×–3× hızlandı; 10 Gbps kutu hâlâ darboğazdı (`701–790 MB/sn`). |
| 3. Motor değişikliği | `sf-ds4-1flash` + **86 GiB** uzman önbelleği | 2,98 sn (hazır kısa) · 5,49–9,10 sn (uzun) | **8,58 – 10,48 tok/sn** (devam) | 88 GiB denemesinde sabit ağırlıklar kilitlenemedi; harici 10 Gbps SSD 20 tok/sn hedefini kesti. |
| 4. Hibrit SSD | Ana ağırlıkları içeren ilk **162,96 GB** dahili SSD'ye kopyalandı; **188,83 GiB** Engram bölümü harici Kingston NVMe'de bırakıldı | **15,14 sn** (339 tok) · **2,08 – 3,27 sn** (hazır devam) | **17,37 – 19,15 tok/sn** (dinlenmiş) | Aynı yazılım sorusunda devam hızı `10,60 → 18,80 tok/sn` (+%77). Yoğun yük sonunda ısınmayla `12,07 – 12,45 tok/sn`. |
| 5. Canlı `XHigh` testi | Hibrit kurulum, gerçek ajan + araç kullanımı, `XHigh` düşünme açık | **5,58 sn** girdi · **~25–28 sn** ilk görünür metin | **17,54 tok/sn** ort. · **19,54 tok/sn** (en hızlı 50 tok.) | Bekleme sunucu gecikmesi değil; ilk metin öncesi **350+ düşünme tokenı** üretildi. |

### Sadece Harici Kingston vs Hibrit SSD (Aynı Yazılım Sorusu)

Aynı model ağırlıkları, aynı istem ve aynı örnekleme ayarlarıyla birebir karşılaştırma:

| Ölçüm | Sadece Harici Kingston (10 Gbps) | Hibrit (Dahili + Kingston) |
|---|---:|---:|
| İlk metin (339 token girdi) | 78,65 sn | **15,14 sn** |
| 256 token üretim | 7,74 tok/sn | **17,37 tok/sn** |
| Devam sorusunda ilk metin | 6,32 sn | **2,61 sn** |
| Devamda 128 token üretim | 10,60 tok/sn | **18,80 tok/sn** (+%77) |

---

## 2. Canlı `XHigh` Ölçümü ve İlk Yanıtın Anatomisi

Hibrit kurulumda yüksek düşünme (`XHigh`) açıkken gerçek bir geliştirici isteği sunucu kayıtlarından canlı izlendi:

| Ölçüm | Sonuç |
|---|---:|
| İlk girdinin işlenmesi | **5,58 sn** |
| İlk görünür yanıt metni | **~25–28 sn** *(sunucu kaydından hesaplandı)* |
| Ortalama üretim hızı | **17,54 tok/sn** |
| En hızlı 50 tokenlık bölüm | **19,54 tok/sn** |
| İlk araç çalıştırma | **41,63 sn** |
| İkinci turdaki ilk 150 token | **16,48 tok/sn** |

### 25–28 saniye nereye gitti?

Önbellek düzgün çalıştığı için ilk girdi **5,58 saniyede** işlendi. İlk metnin ekrana gelmesi arasındaki yaklaşık **20 saniye** boyunca sunucu boş beklemedi; model ilk açıklamasını yazmadan önce **350'den fazla düşünme tokenı** üretti (`350+ tok ÷ ~17,5 tok/sn ≈ 20 sn`).

### Günlük kullanım dengesi

| Düşünme düzeyi | Tipik ilk görünür metin | Uygun kullanım |
|---|---|---|
| `Off` / `Low` | **~2–6 sn** | Rutin dosya inceleme, küçük kod düzenlemeleri, hızlı soru-cevap |
| `Medium` / `XHigh` | **~25–28 sn** | Zor hata ayıklama, çok adımlı düzenleme ve kritik mimari kararlar |

---

## 3. İzole Kalite Kıyaslaması: DeepSeek 1214 (2-bit) vs Qwen4-35B (6-bit)

İlk kurulum aşamasında (8K bağlam, aynı istemler) iki model izole görevlerde karşılaştırıldı:

| Görev | Qwen4-35B-A3B (`oQ6e-mtp`, tamamen RAM'de) | DeepSeek V4.1 Flash 1214 (`IQ2_XXS/Q2_K`, SSD streaming) |
|---|---|---|
| Isınmış üretim hızı | **98,7 – 115,5 tok/sn** | 2,5–3,0 (Qwen açık) → 6,6–7,9 (tam RAM) → **17,5–19,5** (hibrit) |
| Python kodlama (15 birim testi) | **13 / 15** *(2 sınır hatası + 1.024 token kesintisi)* | **15 / 15 (%100)** *(664 token, temiz bitiş)* |
| 8 kısıtlı Türkçe talimat | **8 / 8** *(45 kelime özet)* | **8 / 8** *(49 kelime özet)* |

> Qwen4-35B'nin otomatik `harness/bench.py` skorları için [SONUCLAR.md](SONUCLAR.md) dosyasına bakabilirsiniz.

---

## 4. Bilinen Sınırlar

- **Isınma (termal düşüş):** Mac dinlenmişken hibrit düzende `18,85–19,15 tok/sn` görülürken yoğun peş peşe testlerin sonunda hız `12,07–12,45 tok/sn` bandına geriliyor. Güç ayarlarında adaptörde Yüksek Güç modu henüz ayrı ölçülmedi.
- **Sıcaklık ve disk yükü duyarlılığı:** Ölçümler az sayıda gerçek çalışma turundan alınmıştır; önbellek durumu, girdi uzunluğu ve arka plan disk etkinliğine göre değişebilir.
- **20+ tok/sn üzeri:** Mevcut harici kutu 10 Gbps (USB 3.2 Gen 2) ile sınırlıdır; Engram okuması hâlâ bu hattan geçmektedir.
