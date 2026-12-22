#!/bin/bash
cd "$(dirname "$0")" || exit 1
# still.sh NAME S FRAMES...  test pictures (one browser per picture)
export SHIM_MCCOMPAT=0x800000001      # picks the NVIDIA card
mkdir -p uji; N=$1; S=$2; shift 2; mkdir -p uji
for f in "$@"; do node_modules/.bin/remotion still --config=remotion.config.mjs bundel uji uji/${N}_$f.png --frame=$f --log=verbose --props="{\"S\":$S,\"teks\":false,\"suara\":false,\"opt\":${OPT:-{\}}}" 2>&1 | cut -c1-900 | grep -a "SIAP\|GAMBAR\|rror\|WARN\|THREE" | head -14; done
