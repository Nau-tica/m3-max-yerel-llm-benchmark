#!/bin/bash
# Mac boşalana kadar bekler (1 dk yük < ESIK, 10 dk boyunca), sonra verilen profillerle tam ölçüm koşar.
# Kullanım: scripts/bos-bekle-ve-kos.sh MODEL "kaynak" "nicemleme" profil1 [profil2 ...]
set -u
ESIK=${ESIK:-4}
MODEL=$1; KAYNAK=$2; NICEM=$3; shift 3
cd "$(dirname "$0")/.."
sakin=0
while [ $sakin -lt 10 ]; do
  y=$(sysctl -n vm.loadavg | awk '{print $2}')
  if awk -v y="$y" -v e="$ESIK" 'BEGIN{exit !(y<e)}'; then sakin=$((sakin+1)); else sakin=0; fi
  sleep 60
done
for p in "$@"; do
  python3 -I harness/bench.py --model "$MODEL" --kaynak "$KAYNAK" --nicemleme "$NICEM" --profil "$p" --takim hepsi --yuk-esigi "$((ESIK+2))" || exit 1
done
python3 scripts/rapor.py
