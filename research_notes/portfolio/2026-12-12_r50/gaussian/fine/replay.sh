#!/usr/bin/env bash
# Validate a previous scan directory or create a full independent replay.
set -euo pipefail
cd "$(dirname "$0")"
if (( $# > 1 )); then exit 2; fi
work=$(mktemp -d)
printf 'Build and result directory %s\n' "$work"
data=$work
if (( $# == 1 )); then
    data=$(cd "$1" && pwd)
else
    python3 -BI emit.py > "$work/lines.cpp"
    g++ -O3 -std=c++17 -Wall -Wextra "$work/lines.cpp" -o "$work/lines"
    "$work/lines" 0 1025 > "$data/a.csv" 2> "$data/a.pick"
    for ((i=1; i<=15; i++)); do
        printf -v j '%02d' "$i"
        "$work/lines" "$((1024*i+1))" "$((1024*i+1025))" > "$data/$j.csv" 2> "$data/$j.pick"
        printf 'Finished segment %s\n' "$j"
    done
fi
python3 -BI audit.py "$data"
g++ -O3 -std=c++17 -Wall -Wextra filter.cpp -o "$work/filter"
cat "$data/a.pick" "$data"/{01..15}.pick | "$work/filter" > "$work/stages.csv" 2> "$work/refine.csv"
cmp "$work/stages.csv" stages.csv
cmp "$work/refine.csv" refine.csv
printf 'Verified stages and refinements from %s\n' "$data"
