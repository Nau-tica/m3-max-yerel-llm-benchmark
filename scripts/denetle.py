#!/usr/bin/env python3
"""Kalite kapısı: her kod görevinin testi, reference/ altındaki doğru çözümle geçmeli.
Böylece hatalı bir test, modeli haksız yere düşürmez."""
import json, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
gorevler = json.loads((ROOT / "problems/kod/gorevler.json").read_text())
kotu = 0
for g in gorevler:
    ref = (ROOT / "reference/kod" / f"{g['id']}.py").read_text()
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "t.py"
        f.write_text(ref + "\n\n" + g["test"] + "\nprint('OK')\n")
        p = subprocess.run([sys.executable, "-I", str(f)], capture_output=True, text=True, timeout=60, cwd=d)
    ok = p.stdout.strip().endswith("OK")
    kotu += not ok
    print(f"{'GEÇTİ' if ok else 'KALDI'}  {g['id']}" + ("" if ok else "  " + p.stderr.strip()[-300:]))
for t in sorted((ROOT / "problems/ajan").iterdir()):
    if not (t / "gorev.json").exists():
        continue
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["cp", "-R", str(t / "baslangic") + "/.", d], check=True)
        subprocess.run(["cp", "-R", str(t / "cozum") + "/.", d], check=True)
        bas = subprocess.run([sys.executable, "-I", "-m", "unittest", "-q"], capture_output=True, text=True, timeout=120, cwd=d)
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["cp", "-R", str(t / "baslangic") + "/.", d], check=True)
        ilk = subprocess.run([sys.executable, "-I", "-m", "unittest", "-q"], capture_output=True, text=True, timeout=120, cwd=d)
    ok = bas.returncode == 0 and ilk.returncode != 0
    kotu += not ok
    print(f"{'GEÇTİ' if ok else 'KALDI'}  ajan/{t.name} (başlangıçta kırmızı: {ilk.returncode != 0}, çözümle yeşil: {bas.returncode == 0})")
print("SONUÇ:", "TAMAM" if not kotu else f"{kotu} HATA")
sys.exit(1 if kotu else 0)
