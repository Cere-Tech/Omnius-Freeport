# Omnius Freeport — Open-Source Stack Evaluation v1

*2026-12-19; documentation audit 2026-12-23 (Persona rename, Maxivisor note). Rule: mature open source wherever possible; permissive licenses preferred for anything embedded in the client (consistent with MIT); copyleft only as separate services we don't modify-and-hide. License/maintenance facts checked against web sources 2026-12-19; re-verify before committing (the TensorDock lesson).*

## Peer distribution
- **libtorrent (Rasterbar)** — BSD-3-Clause, actively maintained (2.1.x, Dec 2026). The default choice: swarming, DHT, NAT traversal, encryption, rate limiting, bindings. Our spike's chunk/manifest/ledger layer sits on top; libtorrent moves bytes.
- Alternative: roll our own on QUIC — rejected for Phase 1; reinventing swarming is how projects die.

## Desktop client
- **Tauri** — MIT/Apache-2.0, Rust core + web UI, small binaries, auto-updater with signature verification. Fits the Persona updater pattern.
- Alternative: Electron (MIT) — heavier, larger attack surface; only if Tauri webview quirks block us.

## Backend services
- Language: **Go or Rust** for services (single binaries, good concurrency); Python acceptable for early prototypes (spike) but not the store.
- **PostgreSQL** — PostgreSQL License (permissive). Accounts, catalog, licenses, ledger. The ledger wants real transactions; Postgres is the boring correct answer.
- **Valkey** — BSD-3-Clause (Redis fork after Redis went source-available). Cache, rate limiting, queues' hot state.
- **NATS** — Apache-2.0. Job dispatch to pool nodes, presence, pub/sub. Lightweight vs Kafka.

## Object storage (seed fleet / chunk origin)
- **SeaweedFS** — Apache-2.0, maintained, single binary, many-small-files strength. Recommended.
- **Garage** — AGPL-3.0, geo-distributed small clusters; fine as an unmodified separate service, but AGPL obligations if modified. Phase 5 federation candidate.
- **MinIO** — REJECTED: community edition AGPL, source-only, repository archived April 2026, vendor pushing commercial AIStor. Exactly the dead-end pattern to avoid.

## Identity (cross-project Omnius account — now Omnius Maxivisor)

*Update 2026-12-23: identity/SSO/credits/messaging/admin are planned
as **Maxivisor** modules around a tiny hardened identity core
(standard protocols only: OIDC/OAuth2, WebAuthn/passkeys). The
candidates below are possible components inside Maxivisor, not a
separate Freeport account system. Design-stage.*
- **Ory Kratos + Hydra** — Apache-2.0, headless/API-first, OpenID Certified; we build our own login UX (important: one account across Freeport/Persona/Gather, passkeys, pairwise identifiers for age tokens). Some enterprise features under Ory Enterprise License — avoid depending on them.
- **Keycloak** — Apache-2.0, CNCF, most deployed; heavier (Java), workforce-SSO flavored. Fallback if Ory gaps bite.
- Age-assurance tokens stored as minimal metadata against the identity, per Appendix A of `docs/design.md` — no ID images ever. Tiers (Chris, 2026-12-23): general store any age with a 13+ account floor, non-generated adult material 18+, generation/compute 21+.

## AI compute runtime (Phase 3+)
- **ComfyUI** — GPL-3.0; run as a separate service on nodes (already the Persona engine), never embedded in the client. Workflow JSON is the job format.
- **llama.cpp** — MIT; chat/voice inference on pool nodes.
- Sandboxing: containers (Podman, Apache-2.0) or microVMs (Firecracker, Apache-2.0) for hostile-job isolation.

## Community/chat (later phases)
- **Matrix** protocol; Synapse is AGPL-3.0 (separate service OK), Conduit/Continuwuity lighter. Decide when community features are scheduled, not before.

## Linux compatibility
- **Proton/Wine** — LGPL; separate runtime, standard practice. Phase 1+ for Windows titles on Linux.

## Explicit non-open-source exceptions (from design)
Payment rails, competitive anti-cheat secrecy, publisher DRM, age-verification issuers/vendors, tax/legal compliance. Everything else defaults open.

## Recommendation summary
libtorrent + Tauri client; Go/Rust services on PostgreSQL + Valkey + NATS; SeaweedFS origin storage; Ory identity; ComfyUI/llama.cpp as node services in Podman/Firecracker sandboxes. All permissive or cleanly separable copyleft; no archived/abandoned projects; no source-available traps.
