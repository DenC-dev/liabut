#!/usr/bin/env bash
# Reproduce Liabut's results.
#
#   bash reproduce.sh principal   reruns the deterministic analyses behind the main text from the stored cognate
#                                 codings and tree samples, rebuilds results/principal_estimates.csv, the figures,
#                                 the paper PDF and supplement.
#   bash reproduce.sh full        runs the whole pipeline from the upstream data (many hours; MrBayes, IQ-TREE and,
#                                 for E19/E39, BEAST 2.6.7 with contacTrees). The command sequence is in FULL_REPRODUCTION.md.
#
# Needs: Python 3.10+ with requirements.txt; IQ-TREE 2.3.6 ($IQTREE); MrBayes 3.2.7a ($MRBAYES) for full;
# pandoc 3 and XeLaTeX for the paper. Seeds are fixed in the scripts (1234 unless stated).
set -euo pipefail
cd "$(dirname "$0")"
mode="${1:-principal}"
t0=$(date +%s)
step() { echo; echo "== $*"; }

if [[ "$mode" == "full" ]]; then
  # The stored loan flags were made before the Unicode fix in common.ortho_tokens (results/LITERATURE.md, eleventh
  # round). LEGACY_NFD=1 reproduces them exactly; set LEGACY_NFD=0 for the corrected screen (one more D2 flag).
  export LEGACY_NFD="${LEGACY_NFD:-1}"
  step "upstream data at pinned commits"; ./src/01_fetch.sh
  # every step in FULL_REPRODUCTION.md, in order
  (
    cd src
    test -s ../FULL_REPRODUCTION.md
    grep -q '^\x60\x60\x60bash$' ../FULL_REPRODUCTION.md || { echo "Missing bash command block in FULL_REPRODUCTION.md" >&2; exit 1; }
    sed -n '/^\x60\x60\x60bash$/,/^\x60\x60\x60$/p' ../FULL_REPRODUCTION.md | sed '1d;$d' | sed 's|MRBAYES=/path/to/mb ||' | while IFS= read -r line; do
      if [[ "$line" == *"<"* ]]; then echo "-- skipped (needs a local file or clone; run by hand): $line"; continue; fi
      [[ -z "$line" ]] && continue
      echo "-- $line"; bash -c "${line%%#*}"
    done
  )
fi

step "sound changes: E42 and the reversibility sweep (E56)"
( cd src && python3 41_addendum12.py e42 >/dev/null && python3 43_addendum14.py e56 )
step "shared innovations, cleaned and polarised (E46)"
( cd src && python3 41_addendum12.py e46 >/dev/null )
step "root sensitivity (E57; IQ-TREE runs are skipped where stored)"
( cd src && python3 43_addendum14.py e57 )
step "audit trail and decisive comparisons"
( cd src && python3 43_addendum14.py audit && python3 43_addendum14.py decisive && python3 43_addendum14.py reflexes >/dev/null )
step "principal estimates"
python3 src/44_principal.py
if [[ "$mode" == "full" ]]; then
  step "final decision and legacy figures"
  ( cd src && python3 12_decide.py && python3 13_figures.py )
fi
step "figures, paper and supplement"
bash paper/build.sh
echo; echo "done in $(( $(date +%s) - t0 )) s"
