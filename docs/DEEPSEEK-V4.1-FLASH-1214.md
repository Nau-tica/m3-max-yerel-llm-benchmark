# DeepSeek V4.1 Flash 1214 (2-bit) — M3 Max 128 GB: Hibrit SSD, 256K Bağlam ve Yüksek Güç Ölçümleri

> **Not:** Bu belge, `harness/bench.py` otomasyonu dışındaki 26–27 Aralık 2026 tarihli hibrit disk, 64K–256K bağlam, termal stres (Otomatik vs Yüksek Güç) ve canlı üretim ajan ölçümlerinin özetidir. Tekrarlanabilir otomatik koşu dosyaları ve tabloları için: [SONUCLAR.md](SONUCLAR.md).

<p><img src="grafik/deepseek-1214-256k-canli.png" alt="DeepSeek V4.1 Flash 1214: 190K bağlamda 17-21 token/sn ve Yüksek Güç stres testi özeti" width="100%"></p>

## Donanım ve Güncel Çalışma Düzeni

| Bileşen | Ayrıntı |
|---|---|
| Bilgisayar | Apple M3 Max · 128 GB birleşik bellek · macOS (`AC Power` / **Yüksek Güç modu**) |
| Hibrit depolama | Ana ağırlıkları içeren ilk **162,96 GB** dahili Apple SSD'de · **188,83 GiB** Engram bölümü harici 1 TB Kingston NV3 NVMe'de (10 Gbps JMicron USB kutu, APFS) |
| Harici disk ölçümü (`F_NOCACHE`, 8 GiB × 2 tur) | ~955 MB/sn yazma · ~900 MB/sn sıralı okuma · ~719–735 MB/sn 1 MiB rastgele okuma |
| Model | [AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-DwarfStar-GGUF](https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-DwarfStar-GGUF) (`IQ2_XXS-Q2_K-imatrix`, tek dosya **365,71 GB**) |
| Motor | [Chida82/sf-ds4-1flash](https://github.com/Chida82/sf-ds4-1flash) (`56fd5bd` tabanlı yerel hibrit okuma yamalı) |
| Güncel sunucu parametreleri | `--metal --ssd-streaming --ssd-streaming-cache-experts 86GB --ctx 262144 --kv-ram-space 2GB --kv-cache-continued-interval-tokens 6144` · `DS4_METAL_DISABLE_V41_8K_CHUNK=1`, `DS4_METAL_V41_DECODE_KEEPALIVE=1` |

Modelin tamamı 128 GB birleşik belleğe sığmadığı için tüm denemeler Metal + SSD akışı (`--metal --ssd-streaming`) ile yapıldı.

---

## 1. Adım Adım Hız Yolculuğu (Aynı Donanım, Ek Masraf Yok)

| Aşama | Kurulum | İlk yanıt / Prefill | Üretim hızı | Temel bulgu |
|---|---|---:|---:|---|
| 1. İlk kurulum | `antirez/ds4`, arka planda Qwen4-35B açık (~30 GB RAM), **35,3 GiB** uzman önbelleği (`3.810` uzman) | ~323–420 sn (taze prefill) | **2,51 – 3,02 tok/sn** | Koşu başına 311–478 GB SSD okundu; 10 Gbps USB hattı %100 tavan yaptı. |
| 2. Tam RAM önbelleği | Qwen kapatıldı, **73,5 GiB** uzman önbelleği (`7.930` uzman) | ~159–168 sn (taze prefill) | **6,57 – 7,94 tok/sn** (tepe `11,03`) | Prefill ~2,5×, üretim ~2,7×–3× hızlandı; 10 Gbps kutu hâlâ darboğazdı. |
| 3. Motor değişikliği | `sf-ds4-1flash` + **86 GiB** uzman önbelleği (`8.457` yuva) | 2,98 sn (hazır kısa) · 5,49–9,10 sn (uzun) | **8,58 – 10,48 tok/sn** (devam) | 88 GiB'de sabit ağırlıklar kilitlenemedi; harici 10 Gbps SSD tavan yaptı. |
| 4. Hibrit SSD (64K, Otomatik güç) | **162,96 GB** dahili SSD + **188,83 GiB** harici Kingston | 15,14 sn (339 tok) · 2,08–3,27 sn (hazır) | **17,37 – 19,15 tok/sn** (dinlenmiş) · ~12,1–12,5 (yoğun ısınma) | Devam hızı `10,60 → 18,80 tok/sn` (+%77); tek pürüz uzun yükte ısınma düşüşüydü. |
| 5. **256K Bağlam + Yüksek Güç (27 Aralık canlı)** | `--ctx 262144` + Yüksek Güç modu + 2 GB RAM KV önbelleği | **96K soğuk prefill 245,5 tok/sn** · **99K önbellek yükleme 96,6 ms** | **16,8 – 18,0 ortanca · 20,21 tok/sn tur ort. · 21,51 tepe** | **189.757 token (~190K)** bağlama kadar hız bandı korundu; ısınma kaynaklı düşüş ortadan kalktı. |

---

## 2. 27 Aralık Canlı Üretim Telemetrisi (190K Bağlama Kadar)

27 Aralık 2026'da (`13:29–16:03`) gerçek çok adımlı kod ajanı işleri yürütülürken sunucu günlüğünden kaydedilen **56 tamamlanmış tur**, **2.060 üretim dilimi (50'şer token)** ve toplam **100.430 üretilen token** verisi:

### Bağlam Bandına Göre Canlı Üretim Hızı

| Bağlam aralığı | Dilim sayısı (`n`) | Ortanca hız | Ortalama hız | En hızlı 50-token dilimi | Öne çıkan canlı tur |
|---|---:|---:|---:|---:|---|
| `0K – 20K` | 8 | 16,97 tok/sn | 14,76 tok/sn | **21,51 tok/sn** | 6,4K başlangıç dilimi |
| `50K – 100K` | 225 | **17,09 tok/sn** | 16,98 tok/sn | **20,05 tok/sn** | 89K'da 3.656 tok · `17,06 tok/sn` ort. |
| `100K – 150K` | 1.162 | **17,96 tok/sn** | 17,96 tok/sn | **21,21 tok/sn** | 139K'da 6.237 tok (`19,72` ort.) · 148K'da 2.550 tok (**`20,21` ort.**) |
| `150K – 190K` | 665 | **16,81 tok/sn** | 16,64 tok/sn | **19,72 tok/sn** | 186K'da 3.513 tok (`17,38` ort.) · Maks. bağlam **189.757 token** |

### Canlı Prefill ve KV Önbellek Geri Yükleme Ölçümleri

| İşlem | Token / Boyut | Süre | Hız / Not |
|---|---:|---:|---|
| Tek seferde soğuk girdi yüklemesi | **+96.149 token** (`6.114 → 102.263`) | 391,7 sn | **245,49 tok/sn** (arkasından 102K bağlamda 3.209 tok · `18,01 tok/sn`) |
| Büyük ek dosya/çıktı okuması | +8.661 token (`75K → 84K`) | 41,9 sn | **206,51 tok/sn** |
| Büyük ek dosya/çıktı okuması | +8.302 token (`131K → 139K`) | 46,6 sn | **178,10 tok/sn** |
| RAM KV önbellek isabeti | **99.271 token** | **96,6 ms** | Anlık devam (`--kv-ram-space 2GB`) |
| RAM KV önbellek isabeti | **87.439 token** | **92,3 ms** | Anlık devam |
| Disk KV önbellek isabeti | **75.306 token** | **360,7 ms** | Harici NVMe üzerinden geri yükleme |
| Uzun oturum KV kaydı (MLA sıkıştırılmış) | **160.729 token** (`600,23 MiB`) | **212,7 ms** | RAM'e sıkıştırılmış kayıt |

> **Yumuşak düşünme bütçesi (soft-close):** Uzun ajan turlarında düşünme sınırı (`2.560` token) dolduğunda sunucu `</think>` etiketini yumuşakça kapatıp yanıt ve araç çağrısına geçiyor; böylece model düşünme döngüsüne takılmadan 148K–189K bağlamlarda bile görevini tamamlıyor.

---

## 3. 64K → 128K → 256K Bağlam Penceresi Kıyaslaması

Aynı **86 GiB** uzman önbelleği (`8.457` yuva) ve aynı 46K tokenlık iğne-samanlık göreviyle üç bağlam penceresi karşılaştırıldı:

| Ayar | Toplam KV belleği | Planlanan toplam bellek | Gerçek süreç RSS (tepe) | 46K iğne testi | Devam sorusu önbellek isabeti |
|---|---:|---:|---:|---|---:|
| `64K` (`65.536`) | 0,24 GiB (`0,01` ham + `0,23` sıkıştırılmış) | 100,12 GiB | 88,95 GiB | Doğru (`KOD-KARTAL-9421`, port `8443`) | **%99,9** (3,4–4,2 sn) |
| `128K` (`131.072`) | 0,48 GiB (`0,01` ham + `0,47` sıkıştırılmış) | 100,55 GiB | 88,87 GiB | Doğru | **%99,9** (3,2–4,3 sn) |
| **`256K` (`262.144`)** | **0,95 GiB** (`0,01` ham + `0,94` sıkıştırılmış) | **101,41 GiB** | **88,58 GiB** | Doğru | **%99,9** (3,4–4,2 sn) |

**Temel çıkarım:** DeepSeek'in MLA sıkıştırılmış KV önbellek mimarisi sayesinde bağlam penceresini **4 katına (64K → 256K)** çıkarmak yalnızca **+0,71 GiB** ek KV belleği (toplam planlamada +1,29 GiB) gerektirdi ve 86 GiB uzman önbelleğinden hiç yer çalmadı.

---

## 4. Isınma Testi: Otomatik vs Yüksek Güç Modu

Hibrit kurulumda önceki gün gözlenen uzun yük altındaki hız düşüşünü (`~19 → ~12 tok/sn`) ölçmek için aynı makinede adaptöre takılıyken 17–21 dakikalık kesintisiz stres testi (8K + 46K bağlam + gerçek 2 turlu Python/HTML kodlama görevi) çalıştırıldı:

| Ölçüm | Otomatik mod (`Auto`, 21 dk yük) | Yüksek Güç (`High Power`, 17 dk yük) | Fark |
|---|---:|---:|---:|
| Ortalama GPU saat hızı | 875 MHz *(en düşük 579 MHz)* | **1.124 MHz** *(en düşük 714 MHz)* | **+%28,5** |
| Fan tavanı (`fan0` / `fan1`) | 3.461 / 3.735 RPM | **5.264 / 5.680 RPM** | Daha serin GPU |
| 8K başlangıç prefill | 255,09 tok/sn (32,3 sn) | **287,25 tok/sn** (28,7 sn) | +%12,6 |
| 46K bağlam prefill | 180,45 tok/sn (255,6 sn) | **249,20 tok/sn** (185,1 sn) | **+%38,1** |
| 46K sıcak üretim (son 3 tur ort.) | 13,15 tok/sn | **17,48 tok/sn** | **+%32,9** |
| Isınmış 8K kontrol turu | 13,04 tok/sn | **16,77 tok/sn** | **+%28,6** |
| Gerçek kodlama · 1. tur süresi | 240,97 sn (`11,5–12,8 tok/sn`) | **168,93 sn** (`15,2–18,0 tok/sn`) | **%30 daha kısa** |
| Gerçek kodlama · 2. tur hızı | 12,93 tok/sn (11,1 sn) | **19,04 tok/sn** (8,0 sn) | **+%47,3** |
| Birim testleri (`unittest`) | Geçti | Geçti | Eşit kalite |

**Temel çıkarım:** Otomatik güç modunda fanların ~3.700 RPM ile sınırlı kalması GPU saat hızını 875 MHz'e kadar düşürüyor. Yüksek Güç modu fan tavanını ~5.700 RPM'e çıkararak GPU frekansını 1.124 MHz ortalamada tutuyor ve sıcak üretim hızını **17–19+ tok/sn** bandına kilitliyor.

---

## 5. Darboğaz Profili ve `XHigh` vs `Off` Karşılaştırması

### Hibrit Kurulumda Süre Nereye Gidiyor? (32.768 giriş, 1.024 çıkış)

| Kalem | 86 GiB uzman önbelleği | 87 GiB uzman önbelleği |
|---|---:|---:|
| 1.024 çıkış tokenı toplam süresi | 89,12 sn | 87,37 sn |
| GPU hesaplama ve kuyruk beklemesi | **74,59 sn** *(GPU payı %82,5)* | **73,05 sn** *(GPU payı %82,7)* |
| Eksik uzmanları diskten okuma | **5,12 sn** *(sadece %5,7)* | **4,71 sn** *(sadece %5,4)* |
| Üretim sırasında RAM uzman isabet oranı | **%98,80** | **%98,85** |

Hibrit kurulumda 512 tokenlık bir üretim adımında `122.880` uzman seçiminin **`122.129`'u zaten RAM'de** hazır bulundu (yalnızca 751 seçimde disk okuması gerekti). Bu nedenle hibrit düzen sonrası darboğaz harici SSD'den GPU'ya kaymış durumda; sırf hız için 40 Gbps USB4 kutuya geçmek tek başına yüksek bir sıçrama vaat etmiyor.

### Canlı `XHigh` İlk Yanıt Anatomisi ve `Off` Kıyaslaması

<p><img src="grafik/deepseek-1214-xhigh.png" alt="DeepSeek V4.1 Flash 1214 ilk XHigh canlı ölçüm ve hız yolculuğu" width="100%"></p>

- **İlk canlı `XHigh` ölçümü (64K kurulum):** Girdi işleme **5,58 sn**, ilk görünür yanıt **~25–28 sn**, ortalama üretim **17,54 tok/sn**, tepe **19,54 tok/sn**, ilk araç çağrısı **41,63 sn**, 2. tur **16,48 tok/sn**. Aradaki ~20 saniyelik fark sunucu beklemesi değil; model ekrana ilk cümleyi yazmadan önce **350+ düşünme tokenı** üretti.
- **Kontrollü Python kod düzeltme deneyi (`XHigh` vs `Off`, 511 sabit/rastgele test + 3 kenar girdi türü):**
  - `Off`: Toplam `90,41 sn` (`942` token, `13,03 tok/sn`), ilk `511/511` geçti, belirtilmemiş 3 ek girdi türünde `2/3` (boş iterator'da `IndexError`).
  - `XHigh`: Toplam `172,80 sn` (`2.078` token, `13,43 tok/sn`), ilk `511/511` + 3 ek kenar girdi türünde **`3/3` (%100)** geçti.
- **Günlük kullanım dengesi:** Rutin dosya inceleme ve küçük değişikliklerde `Off` / `Low` (~2–6 sn ilk yanıt), kritik mimari karar ve zor hatalarda `Medium` / `XHigh` tercih ediliyor.

---

## 6. Sadece Harici SSD vs Hibrit ve Qwen4-35B İzole Kıyaslaması

### Aynı Yazılım Sorusunda Depolama Farkı

| Ölçüm | Sadece Harici Kingston (10 Gbps) | Hibrit (Dahili + Kingston) |
|---|---:|---:|
| İlk metin (339 token girdi) | 78,65 sn | **15,14 sn** |
| 256 token üretim | 7,74 tok/sn | **17,37 tok/sn** |
| Devam sorusunda ilk metin | 6,32 sn | **2,61 sn** |
| Devamda 128 token üretim | 10,60 tok/sn | **18,80 tok/sn** (+%77) |

### İzole Kalite Kıyaslaması: DeepSeek 1214 (2-bit) vs Qwen4-35B (6-bit)

| Görev | Qwen4-35B-A3B (`oQ6e-mtp`, tamamen RAM'de) | DeepSeek V4.1 Flash 1214 (`IQ2_XXS/Q2_K`, hibrit) |
|---|---|---|
| Üretim hızı | **98,7 – 115,5 tok/sn** | 2,5–3,0 (ilk) → 6,6–7,9 (tam RAM) → **16,8–20,2** (256K hibrit + Yüksek Güç) |
| Python kodlama (15 birim testi) | **13 / 15** *(2 sınır hatası + 1.024 token kesintisi)* | **15 / 15 (%100)** *(664 token, temiz bitiş)* |
| 8 kısıtlı Türkçe talimat | **8 / 8** *(45 kelime özet)* | **8 / 8** *(49 kelime özet)* |

> Qwen4-35B'nin otomatik `harness/bench.py` skorları için [SONUCLAR.md](SONUCLAR.md) dosyasına bakabilirsiniz.

---

## 7. Bilinen Sınırlar

- **Sıcaklık ve fan sesi:** Yüksek Güç modu sıcak üretimde hızı 17–20+ tok/sn bandında koruyor ancak fanlar yoğun yükte ~5.300–5.700 RPM seviyesinde belirgin duyuluyor.
- **Bağlam büyüdükçe ilk soğuk prefill:** 96K tokenlık önbelleksiz bir girdi ~6,5 dakika (`245,5 tok/sn`) sürüyor; oturum önbelleği bir kez oluştuğunda ise devam yüklemeleri milisaniyeler (~92–361 ms) içinde tamamlanıyor.
- **Kapsam notu:** Bu belgedeki canlı ölçümler gerçek geliştirici işlerinden ve kontrollü stres betiklerinden derlenmiştir; `harness/bench.py` tam 14+3 görevlik otomatik kıyaslama koşusu henüz DeepSeek 1214 üzerinde ayrı JSON koşusu olarak yayımlanmamıştır.
