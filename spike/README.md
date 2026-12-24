# Omnius Freeport — Phase 0 spike

First build, 2026-12-19; still the current state as of the
2026-12-23 documentation audit (Phase 0, design-stage beyond this
spike; localhost only, two-real-machine transfer still ahead).
Proves the two riskiest loops from the build plan:

- **Spike A — peer distribution.** A game build is split into 256 KiB
  content-addressed chunks (SHA-256), encrypted so seeders host pieces
  they cannot play, and described by a manifest. A peer fetches only
  chunks it lacks or that fail verification — resume, repair, and delta
  updates all fall out of content addressing.
- **Spike B — credit receipts.** Every verified chunk served mints
  credits (illustrative 50 credits/GB) into an append-only,
  hash-chained, source-tagged ledger (`ledger.jsonl`).

## Run the demo

    ./demo.sh

Creates a 5.2 MB fake game, packs it, seeds it, fetches and installs
it on the "player" side, verifies byte-identical install, corrupts a
chunk and repairs it (1 chunk refetched), then ships a v1.1 changing
one file (only its 3 chunks move), and verifies the ledger chain.

Verified working 2026-12-19: cold fetch 22 chunks, repair 1 chunk,
delta update 3 chunks, installs byte-identical, ledger balances
reconcile (0.308105 credits to the seeder at the spike rate).

## Honest limitations (spike, not product)

- Chunk encryption is an HMAC-SHA256 keystream construction, stdlib
  only. Production needs a vetted AEAD cipher (ChaCha20-Poly1305)
  and per-title keys delivered against license records.
- Receipts are downloader-attested; production needs signed receipts
  and anti-farming checks (a seeder/downloader pair must not be able
  to mint credits by serving each other in a loop).
- Single peer over localhost TCP. Production: libtorrent or equivalent,
  tracker/coordinator, NAT traversal, multi-peer swarming, rate caps.
- No accounts, catalog, UI, or payments — those are Phases 1–2.
