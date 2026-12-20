#!/bin/bash
N="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p /workspace/v2build/png/$1
for f in $N/$1/${4:-*}.html; do b=$(basename $f .html)
 timeout 40 google-chrome --headless=new --no-sandbox --disable-gpu --hide-scrollbars --allow-file-access-from-files --window-size=$2,$3 --virtual-time-budget=3000 --screenshot=/workspace/v2build/png/$1/$b.png file://$f >/dev/null 2>&1 || echo FAIL $b
done
