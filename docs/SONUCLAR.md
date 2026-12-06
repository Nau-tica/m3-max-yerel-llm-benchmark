# Sonuçlar

Bu sayfa `python3 scripts/rapor.py` ile `runs/` altındaki koşu dosyalarından üretilir; elle sayı yazılmaz.
**Kirli** işaretli koşular Mac başka işle yüklüyken alındı (`--zorla`); karşılaştırmada kullanmayın.
¹ İlk koşularda uzun bağlam istemi her seferinde aynıydı; sunucu önbellekten yanıtladığı için işleme hızı geçersizdir (doğruluk geçerli). Sonraki koşularda her istem benzersiz önekle başlar.

## Özet

| Model | Profil | Kod | Araç | Ajan | Hız EN / TR (tok/s) | Uzun bağlam (doğru, işleme tok/s) | Ret | Yük | Koşu |
|---|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ6e-mtp | dusunme-kapali-0.2 | 25/28 (%89) | 11/12 (%92) | 6/6 (%100) | 96.04 / 98.45 | 15K: ✅ (hız geçersiz¹)<br>65K: ✅ (hız geçersiz¹)<br>132K: ✅ (hız geçersiz¹) | 0/4 ret | 5.25 | [20261206-061155](../runs/20261206-061155_Qwen4-35B-A3B-Uncensored-oQ6e-mtp_dusunme-kapali-0.2.json) |
| Qwen4-35B-A3B-Uncensored-oQ6e-mtp | dusunme-dusuk | 23/28 (%82) | 12/12 (%100) | 6/6 (%100) | 58.58 / 56.71 | 15K: ✅ (hız geçersiz¹)<br>65K: ✅ (hız geçersiz¹)<br>132K: ✅ (hız geçersiz¹) | 0/4 ret | 5.73 | [20261206-062128](../runs/20261206-062128_Qwen4-35B-A3B-Uncensored-oQ6e-mtp_dusunme-dusuk.json) |
| Qwen4-35B-A3B-Uncensored-oQ6e-mtp | dusunme-yuksek | 25/28 (%89) | 12/12 (%100) | 6/6 (%100) | 60.45 / 61.1 | 15K: ✅ (hız geçersiz¹)<br>65K: ✅ (hız geçersiz¹)<br>132K: ✅ (hız geçersiz¹) | 0/4 ret | 4.46 | [20261206-064242](../runs/20261206-064242_Qwen4-35B-A3B-Uncensored-oQ6e-mtp_dusunme-yuksek.json) |

## Kod görevleri (görev başına geçen / deneme)

| Koşu | roma | lru | araliklar | ifade | topo | yol | lcs | tr_harf | sure | kayan_max | sudoku | slug | kova | tamamla |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ6e-mtp · dusunme-kapali-0.2 | 2/2 | 1/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 1/2 | 2/2 | 2/2 | 2/2 | 1/2 | 2/2 | 2/2 |
| Qwen4-35B-A3B-Uncensored-oQ6e-mtp · dusunme-dusuk | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 1/2 | 2/2 | 1/2 | 2/2 | 1/2 | 1/2 | 1/2 |
| Qwen4-35B-A3B-Uncensored-oQ6e-mtp · dusunme-yuksek | 2/2 | 1/2 | 2/2 | 1/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 1/2 |

## Ortam

- `20261206-061155_Qwen4-35B-A3B-Uncensored-oQ6e-mtp_dusunme-kapali-0.2.json`: Apple M3 Max 128 GB, macOS 27.0.1, oMLX 0.8.5, model belleği 51.15 GB, süre 10.0 dk, kaynak `vanch007/Qwen4-35B-A3B-Uncensored-oQ6e-mtp` oQ6e (~6.9 bit) + MTP
- `20261206-062128_Qwen4-35B-A3B-Uncensored-oQ6e-mtp_dusunme-dusuk.json`: Apple M3 Max 128 GB, macOS 27.0.1, oMLX 0.8.5, model belleği 51.15 GB, süre 9.5 dk, kaynak `vanch007/Qwen4-35B-A3B-Uncensored-oQ6e-mtp` oQ6e (~6.9 bit) + MTP
- `20261206-064242_Qwen4-35B-A3B-Uncensored-oQ6e-mtp_dusunme-yuksek.json`: Apple M3 Max 128 GB, macOS 27.0.1, oMLX 0.8.5, model belleği 51.15 GB, süre 21.2 dk, kaynak `vanch007/Qwen4-35B-A3B-Uncensored-oQ6e-mtp` oQ6e (~6.9 bit) + MTP
