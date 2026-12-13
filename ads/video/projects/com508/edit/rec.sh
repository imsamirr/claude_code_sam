#!/bin/bash
# rec.sh <gen_id> <download_url> [usd]  -> looks up the key in gen/_pending.json and records/downloads it
cd "$(dirname "$0")/.." && k=$(python3 -c "import json,sys;print(json.load(open('gen/_pending.json'))['$1'])") && python3 edit/rev.py add "$k" "$1" "$2" "${3:-0.03}"
