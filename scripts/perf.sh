#!/bin/bash
# Runs inside gcc:15: builds SQLite 3.50.4 with its speedtest1 benchmark under each hardening configuration and times it.

cd /tmp && curl -sO https://www.sqlite.org/2025/sqlite-amalgamation-3500400.zip && curl -sO https://raw.githubusercontent.com/sqlite/sqlite/version-3.50.4/test/speedtest1.c
python3 -c "import zipfile;zipfile.ZipFile('sqlite-amalgamation-3500400.zip').extractall('.')" 2>/dev/null || (apt-get -qq update >/dev/null && apt-get -qq install -y unzip >/dev/null && unzip -q sqlite-amalgamation-3500400.zip)
cd sqlite-amalgamation-3500400 && cp ../speedtest1.c .
declare -A C=(
 [baseline]="-O2 -fno-stack-protector -U_FORTIFY_SOURCE"
 [canary_strong]="-O2 -fstack-protector-strong -U_FORTIFY_SOURCE"
 [canary_all]="-O2 -fstack-protector-all -U_FORTIFY_SOURCE"
 [fortify3]="-O2 -fno-stack-protector -D_FORTIFY_SOURCE=3"
 [pac_bti]="-O2 -fno-stack-protector -U_FORTIFY_SOURCE -mbranch-protection=standard"
 [autoinit_zero]="-O2 -fno-stack-protector -U_FORTIFY_SOURCE -ftrivial-auto-var-init=zero"
 [hardened]="-O2 -fhardened"
 [asan]="-O2 -fsanitize=address"
)
for k in baseline canary_strong canary_all fortify3 pac_bti autoinit_zero hardened asan; do
  gcc ${C[$k]} -w -DSQLITE_OMIT_LOAD_EXTENSION -o st_$k speedtest1.c sqlite3.c -lpthread -lm
done
TIMEFORMAT=%U
for rep in 1 2 3 4 5 6 7 8 9; do
  for k in baseline canary_strong canary_all fortify3 pac_bti autoinit_zero hardened asan; do
    u=$( { time ./st_$k --size 150 --memdb >/dev/null 2>&1; } 2>&1 )
    echo "$k $rep $u"
  done
done
nproc; grep -o 'paca\|pacg\|bti' /proc/cpuinfo | sort -u | tr '\n' ' '; echo
