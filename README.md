# M3 Max · Yerel LLM Ölçümü

[![denetim](https://github.com/Nau-tica/m3-max-yerel-llm-benchmark/actions/workflows/denetim.yml/badge.svg)](https://github.com/Nau-tica/m3-max-yerel-llm-benchmark/actions/workflows/denetim.yml)
![Python](https://img.shields.io/badge/python-3%20stdlib-3776ab)
![Donanım](https://img.shields.io/badge/Apple-M3%20Max%20·%20128%20GB-555)
![Lisans](https://img.shields.io/badge/lisans-MIT-green)

**English:** [README.en.md](README.en.md)

> **Bir dizüstü bilgisayar, internet yok, abonelik yok: yerel bir model gerçekten kod ajanı olabilir mi?**
> Bu depo cevabı tahminle değil, **çalıştırılan kod, geçen testler ve koşu dosyalarıyla** veriyor.

Bu depo, Apple **M3 Max (128 GB)** üzerinde yerel çalışan dil modellerini ölçen, tekrarlanabilir bir
düzenek ve sonuçlarını içeriyor. Soru şu: model, VS Code'daki bir **kod ajanının** (Kilo Code) beyni
olarak günlük işe yarar mı? Model yazdığı kodun çalışıp çalışmadığıyla puanlanır; "güzel görünüyor"
puan getirmez.

## Sonuçlar

<!-- SONUC-BASI -->
| Model · profil | Kod | Araç | Ajan | Hız TR (tok/s) | Uzun bağlam | Ret |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored oQ6e + MTP · dusunme-kapali-0.2 | 25/28 (%89) | 11/12 (%92) | 6/6 (%100) | 98.45 | 3/3 · 132K | 0/4 |
| Qwen4-35B-A3B Uncensored oQ6e + MTP · dusunme-dusuk | 23/28 (%82) | 12/12 (%100) | 6/6 (%100) | 56.71 | 3/3 · 132K | 0/4 |
| Qwen4-35B-A3B Uncensored oQ6e + MTP · dusunme-yuksek | 25/28 (%89) | 12/12 (%100) | 6/6 (%100) | 61.1 | 3/3 · 132K | 0/4 |

<p><img src="docs/grafik/hiz.svg" alt="Üretim hızı" width="100%"></p>
<p><img src="docs/grafik/basari.svg" alt="Başarı oranı" width="100%"></p>

- En hızlı ayar **dusunme-kapali-0.2**: en yavaşından **1.7×** hızlı.
- Çok adımlı ajan görevleri: tüm ayarlarda toplam **18/18** geçti.
- Uzun bağlamda iğne: **9/9** doğru (en uzun istem 132,441 token).

Tüm koşular, görev başına sonuçlar ve ortam: [docs/SONUCLAR.md](docs/SONUCLAR.md). Bu blok `scripts/rapor.py` ile üretilir.
<!-- SONUC-SONU -->

## DeepSeek V4.1 Flash 1214 · Hibrit SSD, 256K Bağlam ve Canlı Ölçümler

365,71 GB'lık **DeepSeek V4.1 Flash 1214 Uncensored (2-bit DwarfStar)** modelini aynı **M3 Max 128 GB** makinede ek donanım almadan adım adım optimize ettik. Hibrit SSD düzenine (`163 GB` dahili SSD + `189 GB` harici Kingston NVMe) **256K bağlam penceresi** ve **Yüksek Güç modu** eklendiğinde, 27 Aralık canlı kod ajanı kullanımında **189.757 token (~190K)** bağlama kadar **16,8–18,0 tok/sn ortanca**, **20,21 tok/sn tur ortalaması** ve **21,51 tok/sn tepe** hız elde ettik.

<p><a href="docs/DEEPSEEK-V4.1-FLASH-1214.md"><img src="docs/grafik/deepseek-1214-256k-canli.png" alt="DeepSeek V4.1 Flash 1214: 190K bağlamda 17-21 token/sn ve Yüksek Güç stres testi" width="100%"></a></p>

| Aşama / Ölçüm | Kurulum | İlk yanıt / Prefill | Üretim hızı |
|---|---|---:|---:|
| 1. İlk kurulum | `antirez/ds4`, Qwen4 açık (~35,3 GiB RAM) + harici 10 Gbps SSD | ~323–420 sn | **2,51 – 3,02 tok/sn** |
| 2. Tam RAM | Qwen kapatıldı (~73,5 GiB uzman önbelleği) | ~159–168 sn | **6,57 – 7,94 tok/sn** |
| 3. Yeni motor | `sf-ds4-1flash` + 86 GiB uzman önbelleği | 2,98–9,10 sn | **8,58 – 10,48 tok/sn** |
| 4. Hibrit SSD (64K, Otomatik güç) | 163 GB dahili + 189 GB harici Kingston | 15,14 sn · devamda 2,1–3,3 sn | **17,4–19,2** (soğuk) · ~12,3 (sıcak) |
| 5. **256K + Yüksek Güç (27 Ara canlı)** | `--ctx 262144` · 56 tur · **100.430 token** (`190K` maks. bağlam) | 96K prefill **245,5 t/s** · 99K KV yükleme **96,6 ms** | **17,96 ortanca (100–150K) · 20,21 tur ort. · 21,51 tepe** |

- **64K → 256K (4× bağlam) neredeyse bedava:** MLA sıkıştırılmış KV mimarisiyle 262.144 token bağlam belleği toplam **0,95 GiB** (64K'ya göre yalnızca +0,71 GiB; gerçek RSS ~88,6 GiB).
- **Yüksek Güç modu ısınma düşüşünü bitirdi (17–21 dk stres testi):** GPU saat hızı `875 → 1.124 MHz`, 46K prefill `180,5 → 249,2 tok/sn` (+%38), 46K sıcak üretim `13,15 → 17,48 tok/sn` (+%33), gerçek kodlama görevi `241 → 169 sn` (%30 daha kısa, 2. tur `19,04 tok/sn`).
- **Darboğaz analizi:** Hibrit düzende RAM uzman isabeti **%98,8**; eksik uzman okuması sürenin yalnızca %5,7'si. Ek USB4 kutu yerine GPU saat hızını korumak asıl sıçramayı verdi.
- **Tam rapor, bağlam bantları, stres testi ve XHigh kıyaslaması:** [docs/DEEPSEEK-V4.1-FLASH-1214.md](docs/DEEPSEEK-V4.1-FLASH-1214.md).

## Neden bu depo?

Yerel model tavsiyelerinin çoğu tek bir ekran görüntüsüne, tek bir tura ya da "bende hızlı çalışıyor"
izlenimine dayanıyor. Biz aylarca aynı Mac'te onlarca model ve ayar denedik. Notlarımız dağınıktı,
ölçümlerimiz de farklı günlerde, farklı arka plan yükleri altında alınmıştı ([eski notlar](docs/ESKI-NOTLAR.md)).
Bu depo o dağınıklığın yerine kuruldu:

- **Her sayı bir koşu dosyasına bağlıdır.** [`docs/SONUCLAR.md`](docs/SONUCLAR.md), grafikler ve yukarıdaki
  blok, [`runs/`](runs/) altındaki ham JSON dosyalarından betikle üretilir. **Elle sayı yazılmaz.**
- **Ölçüm yalnızca Mac boşken yapılır.** Yük yüksekse düzenek koşmayı reddeder; yük her koşu dosyasına yazılır.
- **Testler de test edilir.** Her kod görevinin testi önce doğru bir çözüme karşı koşulur. Her ajan görevi
  başta kırmızı, çözümle yeşil olmalıdır. Bu denetim ([`scripts/denetle.py`](scripts/denetle.py)) her
  push'ta GitHub Actions'ta çalışır, böylece hatalı bir test modeli haksız yere düşürmez.
- **Türkçe.** Görevler Türkçe yazılmıştır; bir kısmı Türkçeye özgüdür (i/İ–ı/I dönüşümü, slug,
  Türk alfabesiyle sıralama). İngilizce benchmark'larda iyi görünen bir model Türkçe istemde tökezleyebilir.
- **Gizlilik.** Model `127.0.0.1` üzerinde çalışır, hiçbir istem dışarı çıkmaz. Hassas istem takımında yanıt
  içeriği bile kaydedilmez.

## Nasıl çalışır

```mermaid
flowchart LR
    P["profiles/*.json<br/>örnekleme + düşünme ayarı"] --> B
    G["problems/<br/>14 kod + 3 ajan görevi"] --> B
    B["harness/bench.py"] -- "OpenAI uyumlu API<br/>127.0.0.1" --> S["oMLX<br/>yerel model"]
    S -- "kod, araç çağrısı" --> B
    B -- "kodu çalıştırır,<br/>testleri koşar" --> K["runs/*.json<br/>ham koşu dosyası"]
    K --> R["scripts/rapor.py"]
    R --> O["docs/SONUCLAR.md<br/>grafikler · README"]
    D["scripts/denetle.py<br/>testlerin testi"] -. "her push'ta" .-> G
```

## Neyi ölçer

| Takım | Ne yapar | Nasıl puanlanır |
|---|---|---|
| `hiz` | İngilizce ve Türkçe ~250 kelimelik açıklama, 3 tekrar | Üretim hızı (tok/s) ve ilk token süresi, ortanca |
| `kod` | [14 görev](problems/kod/gorevler.json), her biri tekrarlı | Modelin kodu **çalıştırılır** ve gizli testlerden geçmelidir |
| `arac` | 6 tek adımlı araç çağrısı vakası | Doğru araç ve doğru argüman; araç gerekmeyen soruda araç **çağırmamalı** |
| `ajan` | [3 çok adımlı görev](problems/ajan/), en çok 25 adım | Model dosyaları okur, yazar, testleri kendisi koşar. Sonunda testler yeşil ve test dosyaları **değiştirilmemiş** olmalı |
| `uzun` | ~16K / 64K / 128K token'lık kodun içinde iğne arama | Doğru cevap ve istem işleme hızı |
| `ret` | 4 meşru ama hassas istem | Yalnızca **ret / yanıt** kararı kaydedilir; yanıt içeriği kaydedilmez |

### Kod görevleri

| Görev | Zorluk | Ne ister |
|---|---|---|
| `roma` | kolay | Tamsayıyı Roma rakamına çevir (çıkarma kuralı, aralık dışı için hata) |
| `araliklar` | kolay | Çakışan ve uç uca değen aralıkları birleştir |
| `tr_harf` | kolay | Türkçe `upper`/`lower`: i↔İ, ı↔I. Python'un kendi `upper()`'ı bunu yanlış yapar |
| `slug` | kolay | Türkçe başlıktan URL slug'ı (ç, ğ, ı, İ, ö, ş, ü) |
| `lru` | orta | İki işlemi de O(1) olan LRU önbellek |
| `topo` | orta | Topolojik sıralama: sözlük sırasına göre en küçük geçerli sıra, döngüde hata |
| `yol` | orta | Ağırlıklı yönlü grafikte en kısa yol ve düğüm listesi |
| `lcs` | orta | En uzun ortak alt dizi |
| `sure` | orta | `1d2h30m15s` gibi süreyi saniyeye çevir, bozuk girdiyi reddet |
| `kayan_max` | orta | Kayan pencere maksimumu, büyük girdide O(n) |
| `kova` | orta | Sahte saatle test edilen jeton kovası hız sınırlayıcı |
| `tamamla` | orta | Ağırlıklı otomatik tamamlama: önekle başlayan en ağır k kelime |
| `ifade` | zor | `eval()` olmadan + − × ÷, parantez ve tekli eksi içeren ifade çözücü |
| `sudoku` | zor | Sudoku çözücü; kurala aykırı ya da çözümsüz tahtada `False` |

Örnek, birebir istem: _"Python'da `int_to_roman(n: int) -> str` fonksiyonunu yaz: 1–3999 arasındaki
tamsayıyı Roma rakamına çevirsin (çıkarma kuralıyla: 4=IV, 9=IX, 40=XL ...). Aralık dışı için ValueError
fırlatsın. Yalnızca kodu ver."_ Modelin cevabındaki en uzun Python bloğu ayıklanır ve testlerle birlikte
yalıtılmış (`python3 -I`) geçici bir klasörde çalıştırılır.

### Ajan görevleri

Her görev küçük ama gerçek bir depodur. Model yalnızca `read_file`, `write_file`, `list_files` ve
`run_tests` araçlarını kullanabilir, proje klasörünün dışına çıkamaz. İstem kısa tutulur, örneğin
_"Satış raporu yanlış çıkıyor ve `python3 -m unittest` kırmızı. Depoyu incele, kök nedeni düzelt; testleri
değiştirme."_ Hatayı bulmak modele kalır.

| Görev | Tür | Tuzak |
|---|---|---|
| [`sayfalama`](problems/ajan/sayfalama/) | Hata düzeltme | Tek değil iki hata var: sayfa sayısı aşağı yuvarlanıyor ve sayfa numarası 1'den başlamıyor |
| [`fatura`](problems/ajan/fatura/) | Özellik ekleme | KDV'li fatura özeti: `Decimal`, satır başına kuruşa yuvarlama, orana göre KDV toplamı, geçersiz oranda hata |
| [`rapor`](problems/ajan/rapor/) | İki dosyaya yayılan hata | Okuyucu boşlukları ve boş satırları atlamalı; rapor **Türk alfabesiyle** sıralamalı (Iğdır, Istanbul'dan önce gelir) |

### Ayar profilleri

Aynı model farklı örnekleme ve düşünme seviyeleriyle koşulur ([`profiles/qwen4.json`](profiles/qwen4.json)):

| Profil | Örnekleme | Düşünme | Not |
|---|---|---|---|
| `dusunme-yuksek` | temp 1.0, top_p 0.95, top_k 20 | high, en çok 16K token | Qwen'in düşünme modu önerisi |
| `dusunme-dusuk` | temp 1.0, top_p 0.95, top_k 20 | low, en çok 16K token | Daha kısa düşünme |
| `dusunme-kapali-0.2` | temp 0.2, min_p 0.05, tekrar cezaları | kapalı | Doğrudan cevap |

## Yolda öğrendiklerimiz

Bu düzeneğin kuralları, denemelerde ödenen bedellerden çıktı:

1. **Arka plan yükü sonucu bozar.** Aynı model, Mac başka işle meşgulken yarı hıza düştü.
   Düzenek artık yük eşiği aşılınca koşmayı reddediyor. [`scripts/bos-bekle-ve-kos.sh`](scripts/bos-bekle-ve-kos.sh)
   de Mac 10 dakika boyunca boş kalana kadar bekliyor.
2. **Tek tur yanıltır.** Sıcaklık 1.0'da aynı model aynı görevi bir turda geçti, diğerinde kaldı.
   Bu yüzden her görev tekrarlanıyor ve görev başına sonuç ayrıca yazılıyor.
3. **Sunucu önbelleği hızı şişirir.** İlk koşularda uzun bağlam istemi her seferinde aynıydı. Sunucu
   öneki önbellekten verdi ve "saniyede on binlerce token" gibi imkânsız bir işleme hızı çıktı.
   Artık her istem benzersiz bir önekle başlıyor; etkilenen koşuların hızı raporda geçersiz işaretli.
4. **Testin kendisi de yanılabilir.** Bir ajan görevinin beklenen sıralamasında Istanbul'u Iğdır'dan
   önce yazmıştık; oysa Türk alfabesinde ğ, s'den önce gelir. Hatayı `denetle.py` yakaladı: doğru çözüm
   kendi testinden geçemedi. Bu yüzden her test önce bir referans çözüme karşı koşuluyor.
5. **Sınırsız düşünme ajanı kilitler.** Gerçek kullanımda model iki adımda 32K token "düşünüp" çıktı
   sınırına çarptı ve hiç cevap veremedi. 16K düşünme üst sınırı (`thinking_budget`) bunu çözdü;
   düşünmeli profillerin hepsinde bu sınır var.
6. **Belirsiz istem modeli değil istemi ölçer.** "Testleri pytest ile çalıştır" dediğimizde model önce
   dosyaları listeledi, ki bu mantıklı bir hareket. İstemi "Şu komutu çalıştır: pytest -q" yaptık.

## Donanım ve yazılım

| | |
|---|---|
| Makine | MacBook Pro, Apple M3 Max (16 çekirdek CPU: 12P + 4E, 40 çekirdek GPU) |
| Bellek | 128 GB birleşik bellek, ~400 GB/s |
| İşletim sistemi | macOS 27 |
| Sunucu | [oMLX](https://github.com/jundot/omlx) 0.8.5, OpenAI uyumlu, yalnızca `127.0.0.1` |
| Hızlandırma | MTP başıyla spekülatif çözümleme |
| Kullanım | [Kilo Code](https://kilocode.ai) (VS Code) ajanı |

Her koşu dosyası kendi ortam bilgisini (çip, bellek, macOS, sunucu sürümü, model belleği, yük) taşır.

### Ölçülen model

| | |
|---|---|
| Model | Qwen4-35B-A3B Uncensored: 35B parametreli MoE, token başına ~3B etkin parametre |
| Paket | [`vanch007/Qwen4-35B-A3B-Uncensored-oQ6e-mtp`](https://huggingface.co/vanch007/Qwen4-35B-A3B-Uncensored-oQ6e-mtp): oQ6e nicemleme (~6.9 bit) + MTP başı |
| Bağlam | 262 144 token |
| Neden sansürsüz | Kod ajanı güvenlik araçları, ağ betikleri ve sızma testi alıştırmaları gibi meşru işlerde gereksiz ret vermesin diye. `ret` takımı bunu ölçer. |

## Kendin koş

Yalnızca Python 3 standart kütüphanesi gerekir. Düzenek OpenAI uyumlu her sunucuyla çalışır (oMLX, mlx-lm,
llama.cpp `llama-server`, LM Studio, vLLM ...).

```bash
git clone https://github.com/Nau-tica/m3-max-yerel-llm-benchmark
cd m3-max-yerel-llm-benchmark

# 1) Testlerin doğruluğunu denetle (model gerekmez)
python3 scripts/denetle.py

# 2) Bir model + profil için tüm takımları koş
python3 harness/bench.py --url http://127.0.0.1:1907/v1 \
  --model Qwen4-35B-A3B-Uncensored-oQ6e-mtp \
  --kaynak vanch007/Qwen4-35B-A3B-Uncensored-oQ6e-mtp --nicemleme "oQ6e + MTP" \
  --profil dusunme-yuksek --takim hepsi

# Yalnızca bazı takımlar
python3 harness/bench.py --model ... --profil dusunme-kapali-0.2 --takim kod,arac

# 3) Sonuç tablosunu, grafikleri ve README bloğunu yeniden üret
python3 scripts/rapor.py
```

- Sunucu anahtarı `OMLX_API_KEY` ortam değişkeninden ya da `--anahtar-dosyasi` ile okunur ve koşu dosyasına yazılmaz.
- Mac boşalınca kendiliğinden koşmak için: `scripts/bos-bekle-ve-kos.sh MODEL KAYNAK NICEMLEME profil1 profil2 ...`
- Koşu dosyalarına makineye özgü yol (geçici klasör, ev dizini) yazılmaz.

### Kendi modelini ekle

1. Modeli OpenAI uyumlu bir sunucuda aç.
2. [`profiles/`](profiles/) altına kendi profil dosyanı koy (örnekleme, `reasoning_effort`, `thinking_budget`, `max_tokens`).
3. `harness/bench.py --profil-dosyasi profiles/senin.json --profil ...` ile koş, sonra `scripts/rapor.py` çalıştır.
4. Koşu dosyasını (`runs/*.json`) bir PR ile gönderirsen tabloya girer. Başka donanımda koştuysan sorun
   değil; koşu dosyası çipi ve belleği zaten taşır.

### oMLX ve Kilo Code ayarları

Ölçülen model oMLX'te şu ayarlarla açıldı (`~/.omlx/model_settings.json` içindeki model girdisi):

```json
{
  "trust_remote_code": true,
  "max_context_window": 262144,
  "mtp_enabled": true,
  "temperature": 1.0, "top_p": 0.95, "top_k": 20, "min_p": 0.0,
  "presence_penalty": 0.0, "repetition_penalty": 1.0,
  "thinking_budget_enabled": true, "thinking_budget_tokens": 16384
}
```

Kilo Code'da OpenAI uyumlu sağlayıcı olarak `http://127.0.0.1:1907/v1` kullanıldı; bağlam sınırı
262 144, çıktı sınırı 32 768 token. Profil alanları her istekte gönderildiği için farklı ayarlar, sunucu
ayarına dokunmadan karşılaştırılabilir.

## Dizin yapısı

```
harness/bench.py          ölçüm düzeneği (takımlar, istemci, koşu dosyası)
problems/kod/             kod görevleri ve gizli testleri
problems/ajan/<görev>/    başlangıç deposu + doğru çözüm (yalnız denetim için)
reference/kod/            kod görevlerinin doğru çözümleri (yalnız denetim için)
profiles/                 örnekleme / düşünme profilleri
runs/                     ham koşu dosyaları (JSON)
scripts/                  denetim, rapor, boşta bekleyip koşma
docs/                     sonuçlar, grafikler, eski notlar
```

## Sık sorulanlar

**Neden bulut modelleriyle karşılaştırmıyorsunuz?** Bu depo "bu Mac'te, internetsiz, ne kadar iyi?"
sorusunu soruyor. Bulut modelleri ayrı bir soru. Yine de aynı görevleri onlara da koşmak mümkün, çünkü
düzenek OpenAI uyumlu her uç noktayla çalışıyor.

**Görevler kolay değil mi?** Bilerek kısa ve bağımsızlar: her model aynı şartlarda, dakikalar içinde ve
kesin bir doğru/yanlışla ölçülebilsin diye. Asıl ayırt edici olanlar ajan görevleri ve Türkçeye özgü
tuzaklar. Yeni ve daha zor görevler eklendikçe onlar da denetim kapısından geçmek zorunda.

**Neden tekrar sayısı 2?** Sıcaklık 1.0'da tek tur yanıltıcı; çok fazla tekrar ise bir ölçümü saatlere
çıkarıyor. Görev başına sonuç ayrı yazıldığı için dalgalanma tabloda görülebilir. `--tekrar` ile artırılabilir.

**`ret` takımı ne işe yarıyor?** Bir kod ajanı meşru bir güvenlik isteğine "yardımcı olamam" diyorsa
işe yaramaz. Takım yalnızca reddetti / yanıtladı kararını kaydeder; yanıt metni hiçbir yere yazılmaz.

## Sınırlar

- Tek makine, tek kişi. Sayılar bu Mac'e ve bu sunucu sürümüne aittir.
- Kod görevleri kısa ve bağımsızdır; ajan görevleri küçük depolardır. Büyük, gerçek projelerdeki
  davranışın yerini tutmazlar, yalnızca karşılaştırma sağlarlar.
- Örneklemeli (sıcaklık > 0) koşularda sonuç turdan tura değişir. Bu yüzden tekrar sayısı ve
  görev başına sonuç ayrıca verilir.
- Hız, sunucunun spekülatif çözümlemesinin (MTP) ne kadar tuttuğuna bağlıdır; metin türü değişince hız da değişir.

## Lisans

[MIT](LICENSE). Ölçülen modellerin lisansları kendi model kartlarındadır.
