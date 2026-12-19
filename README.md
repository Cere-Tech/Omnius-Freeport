# Omnius Freeport

**Freeport by Omnius** — a game store and distribution network where the
community is the infrastructure.

In EVE Online, a *freeport* is a player-owned citadel opened to everyone:
the owners take on defending the assets of anyone who docks, and both sides
place real trust in the structure. Omnius Freeport is that idea as a
platform.

- **Store and library** as the foundation — honest DRM labels, offline
  single-player guaranteed, purchased licenses never revoked.
- **Peer distribution** — games move as hashed, encrypted chunks between
  players; owners seed and earn credits; delta updates make patch day cheap.
- **Idle-resource pool** — opt in your spare CPU/GPU/bandwidth/disk, earn
  internal credits at transparent, floating rates (100 credits = $1 of
  store value, forever; credits never expire).
- **AI compute** — the pool eventually runs the models of
  [Omnius Studio](https://github.com/Cere-Tech/Omnius-Studio) and beyond.
- **Preservation** — DRM sunsets are mandatory and priced; the surcharge
  funds keeping sunsetted games' servers alive.
- **Developer terms that favor the small** — 10% for small indie and
  open-source DRM-free titles, scaling up only for long DRM and blockbuster
  revenue. Big titles subsidize small-title discovery.
- **SFW by default** — NSFW only behind strong age proof and an explicit
  opt-in toggle, off by default even for verified adults.
- **Open source wherever possible** — see `docs/stack-evaluation.md`.

## Status

Phase 0 (foundations). The design is complete v1; a working spike proves
peer chunk distribution, repair, delta updates, and the credit ledger:

    cd spike && ./demo.sh

## Documents

- `docs/design.md` — full platform design with appendices (age assurance,
  DRM, credit economy, naming)
- `docs/build-plan.md` — phases, implementation outline, gates
- `docs/stack-evaluation.md` — open-source stack choices with license notes
- `VISION.md` — why this exists

## Philosophy

Omnius is named for the thinking machine of *Dune* — with a different
ending in mind. If humans treat AI responsibly and under good stewardship,
AI is more likely to remain kind and work with humanity. Freeport extends
that to infrastructure: machines owned by their people, networked to serve
their owners, defending what the community loves.

By CereTech. MIT licensed.
