#!/bin/sh
set -eu
cd "$(dirname "$0")"
sdk=${MPC_SDK:-"$PWD/.sdk"}
rev=0e1866d2bb7d7527b4a1bde532aa754516bd0544
if [ ! -d "$sdk" ]; then
    git init "$sdk"
    git -C "$sdk" fetch --depth 1 https://github.com/inmusic-software/mpc-plugin-builder-sdk.git "$rev"
    git -C "$sdk" checkout --detach FETCH_HEAD
fi
test "$(git -C "$sdk" rev-parse HEAD)" = "$rev"
export ZIG_GLOBAL_CACHE_DIR=${ZIG_GLOBAL_CACHE_DIR:-"$PWD/build/zig-cache"}
if [ ! -x "$sdk/.sdk-tools/zigenv/bin/python" ]; then
    python3 -m venv "$sdk/.sdk-tools/zigenv"
fi
export ZIG="$sdk/.sdk-tools/zigenv/bin/python"
if [ "$("$ZIG" -m ziglang version 2>/dev/null || true)" != "0.17.1" ]; then
    "$ZIG" -m pip install ziglang==0.17.1
fi
node generate.js
python3 "$sdk/tools/build.py" .
PYTHONPATH="$sdk/tools" python3 touch.py
python3 "$sdk/tools/validate.py" . --strict
python3 "$sdk/tools/package.py" .
zip -q dist/analogbeast-0.1.3-mpc.zip LICENSE SDK-LICENSE
