#!/bin/bash
cd "$(dirname "$0")" || exit 1
mkdir -p uji; node_modules/.bin/remotion bundle --config=remotion.config.mjs src/index.jsx --out-dir=bundel 2>&1 | grep -ai "error" -A6 | head -20
