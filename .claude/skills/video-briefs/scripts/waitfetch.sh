#!/bin/bash
# Wait for StefanBrain runs to finish, then download each brief. Run in the background.
# usage: waitfetch.sh <out_dir> <CODE> <run_id> [<CODE> <run_id> ...]   -> <out_dir>/<CODE>_brief.md
HERE="$(cd "$(dirname "$0")" && pwd)"; D=$1; shift
while [ $# -gt 0 ]; do
  C=$1; R=$2; shift 2
  for i in $(seq 1 180); do
    a=$(curl -sS "https://stefanbrain.com/api/developers/v1/runs/$R" | python3 -c "import sys,json;print(json.load(sys.stdin)['status'])")
    case "$a" in running|queued|pending) sleep 15;; *) break;; esac
  done
  echo "$C=$a"; (cd "$D" && python3 -I "$HERE/sbfetch.py" "$R" "${C}_brief.md")
done
