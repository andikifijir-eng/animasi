#!/bin/bash
cd /d/stick3d/proj/ID03-tangki; node_modules/.bin/remotion bundle --config=remotion.config.mjs src/index.jsx --out-dir=bundel 2>&1 | grep -ai "error" -A8 | head -24
