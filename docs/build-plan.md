# Freeport by Omnius — Build Plan v1

*Created 2026-12-19, following docs/design.md; documentation audit
2026-12-23. Principle: design whole, build in slices; every phase
useful on its own; nothing depends on a later phase existing.
Omnius cornerstones (2026-12-23): modularity, interconnectivity,
flexibility — plus ownership/portability, open source wherever
possible, public disclosure, forks welcome, reward good-faith and
small actors, extra fun strictly opt-in, no crypto (internal credits
only), fair credit, provenance IDs advertised openly, measure twice
cut once. Cross-project account/credits are planned as Maxivisor
modules; a shared Omnius Packet Protocol (spec v0.1) is design-stage.
Status: Phase 0 spike verified on localhost 2026-12-19; Phases 1+
not started. Chris's 2026-12-23 rulings applied: credits are
internal only (100 = $1, never expire, no cash-out, no credit
auction/trading — cash-out feasibility may be re-explored later,
shelved, not promised); age tiers are general store any age with a
13+ account floor, non-generated adult material 18+,
generation/compute 21+.*

## Phase 0 — Foundations (design + proof of concept)

**Goal:** prove the two riskiest loops on a bench before building a store around them.

- Finalize design decisions (done 2026-12-19: name, credits, DRM, cuts, age gating, catalog, cross-project accounts).
- **Spike A — peer distribution:** two machines exchange a game build as hashed encrypted chunks (libtorrent candidate); measure speed, resume, corruption handling, delta update.
- **Spike B — credit receipts:** seeding event produces a signed, source-tagged ledger entry; ledger is append-only and auditable from day one.
- Open-source stack evaluation with license check (permissive preferred for client): client shell (Tauri candidate), backend, database, object storage, identity.
- Repo, license (MIT, consistent with Omnius Persona), public design doc.

**Exit criteria:** a game build moves peer-to-peer between two real machines, and the seeder's ledger shows credits minted against verified bytes served.

## Phase 1 — Client + library + peer distribution (free catalog)

**Goal:** a working launcher people can actually use, with zero payments complexity.

- Desktop client (Windows first, Linux close behind — open-source audience), account system designed as the cross-project Omnius account (Maxivisor) from the start.
- Catalog of open-source games + friendly indie titles given away or pay-what-you-want; no checkout yet.
- Library, installs, updates (delta patches via peer distribution), offline play guaranteed, DRM labels shown even when everything is DRM-free (habit-forming transparency).
- Seeding opt-in with caps (upload Mbps, GB/month, schedule, pause-while-gaming); credit earning live; rate board showing current earn rates (transparency dashboard v1).
- SFW-only catalog; general store for any age with a 13+ account floor; age-proof methods stubbed/designed, not yet needed with an all-SFW catalog.

**Exit criteria:** a stranger can install Freeport, download a real game from peers, play it offline, seed it, and watch credits accrue at published rates.

## Phase 2 — Store

**Goal:** real money, real developers, the founding catalog strategy.

- Payments (card rails via established processor; credits spendable, partial credit + cash), refunds, receipts, tax handling for developer payouts.
- Developer portal: publishing, pricing, DRM choice with sunset terms, content labeling, sales analytics, payout at the decided cut schedule (10% small indie/open-source DRM-free → 40% max).
- Watermarking of purchased builds; license records irrevocable by design.
- Reviews, discovery tuned to surface indies, DRM-free filter.
- Indie recruitment begins in earnest; open-source catalog keeps growing in parallel.
- Age assurance goes live before any adult listing: non-generated adult material is 18+ (digital ID wallet, facial estimation, vendor ID+liveness), SFW default + opt-in toggle, server-side enforcement; generation/compute is 21+ (Phase 3+).

**Exit criteria:** a third-party indie developer publishes, sells, and gets paid; a buyer pays part cash/part credits and owns an offline installer.

## Phase 3 — Idle-resource pool

**Goal:** the network starts computing, with Omnius Persona as anchor customer.

- Opt-in GPU/CPU contribution with sandboxing, job-type and content-category controls, utilization/temperature caps, schedules, instant pause on game launch, electricity-cost estimator.
- Async jobs first: image generation queues, upscaling, training shards — delay-tolerant work that fits idle hardware.
- Verified-completion minting: credits only against checked results (redundant execution / spot checks / result validation).
- 21+ requirement for generation/compute jobs, double-verified for compute operators; category routing enforced server-side.
- Omnius Persona jobs run on the pool — the cross-project loop closes.

**Exit criteria:** an Omnius Persona generation completes on a volunteer's GPU, the volunteer earns credits at the published rate, and the electricity estimator's prediction matches reality closely enough to trust.

## Phase 4 — AI services + preservation

**Goal:** open the compute market and mature internal credit
earning/spending across the family.

- Public job market: image/video/voice/chat inference for third parties (generation/compute is 21+); trust tiers for nodes and submitters.
- Credits stay internal only: 100 credits = $1 of store value, never expire, no cash-out, and no credit auction or trading between users. Cash-out feasibility may be re-explored later; it is shelved, not promised, and is not a phase or gate (Chris, 2026-12-23).
- Preservation fund public accounting (funded by DRM-protection surcharges); first sunsetted-server rescues using pool capacity; developer end-of-life escrow terms standard in publishing agreements.
- Cross-platform rewards: buy-in across Freeport / Persona / Gather visibly rewarded.

**Exit criteria:** a contributor earns credits and spends them internally, a developer is paid in full on credit spends, and the preservation fund shows its surcharge funding — all publicly accounted.

## Phase 5 — Scale, federation, preservation at scale

**Goal:** Freeport as infrastructure, not just a store.

- Community-run seed fleets and regional relays; possibly federated stores/catalogs.
- Bigger-title recruitment (Hello Games tier and beyond) on the strength of the audience and the terms.
- Preservation program formalized: sunsetted/closed game servers hosted on the pool as standard practice.
- Revisit remaining legal surface with counsel as scale demands (regional age law, tax; money-transmission questions only if the shelved cash-out feasibility is ever re-explored — not promised).

**Exit criteria:** the platform survives any single party — including us — stepping back: open-source client, exportable libraries, community seed fleets, preserved games still playable.

## Standing rules across all phases

- Open-source solutions wherever possible; permissive licenses for embedded client components.
- Credits minted only against verified value; ledger source-tagged and auditable.
- Transparency as a feature: rates, cuts, fund accounting, and labels are public.
- SFW by default; general store any age with a 13+ account floor,
  non-generated adult material 18+ behind strong age proof +
  explicit opt-in, generation/compute 21+.
- Credits are internal only (100 = $1, never expire): earn and spend
  inside Omnius, with no cash-out and no credit auction/trading.
  Cash-out feasibility may be re-explored later — shelved, not
  promised. Terms/Privacy must state the same rules.
- No kernel-level DRM, ever; offline single-player always.
- Each phase ships something real; no phase is a hostage to the next.
- Modularity/interconnectivity/flexibility: Freeport works standalone;
  family integration (Maxivisor account/credits, Packet Protocol)
  degrades gracefully and is never a hostage either.
- No crypto, ever: credits are an internal ledger only. License-barred
  tools are never bundled.

## Implementation outline (added 2026-12-19)

Naming note (Chris, 2026-12-19; updated 2026-12-23): **"Freeport by Omnius"** and **"Omnius Freeport"** are interchangeable, following the family convention (Omnius Persona — renamed from Omnius Studio 2026-12-20 — Omnius Freeport, Omnius Gather).

### Phase 0 — Foundations
- **Implement:** chunking + hashing + encryption of a game build; peer transfer between two machines (libtorrent candidate); delta update (only changed chunks move); signed seeding receipts; append-only credit ledger prototype; stack/license evaluation; repo + MIT license + public design doc.
- **Requires:** two test machines, one real game build to move, decisions on chunk size/encryption, ledger schema (source-tagged from day one).
- **Gate to Phase 1:** build transfers peer-to-peer reliably (resume, corruption detected and re-fetched), delta update works, seeder ledger credits match verified bytes. If peer transfer is flaky here, nothing above it matters — fix before building UI.

### Phase 1 — Client + library + peer distribution
- **Implement:** desktop client (Windows first, Linux close behind); cross-project Omnius account via Maxivisor (designed once, used family-wide; 13+ account floor, general store SFW for any age); catalog service with DRM/content labels; library/install/update/offline launch; seeding opt-in with caps, schedules, pause-while-gaming; credit earning + public rate board; platform seed fleet so unpopular titles still download.
- **Requires:** open-source/free catalog secured (licenses verified per title); hosting for catalog/tracker/seed fleet; client auto-update with checksum verification (reuse Omnius Persona updater pattern); support/feedback channel.
- **Gate to Phase 2:** strangers install, download from peers, play offline, seed, and accrue credits without hand-holding; download success rate and seed availability healthy; no trust incidents (client does exactly what it says).

### Phase 2 — Store
- **Implement:** checkout (cash, credits, mixed), refunds, receipts; developer portal (publishing, pricing, DRM choice + sunset terms, content labels, analytics, payouts at decided cut schedule); watermarking; reviews + indie-surfacing discovery + DRM-free filter; age assurance for non-generated adult material at 18+ (digital ID wallet, facial estimation, vendor ID+liveness) with SFW default and opt-in toggle, server-side enforcement; generation/compute held to 21+ in Phase 3+.
- **Requires:** payment processor + payout rails; tax handling for developer payouts; publishing agreement (cuts, sunset, escrow, labeling penalties); moderation/reporting process; legal review of age-assurance and consumer Terms/Privacy (stating the age tiers and internal-credits-only / no-cash-out rules) before first adult listing.
- **Gate to Phase 3:** third-party indies publish, sell, and get paid correctly; buyers own offline installers; credit spend reconciles against reserve; chargeback/fraud rates manageable.

### Phase 3 — Idle-resource pool
- **Implement:** opt-in GPU/CPU contribution; sandboxing so jobs cannot touch the host; job scheduler with category routing; utilization/temperature caps, schedules, instant pause; electricity estimator; verified-completion minting (redundant execution/spot checks); 21+ gate for generation/compute jobs (double-verified for compute operators); Omnius Persona as first compute customer.
- **Requires:** job format + runtime (ComfyUI-style workflows first); result-validation method per job type; abuse model (fake nodes, stolen results, hostile jobs); enough volunteer nodes for queue times to be sane.
- **Gate to Phase 4:** Persona generations complete on volunteer GPUs at published rates; estimator predictions match measured power draw; no sandbox escapes or category-routing failures.

### Phase 4 — AI services + preservation
- **Implement:** public compute job market (image/video/voice/chat, generation/compute 21+); trust tiers for nodes/submitters; internal credit earning/spending across the family (100 = $1, never expire, no cash-out, no credit auction/trading — cash-out shelved, not promised); preservation fund public accounting; first sunsetted-server rescues on pool capacity; cross-platform (Persona/Gather) buy-in rewards.
- **Requires:** legal review of consumer/credit terms (internal-only credits, no cash-out) and tax handling for developer payouts; identity/age verification vendor(s) for the 18+/21+ tiers; reserve policy for outstanding credits; preservation escrow terms in publishing agreements.
- **Gate to Phase 5:** public job market settles cleanly end to end; credits earned and spent internally reconcile against reserve; developers paid in full on credit spends; fund accounting public and reconciled; at least one preserved game running on the pool.

### Phase 5 — Scale, federation, preservation at scale
- **Implement:** community seed fleets/regional relays; possible federated catalogs; bigger-title recruitment; formal preservation program; regional legal compliance as scale demands.
- **Requires:** governance model for community operators; funding that does not depend on any single title/publisher; succession plan so libraries survive the operator.
- **Gate (steady state):** platform survives any single party stepping back — open-source client, exportable libraries, community fleets, preserved games playable.

**Founding developer (Chris, 2026-12-19):** Chris has a friend developing a game solo/with a few friends; he intends to approach him as Freeport's first/founding developer at **0% fees permanently**, with Freeport eating processing costs unless the game becomes a runaway hit ("goes mushroom clouds"), at which point terms get revisited by handshake/agreement. Primary value: a real game to test Phase 0/1 distribution against, plus friendship. Non-exclusive; formal terms when the time is right.

**Phase 0 spike built 2026-12-19** in this repo at `spike/`
(freeport.py + demo.sh + README): chunk/hash/encrypt pack, TCP peer fetch with verification, resume/repair, delta updates, hash-chained source-tagged credit ledger. Demo verified: 5.2 MB fake game, cold fetch 22 chunks, corrupted chunk repaired with 1 refetch, v1.1 delta moved only 3 chunks, installs byte-identical, ledger reconciles. Limitations documented in spike README (spike-grade encryption, attested receipts, single localhost peer).
