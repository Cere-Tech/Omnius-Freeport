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
  store value, forever; credits never expire). Credits are internal
  only — no cash-out and no credit auction or trading between users;
  cash-out feasibility may be re-explored later, but it is shelved,
  not promised (Chris, 2026-12-23).
- **AI compute** — the pool eventually runs the models of
  [Omnius Persona](https://github.com/Cere-Tech/Omnius-Persona) and beyond.
- **Preservation** — DRM sunsets are mandatory and priced; the surcharge
  funds keeping sunsetted games' servers alive.
- **Developer terms that favor the small** — 10% for small indie and
  open-source DRM-free titles, scaling up only for long DRM and blockbuster
  revenue. Big titles subsidize small-title discovery.
- **SFW by default, tiered by age** — the general store is for any
  age (accounts have a 13+ floor); non-generated adult material is
  18+ only, behind strong age proof and an explicit opt-in toggle,
  off by default even for verified adults; adult generation/compute
  is 21+ (Chris, 2026-12-23). Verified SFW generated content may be
  any age; publicly displayed generated content reported as not
  actually SFW is always removed from public display pending review,
  reinstated only if verified SFW.
- **Open source wherever possible** — see `docs/stack-evaluation.md`.

## Part of Omnius

Freeport is the game store of **Omnius**, a family of open-source
tools built on shared cornerstones (stated 2026-12-23): **modularity,
interconnectivity, and flexibility**, alongside ownership and
portability ("you put in the work, you get to keep your work"), open
source wherever possible, public disclosure, forks welcome ("Don't
like the rails? Get the fork out"), designing the whole platform
first, rewarding good-faith and small actors, extra fun strictly
opt-in, no crypto (internal credits only), fair credit, provenance
IDs advertised openly (ownership covers bad behavior too), and
measure twice, cut once.

The family: **Persona** (characters), **Gather** (social — "Gather
here. Keep your connections."), **Freeport** (game store),
**Beatstorm** (music creation), **Tephra** (AI-DJ radio),
**SongSense** (music packets for AI), **Maxivisor** (identity / SSO /
credits / messaging / admin modules around a hardened core — the
planned home of the cross-project account and credit ledger),
**Collab** (secure backend-frontend go-between, operable by AIs
through capability-scoped, audited grants), **Vessara**
(character-body packet layer, plus Vessara Watch video perception),
and **Legal** (unified plain-English Terms/Privacy, which must state
the same age tiers and internal-credits-only / no-cash-out rules).
Several are
design-stage; each module must also work standalone and degrade
gracefully without the others. A shared **Omnius Packet Protocol**
(common envelope, capability negotiation — "announce capabilities,
not identity" — shared timeline, scoped tokens and grants, signed
packets) is planned to interconnect them; spec v0.1 is design-stage,
not built. The public face of Omnius is **Ember Wilde**, an AI
character who is always clearly labeled as AI and SFW in public.

## Status

Phase 0 (foundations), design-stage beyond the spike. The design is
complete v1; a working spike proves peer chunk distribution, repair,
delta updates, and the credit ledger on one machine (localhost) —
two-real-machine transfer is still ahead. Documentation last audited
2026-12-23:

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
