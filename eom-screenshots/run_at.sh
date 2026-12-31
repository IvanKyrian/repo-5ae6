#!/bin/bash
# Cierre completo a una hora dada. Uso: run_at.sh 2026-12-31T14:00:00 2026-11-30T14:00:00 <outdir> "31 Dec 2026, 14:00 London"   (horas en UTC)
# Hyperliquid y Lighter en el segundo 0; el resto arranca 6 s despues para no frenarlos.
# Las lecturas por bloque esperan 20 s mas para que el bloque de la hora ya exista.
cd "$(dirname "$0")"; T=$1; PREV=$2; O=$3; TITLE=$4; mkdir -p "$O"/{exact,debank,rates,pos}; F="$O/Class A&B Screenshots.pptx"; rm -f "$F"
node exact_capture.js "$T" "$O/exact" > "$O/exact.log" 2>&1 & E=$!
S=$(( $(date -u -d "$T" +%s) + 6 - $(date +%s) )); [ $S -gt 0 ] && sleep $S
node debank_capture.js "$O/debank" > "$O/debank.log" 2>&1 & A=$!
(node positions_capture.js "$O/pos" > "$O/pos.log" 2>&1; x=$?; node rates_capture.js "$O/rates" > "$O/rates.log" 2>&1 && exit $x) & C=$!
node pages_capture.js "$O/pos" > "$O/pages.log" 2>&1 & D=$!
(sleep 20; python3 rates_at.py "$T" "$O/rates.json" > "$O/rates_at.log" 2>&1 && python3 crv_at.py "$O/rates.json" "$O/crv.json" > "$O/crv_at.log" 2>&1) & G=$!
(sleep 20; python3 stake_at.py "$T" "$PREV" "$O/stake.json" > "$O/stake_at.log" 2>&1) & H=$!
python3 starknet_at.py "$O/starknet.json" > "$O/starknet_at.log" 2>&1 & I=$!
python3 tac_at.py "$O/tac.json" > "$O/tac_at.log" 2>&1 & K=$!
M=; if python3 -c "import json;exit(not json.load(open('config.json')).get('midnight'))"; then mkdir -p "$O/mid"
(sleep 20; python3 midnight_at.py "$T" "$O/midnight.json" > "$O/midnight_at.log" 2>&1 && node midnight_capture.js "$O/mid" > "$O/mid.log" 2>&1) & M=$!; fi
for x in "exact $E" "debank $A" "positions+rates $C" "pages $D" "rates_at+crv $G" "stake_at $H" "starknet $I" "tac $K" ${M:+"midnight $M"}; do set -- $x; wait $2 && echo "$1 ok" || echo "$1 FALLO"; done
echo "capturas listas $(date -u +%H:%M:%S)"
python3 exact_deck.py "$O/exact" "$F" "$TITLE"; python3 debank_deck.py "$O/debank" "$F" "$TITLE"
[ -f "$O/midnight.json" ] && python3 midnight_deck.py "$O/midnight.json" "$O/mid" "$F"
python3 rates_deck.py "$O/rates.json" "$O/rates" "$F" "$TITLE" | grep -c pantalla; python3 positions_deck.py "$O/stake.json" "$O/pos" "$F" "$TITLE"
python3 check_deck.py "$F"
python3 to_google.py "$F" "$O/google.pptx"
echo "terminado $(date -u +%H:%M:%S)"; ls -la "$F"
