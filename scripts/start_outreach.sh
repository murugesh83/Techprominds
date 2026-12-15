#!/usr/bin/env bash
# Everything in one go, on your Mac:  bash scripts/start_outreach.sh PA NJ OH
#   1. finds heating/plumbing companies and their emails (free data)
#   2. writes each company's demo link and 3 emails
#   3. sets your Mac to send 20 a day, every weekday, by itself
set -euo pipefail
cd "$(dirname "$0")/.."
[[ $# -gt 0 ]] || set -- PA NJ OH
OUT="$HOME/TechproOutreach"; mkdir -p "$OUT"; chmod 700 "$OUT"

echo "Postal address for the bottom of each email (the law requires a real one)."
read -r -p "Address: " ADDRESS
[[ ${#ADDRESS} -ge 10 ]] || { echo "That address looks too short."; exit 1; }
read -r -p "Your first name for the signature [Murugesh]: " NAME; NAME="${NAME:-Murugesh}"

if [[ -f "$OUT/sites.txt" ]]; then
  python3 scripts/find_prospects.py "$@" --sites "$OUT/sites.txt" --out "$OUT/prospects.csv"
else
  python3 scripts/find_prospects.py "$@" --out "$OUT/prospects.csv"
fi
python3 scripts/hvac_outreach.py "$OUT/prospects.csv" "$OUT/to_send_new.csv" --sender "$NAME" --address "$ADDRESS"
bash scripts/setup_mac_autosend.sh "$OUT/to_send_new.csv"
