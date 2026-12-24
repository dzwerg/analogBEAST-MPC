#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
export MPC_SDK=${MPC_SDK:-"$PWD/.sdk"}
test "$(git -C "$1" rev-parse HEAD)" = 515e99d81799f1aa52d0da82cfc068a1face728b
f="$1/analogbeast_field"
{
    sed -n '5p;8,19p;22p;24,82p' "$f/analogbeast_field.cpp"
    sed -n '/^enum { OP1F/,/^struct Field {/p' src/field.h | sed '$d'
    cat "$f/dsp.h"
} >build/reference.h
c++ -O2 -std=c++17 -Ibuild -I"$MPC_SDK/framework" tests/check.cpp -o build/check
build/check
python3 tests/roundtrip.py "$1"
