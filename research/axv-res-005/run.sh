#!/bin/sh
set -eu
cd "$(dirname "$0")"
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
curl -fsSL --retry 2 https://raw.githubusercontent.com/METR/eval-analysis-public/52cb829c7a2efb2d659285c4b1768d191d97f8d2/reports/time-horizon-1-1/data/raw/runs.jsonl -o "$dir/runs"
curl -fsSL --retry 2 https://raw.githubusercontent.com/nican2018/shade-arena-jev-monitor/9db4d741ecb8431e3da671f00d8dd7ae40dd2682/monitor_comparison/variants_scores.jsonl -o "$dir/variants"
python3 -I A.py
python3 -I B.py "$dir/runs"
python3 -I C.py "$dir/variants"
python3 -I verify.py "$dir/runs" "$dir/variants"
