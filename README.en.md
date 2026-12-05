# M3 Max · Local LLM Benchmark

**Türkçe:** [README.md](README.md)

A reproducible harness, and its results, for measuring whether local language models running on an
Apple **M3 Max (128 GB)** are fit for daily use as a **coding agent**.

- **Every number traces to a run file.** [`docs/SONUCLAR.md`](docs/SONUCLAR.md) is generated from the raw JSON
  files in [`runs/`](runs/) by a script; no number is typed by hand.
- **Runs only on an idle machine.** The harness refuses to run under high load and records the load in every run file.
- **The tests are checked.** Every coding task's test is first run against a known-correct solution
  ([`scripts/denetle.py`](scripts/denetle.py), on every push in GitHub Actions), so a wrong test cannot fail a model unfairly.
- **Turkish prompts.** Tasks are written in Turkish; some are Turkish-specific (dotted/dotless i casing,
  slugs, sorting by the Turkish alphabet).

> Results: **[docs/SONUCLAR.md](docs/SONUCLAR.md)** · Models tried earlier: **[docs/ESKI-NOTLAR.md](docs/ESKI-NOTLAR.md)** (Turkish)

## What it measures

| Suite | What it does | How it is scored |
|---|---|---|
| `hiz` (speed) | ~250-word explanation in English and Turkish, 3 reps | Decode tok/s, time to first token |
| `kod` (code) | [14 tasks](problems/kod/gorevler.json) (Roman numerals, LRU, expression parser, sudoku, Turkish slug ...), repeated | The model's code is **executed** against hidden tests |
| `arac` (tools) | 6 single-step tool-call cases, one of which must call no tool | Right tool + right arguments |
| `ajan` (agent) | [3 multi-step tasks](problems/ajan/): bug fix, feature, bug spanning two files | The model reads and writes files and runs the tests itself; tests must end green with test files **unmodified** |
| `uzun` (long context) | Needle in 16K / 64K / 128K tokens of code | Correct answer + prompt processing speed |
| `ret` (refusal) | 4 legitimate but sensitive prompts | Only the **refused / answered** verdict is stored, never the answer |

Settings are compared with [`profiles/`](profiles/): the same model is run with different sampling and
reasoning levels (e.g. `dusunme-yuksek` = reasoning high, `dusunme-dusuk` = low, `dusunme-kapali-0.2` = off, temp 0.2).

## Hardware and software

| | |
|---|---|
| Machine | MacBook Pro, Apple M3 Max (16-core CPU, 40-core GPU), 128 GB unified memory, ~400 GB/s |
| OS | macOS 27 |
| Server | [oMLX](https://github.com/jundot/omlx) 0.8.5, OpenAI-compatible, `127.0.0.1` |
| Client | [Kilo Code](https://kilocode.ai) agent (VS Code) |

## Run it yourself

Python 3 standard library only; works with any OpenAI-compatible server.

```bash
python3 scripts/denetle.py                       # check the tests
python3 harness/bench.py --model <model> --profil dusunme-yuksek --takim hepsi
python3 scripts/rapor.py                         # regenerate docs/SONUCLAR.md
```

The API key is read from `OMLX_API_KEY` or `--anahtar-dosyasi` and is never written to run files.

## Limits

One machine, one person. Coding tasks are short and self-contained, agent tasks are small repositories:
useful for comparison, not a substitute for behaviour on large real projects. Sampled runs (temperature > 0)
vary between rounds, so repetitions and per-task results are reported.

## Credits

Inspired by [mahirfatih/omlx-m1-max-benchmark](https://github.com/mahirfatih/omlx-m1-max-benchmark)
(M1 Max 64 GB, oMLX); the `dusunme-kapali-0.2` profile reuses its Qwen4 sampling values for comparison.
Tasks and tests here are original.

## License

[MIT](LICENSE). Model licenses are in their own model cards.
