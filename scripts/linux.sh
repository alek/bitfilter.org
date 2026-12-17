#!/bin/bash
# Runs inside a gcc:15 container: compile cases.c under each configuration, run all ten cases, print one line per result.
cd /w
declare -A C=(
 [none]="-O2 -fno-stack-protector -U_FORTIFY_SOURCE"
 [canary]="-O2 -fstack-protector-strong -U_FORTIFY_SOURCE"
 [fortify3_only]="-O2 -fno-stack-protector -D_FORTIFY_SOURCE=3"
 [hardened]="-O2 -fhardened"
 [asan]="-O1 -g -fsanitize=address"
 [bounds]="-O2 -fhardened -fsanitize=bounds-strict -fsanitize-undefined-trap-on-error"
)
for k in none canary fortify3_only hardened asan bounds; do
  gcc ${C[$k]} -w -o /tmp/b_$k cases.c || { echo "$k COMPILEFAIL"; continue; }
  for i in 0 1 2 3 4 5 6 7 8 9; do
    out=$(/tmp/b_$k $i 64 2>/tmp/err); rc=$?
    echo "$k|$i|$rc|$out|$(head -c 120 /tmp/err | tr '\n' ' ')"
  done
done
gcc --version | head -1; ldd --version | head -1
