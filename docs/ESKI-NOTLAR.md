# Eski notlar (tekrarlanamaz)

Bu düzenek kurulmadan önce, Eylül–Aralık 2026 arasında aynı Mac'te (M3 Max, 128 GB) denenen
modellerin notlarıdır. **Koşu dosyaları yoktur**, ölçümler farklı günlerde, farklı arka plan yükleri
altında ve farklı betiklerle alınmıştır. Modellerin çoğu silindiği için yeniden ölçülemez.
Karşılaştırma için değil, "neler denendi, neden bırakıldı" kaydı olarak okuyun.
Güncel ve kanıtlı sayılar için: [SONUCLAR.md](SONUCLAR.md).

| Model | Biçim / motor | Not edilen ölçüm | Sonuç |
|---|---|---|---|
| Qwen3.8-Flash-Next Uncensored 4-bit | MLX, mlx-serve → oMLX | ~107 GB disk; üretim 30–40 tok/s, ayar sonrası ~80 tok/s; 13.6K istemde işleme ~570 tok/s | Aylarca ana model; çok adımlı gerçek işlerde beklentiyi karşılamadı |
| GLM-5.3-Flash Uncensored Q2 | GGUF, ds4 | ~96 GB; üretim ~13–25 tok/s, bağlam büyüdükçe düşüyor | Ajan kullanımı için çok yavaş |
| GLM-5.3-Flash Uncensored EXL3 (akışlı uzmanlar) | mlx-serve, SSD'den uzman okuma | üretim 8,5–15 tok/s; token başına ~312 MB SSD okuması | SSD bant genişliği sınırı; bırakıldı |
| CyberTiel-Coder-35B-A3B (Ornith tabanlı, abliterated) | GGUF Q6_K_XL, llama.cpp | 31.8 GB; üretim ~60 tok/s; güvenlik istemlerinde ret 0/3 | Hızlı ama gerçek çok adımlı görevde sığ |
| Qwen3.8-27B abliterated | MLX | üretim ~14 tok/s (yoğun model) | Yavaş, Flash-Next'i geçemedi |
| Laguna S 2.1 Uncensored | MLX | — | Kullanımda bırakıldı |
| Qwen3-Coder-Next | MLX | — | Kullanımda tutarsız çıktı; bırakıldı |
| GPT-OSS-120B Uncensored | GGUF, llama.cpp | ~63 GB bellek; üretim 52.7 tok/s; 3 kod görevinde 3/3, araç 2/2; 43K istemde işleme 211 tok/s, üretim 15.8 tok/s | Kullanımda yetersiz bulundu |
| Qwen4-35B-A3B oQ6e + MTP (resmi) | MLX, oMLX 0.8.5 | 46 GB bellek; üretim 76 tok/s; 3/3 kod, 2/2 araç; 56K istemde işleme ~1090 tok/s, cevap yanlış; 137K'da ~1320 tok/s, doğru | Sansürsüz sürümle değiştirildi |
| Qwen4-35B-A3B Uncensored oQ8e + MTP | MLX, oMLX 0.8.5 | 58.4 GB bellek; üretim 59 tok/s; 3/3 kod, 2/2 araç; 56K istem doğru (ölçüm sırasında arka plan yüklüydü) | 6-bit'e göre kalite farkı ölçülemedi, %20 yavaş, +12 GB bellek → 6-bit'e dönüldü |
| Qwen4-35B-A3B Uncensored oQ6e + MTP | MLX, oMLX 0.8.5 | 4 turda 12 kod görevinden 9'u; Kilo'da iki adım 32K token düşünüp sınıra çarptı | Güncel model; 16K düşünme sınırı kondu, ölçümü bu depoda |

Bu notlardan çıkan iki ders düzeneğin tasarımına girdi:

1. **Arka plan yükü sonucu bozar.** Aynı model, Mac başka işle meşgulken 91 → 44 tok/s düştü.
   Düzenek bu yüzden yük yüksekse koşmayı reddeder ve yükü her koşu dosyasına yazar.
2. **Tek tur yanıltır.** Sıcaklık 1.0'da aynı model aynı görevi bir turda geçip diğerinde kaldı.
   Düzenek bu yüzden her görevi tekrarlar ve görev başına sonucu ayrı tutar.
