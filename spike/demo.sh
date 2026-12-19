#!/bin/bash
set -e
rm -rf demo && mkdir -p demo/game/assets demo/game/bin
head -c 3000000 /dev/urandom > demo/game/assets/textures.bin
head -c 1500000 /dev/urandom > demo/game/assets/audio.bin
head -c 700000 /dev/urandom > demo/game/bin/game.exe
echo "demo game readme" > demo/game/README.txt

python3 freeport.py pack demo/game demo/seeder-store
python3 freeport.py serve demo/seeder-store --ledger demo/ledger.jsonl --seeder chris &
SERVER=$!
sleep 1

echo "--- first fetch (cold) ---"
python3 freeport.py fetch demo/player-store
python3 freeport.py install demo/player-store demo/installed
diff -r demo/game demo/installed && echo "INSTALL VERIFIED: identical to original"

echo "--- corrupt a chunk, refetch (resume/repair) ---"
CHUNK=$(ls demo/player-store | grep -v manifest | head -1)
printf 'XXXX' | dd of=demo/player-store/$CHUNK bs=1 seek=100 conv=notrunc 2>/dev/null
python3 freeport.py fetch demo/player-store

echo "--- delta update: change one file, repack as v1.1 ---"
head -c 700000 /dev/urandom > demo/game/bin/game.exe
python3 freeport.py pack demo/game demo/seeder-store --version 1.1
python3 freeport.py fetch demo/player-store
python3 freeport.py install demo/player-store demo/installed
diff -r demo/game demo/installed && echo "UPDATE VERIFIED: identical to v1.1"

kill $SERVER
echo "--- ledger ---"
python3 -c "
from freeport import Ledger
from pathlib import Path
print('balances:', Ledger.verify(Path('demo/ledger.jsonl')))
print('ledger hash-chain verified')
"
