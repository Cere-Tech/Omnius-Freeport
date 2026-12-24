# Omnius Freeport — Design v1

**Status:** First full design draft, 2026-12-19; documentation audit
2026-12-23 (names, decisions, and family context brought current),
plus Chris's 2026-12-23 rulings: credits internal only with no
cash-out (shelved, not promised), and age tiers of general store
any age / 13+ account floor, non-generated adult material 18+,
generation/compute 21+. Phase 0 spike verified 2026-12-19 on
localhost; everything beyond the spike is design-stage. Written at
Chris's direction to design the whole platform before prototyping
any single piece.
**Scope of this document:** The complete platform vision — store, peer distribution, idle-resource network, credit economy, and AI compute layer — plus the order we would build it in. This is a design document, not a commitment to build every phase.
**Name:** **Freeport by Omnius** / **Omnius Freeport** (chosen
2026-12-19; see Appendix D).

---

## 1. The idea in one paragraph

A game marketplace and distribution network is only the core foundation. On top of it sits an opt-in distributed network: whenever a member's CPU/GPU aren't busy, or they have spare bandwidth or spare hard-drive space, the network may use those resources — only with their permission, under limits they set — to make the whole network run better. Contributors earn internal credits at a fluctuating rate set by supply and demand. Credits buy games. Eventually, the same contributed resources run AI models (including the ones Omnius Persona uses), so the platform's members collectively power services no single member could afford alone.

Example: a major release (Chris's example: a hypothetical Grand Theft Auto 7) is published through the platform. Buyers download it peer-to-peer, torrent-style. Owners who keep seeding it earn bandwidth credits. The more popular the game, the faster it downloads and the cheaper distribution becomes — popularity helps instead of hurting.

## 2. Why this can win where Steam clones fail

Steam's moat is not technology. It is the library users have already bought, their friends list, and developer habit. Epic spent hundreds of millions on exclusives and free games and still didn't displace it. A clone with a nicer storefront loses.

This platform attacks from a different direction:

- **It pays its users.** Steam extracts rent from the community (30% developer cut, license-not-ownership). This platform returns value: your idle hardware earns you games.
- **Gamers are the perfect compute pool.** The exact people a game store attracts are sitting on powerful GPUs that idle most of the day. No other storefront has tried to turn that into shared infrastructure.
- **Distribution gets cheaper as it grows.** Peer seeding means a hit game costs less per download, not more. That savings can fund credits and a lower developer cut at the same time.
- **The AI layer compounds it.** The compute pool can run image/video/chat/voice models for Omnius Persona and other services, giving the network a second revenue engine that subsidizes the first.

## 3. Principles (inherited from Chris's stated philosophy)

1. **Ownership.** You put in the work, you keep your work. Games bought here should be as close to truly owned as publishers allow; characters, saves, mods, and creations are exportable.
2. **Transparency.** Every rate, fee, and credit calculation is visible to the user, in plain English, before they commit. No hidden meters.
3. **Open source.** The client and protocol are open, like Omnius Persona (MIT). Anyone can audit what runs on their machine — essential when we ask to borrow their GPU.
4. **Opt-in, always.** No resource is used without explicit permission, granular limits, and an instant off switch. Contributing is a choice, never a tax.
5. **Fair dealing with AI.** Consistent with the Omnius philosophy: systems built on stewardship and mutual benefit rather than extraction.
6. **Creators keep more.** A materially lower developer cut than Steam's 30%, funded by peer distribution and the compute economy rather than by squeezing developers.
7. **Omnius cornerstones (2026-12-23).** Modularity,
   interconnectivity, and flexibility, alongside public disclosure,
   forks welcome ("Don't like the rails? Get the fork out"), reward
   good-faith and small actors, extra fun strictly opt-in, no crypto
   (internal credits only), fair credit, provenance IDs advertised
   openly (ownership covers bad behavior too), and measure twice,
   cut once. Freeport is one Omnius module among Persona
   (characters), Gather (social), Beatstorm (music creation), Tephra
   (AI-DJ radio), SongSense (music packets for AI), Maxivisor
   (identity/SSO/credits/messaging/admin around a hardened core),
   Collab (secure backend-frontend go-between), Vessara
   (character-body packets and video perception), and Legal (unified
   plain-English Terms/Privacy) — several design-stage, each working
   standalone. A shared Omnius Packet Protocol (common envelope,
   capability negotiation, shared timeline, scoped tokens/grants,
   signed packets) is planned, spec v0.1 design-stage. Omnius's
   public face is Ember Wilde, an AI character, always clearly
   labeled AI and SFW in public.

## 4. Decisions already made

- **Credits are internal only; no cash-out.** 100 credits = $1 of store value and credits never expire. There is no cash-out and no credit auction or trading between users: credits are earned and spent inside Omnius. Cash-out feasibility may be re-explored later, but it is shelved, not promised, and not built. (Chris, 2026-12-19; confirmed 2026-12-23)
- **Illustrative numbers are not targets.** The "$5–$10 for 20 GB uploaded" figure was an example to explain the concept, not a rate goal. Real rates come from real costs (Section 9). (Chris, 2026-12-19)
- **Design the whole platform first**, then prototype in phases. (Chris, 2026-12-19)
- **SFW by default, tiered by age.** The general store is SFW and for any age, with a 13+ account floor. Non-generated adult material (NSFW games/content that is not AI-generated) is 18+ only: the member must prove 18+ and flip an opt-in toggle in account settings — never displayed by default. Generation/compute is 21+: requesting or running generation/compute jobs requires proven 21+, and compute operators also give explicit category opt-in. Multiple age-proof methods will be offered so members can choose their privacy tradeoff. (Chris, 2026-12-19; tiers aligned 2026-12-23; see Appendix A)

## 5. Proposed decisions (awaiting Chris's call)

- **Fixed redemption, floating earn rates.** 100 credits always equals $1 of store value; what floats is how many credits a contribution earns. This keeps saved credits trustworthy while letting supply/demand price each resource. (Chosen by Chris, 2026-12-19 — Model A, Appendix C; credits never expire.)
- **Credits are not a cryptocurrency.** A plain internal ledger, source-tagged and auditable. No token, no speculation, no blockchain overhead, and no cash-out (shelved, not promised — see Section 4).
- **Encrypted chunks for seeding.** Seeders host encrypted pieces they cannot play; the buyer's license unlocks them. A DRM-free tier remains available for developers who choose it.
- **Async AI jobs first.** Image queues, upscaling, training shards, and other delay-tolerant work fit idle hardware. Real-time chat inference is a later, harder phase.

## 6. Platform architecture — five layers

### Layer 1: Store and library (the foundation)
- Catalog, search, discovery tuned to surface indies rather than bury them.
- Purchases, library, downloads, updates, cloud saves, achievements, friends, reviews.
- Developer portal: publishing, pricing, sales analytics, payout.
- Ownership stance: offline play, exportable saves/mods, clear labeling of DRM level per title (DRM-free / license-key / publisher DRM).

### Layer 2: Peer distribution
- Games are split into hashed, encrypted chunks, torrent-style (the BitTorrent protocol specification is free to use and many clients are open source; Blizzard previously distributed major titles and patches this way).
- A central tracker/coordinator introduces peers; a platform-run seed fleet guarantees availability for unpopular or new titles so downloads never depend purely on volunteers.
- Owners may seed games they own (and, with permission, encrypted chunks of games they don't) to earn bandwidth/storage credits.
- Updates are delta patches distributed the same way — launch-day patch storms become the network's best moment instead of its worst.

### Layer 3: Idle-resource pool
Members opt in per resource, with individual limits:
- **GPU:** job types allowed, max utilization, temperature cap, schedule (e.g. only 11pm–7am), pause instantly when a game launches.
- **CPU:** similar controls; suited to compiling, encoding, simulation shards.
- **Bandwidth:** upload cap in Mbps and GB/month, so nobody blows an ISP data cap.
- **Disk:** a quota folder for encrypted chunks; the member can see exactly what is stored and delete it anytime.
- **Electricity estimator:** shows estimated power cost of contributing vs. credits earned, using the member's local rate if they enter it. Nobody should "earn" credits that cost more in electricity than they are worth without knowing.

### Layer 4: Credit economy
- Earn: seeding bandwidth, storing chunks, GPU/CPU job completion, possibly relaying for NAT-blocked peers.
- Spend: games, DLC, in-platform services (e.g. Omnius Persona compute time).
- Earn rates float per resource and per demand: seeding a launch-week blockbuster pays more than seeding an obscure back-catalog title; GPU time pays more when job queues are long.
- Every credit is source-tagged in the ledger (how earned, verified by what receipt) from day one, for audit, anti-farming, and accounting. Credits stay internal only: no cash-out and no auction/trading between users (cash-out shelved, not promised).
- Anti-inflation rule: credits are only minted against verified value delivered (a real download served, a real job completed), never for mere availability alone beyond a small storage stipend.

### Layer 5: AI compute
- Job market where services submit work: image generation, video, voice, chat, upscaling, model training shards.
- First customer: Omnius Persona, whose Local/Remote engine switcher already anticipates a remote compute endpoint. The pool becomes that endpoint.
- Node operators choose content categories they will run (e.g. SFW-only) and job types; nothing runs on a member's machine outside their stated consent.
- Trust tiers: jobs are routed by sensitivity; prompts/results are encrypted in transit, and operators are told plainly that a determined operator could inspect work on their own hardware, so highly sensitive jobs go to vetted nodes or platform hardware.

## 7. How a download actually flows (the GTA 7 example)

1. Developer uploads the game; the platform splits it into encrypted, hashed chunks and seeds the first copies from its own fleet.
2. A buyer purchases; their client receives the chunk manifest and their personal decryption license.
3. The client downloads chunks from the fastest available peers — other owners seeding, storage contributors, and the platform fleet as backstop.
4. Each delivered chunk generates a signed receipt: downloader confirms hash-valid delivery from a specific seeder.
5. Receipts settle into credits for seeders at the current floating rate for that title.
6. The buyer may keep seeding after install, earning credits toward their next game.

## 8. How an AI job flows (the Omnius example)

1. An Omnius Persona user in Remote mode requests an image generation.
2. The job enters the pool queue with its requirements (VRAM, model, content category, deadline).
3. An opted-in member GPU that matches — idle, within its schedule and consent categories — accepts the job.
4. The result returns encrypted to the requester; completion is verified (output hash, spot-check re-runs on a sample of jobs).
5. The node operator earns credits; the requester pays in credits or money. The platform keeps a transparent service margin.

## 9. Economics — what contributions are actually worth

Rates must be grounded in costs the network genuinely avoids or value it genuinely sells, or the credit economy inflates and dies. Reference points gathered 2026-12-19:

- **Bandwidth:** CDN delivery costs roughly $0.01/GB at the cheap end to about $0.085/GB at major-cloud list prices. Seeding 20 GB therefore saves the network roughly $0.20–$1.70. Seeding is a nice steady trickle and a great launch-day shock absorber, but it will not by itself earn a AAA game quickly — and the UI must say so honestly.
- **GPU time:** An RTX 4090 host currently keeps about $0.33/hr while rented on Vast.ai, or about $0.18/hr per switched-on hour on Salad. Idle overnight contribution is where meaningful credit balances come from.
- **Storage:** Cheap per GB-month at cloud prices; paid mainly as a small stipend for keeping rare chunks available, since availability (not bytes moved) is the value.
- **CPU:** Valuable for specific job types (encoding, compiling, simulation), priced per completed job rather than per hour.

Design consequence: the floating earn rate for each resource is anchored to its real replacement cost, adjusted by scarcity (queue length, download demand, chunk rarity). Credits are minted only against verified value, so total credits issued can never outrun total value delivered. That single rule keeps the economy solvent at any scale.

## 10. Open-source-first stack (Chris's directive, 2026-12-19)

**Rule: where a mature open-source solution exists for a problem, we use it or build on it, rather than reinventing it or licensing a proprietary black box.** This is both philosophy (auditability is how we earn permission to borrow people's hardware) and strategy (development speed, community contribution, no vendor lock-in — the same trap we are building an exit from).

Candidate building blocks, to be license-verified and evaluated at build time:

| Problem | Open-source candidates |
|---|---|
| Peer-to-peer transfer | libtorrent (the engine inside many torrent clients); WebTorrent for browser delivery |
| Desktop client shell | Tauri (lightweight, Rust-based) or Electron |
| Game compatibility on Linux | Wine / Proton (Valve's own open work), Lutris-style installers |
| Database / cache | PostgreSQL; Valkey (the open Redis fork) |
| Object storage (platform seed fleet) | SeaweedFS or S3-compatible open storage (MinIO rejected in stack evaluation) |
| Identity / login | Omnius Maxivisor (planned identity core; Ory/Keycloak-class components, passkey-first, WebAuthn/OIDC) |
| Chat / community | Matrix protocol for federated chat; ActivityPub if social features federate |
| Image AI jobs | ComfyUI workflows (already proven in Omnius Persona) |
| Chat/LLM jobs | llama.cpp, vLLM |
| Voice | Whisper (speech-to-text), Kokoro / Chatterbox (text-to-speech) |
| Job scheduling | Open queue/scheduler frameworks rather than a bespoke system |
| Monitoring / transparency dashboards | Grafana + Prometheus |
| Modding / workshop | Git-based mod distribution with open manifest formats |

Known exceptions where open source may not fully solve it, to be handled honestly:
- **Payments:** card processing requires licensed processors (e.g. Stripe). The integration code is ours and open; the rails are regulated.
- **Anti-cheat for competitive multiplayer:** effective anti-cheat is partly adversarial secrecy; a fully open client makes cheating easier. Mitigation: server-authoritative design, statistical detection, and optional publisher anti-cheat per title, clearly labeled.
- **Publisher DRM:** some publishers will insist on their own. Labeled per title; never silently imposed platform-wide.
- **Age verification / tax / legal compliance:** regulated functions use compliant providers where required.

License hygiene: prefer permissive licenses (MIT/Apache/BSD) for anything embedded in the client, matching Omnius Persona's MIT choice; copyleft components (e.g. GPL) are run as separate services where needed so the whole platform's licensing stays clean and intentional.

## 11. Trust, safety, and anti-abuse

- **Credit farming:** two accounts seeding each other, fake job completion, Sybil accounts. Defenses: pay only for delivery to genuine buyers / verified jobs, signed receipts, hash verification, random re-run audits of AI jobs, per-hardware and per-network caps, reputation that builds over time, and earn-rate curves that make farming worth less than honest participation.
- **Malware:** chunks are hash-verified against the developer-signed manifest, so a seeder cannot alter game files. AI job payloads run sandboxed (containers/VM isolation) so a malicious job cannot touch the operator's machine, and a malicious operator cannot silently alter results without audit risk.
- **Content consent:** node operators choose categories (SFW-only by default). Generation/compute is 21+: jobs go only to proven-21+, explicitly opted-in operators in suitable jurisdictions, and requesting generation/compute likewise requires proven 21+. Illegal content is never routed, stored, or seeded; known-hash blocklists and reporting/quarantine follow the same pattern designed for Omnius character bundles.
- **Privacy:** seeders see encrypted chunks and peer IP addresses (inherent to peer-to-peer; disclosed plainly, with a platform-relay option for users who want to hide their IP at reduced earn rate). AI operators may be able to inspect jobs on their own hardware; sensitive jobs are tiered accordingly and users are told.
- **ISP and hardware respect:** hard caps on bandwidth, disk, temperature, and schedule; instant pause; the client must never make a member's own gaming or work worse. One bad experience kills opt-in forever.

## 12. Business model sketch

- **Developer cut:** materially below Steam's 30% (exact number is an open decision; peer distribution and credit-economy margins are what fund the difference).
- **Compute margin:** a transparent percentage on AI/compute jobs routed through the pool.
- **Credit sales:** users may buy credits with money as well as earn them; earned and bought credits are tagged separately in the ledger for audit and accounting. Neither kind has a cash-out: credits are internal only (cash-out shelved, not promised).
- **No ads, no data sale.** Consistent with the anti-predatory stance across Chris's projects. The platform earns from transactions and compute, not from surveilling members.

## 13. Build phases (design whole, build in slices)

- **Phase 0 — Design + spike (done 2026-12-19):** this document; name; credit model; stack evaluation; localhost spike proving chunk distribution, repair, delta updates, and the credit ledger.
- **Phase 1 — Client + library + peer distribution:** desktop client, account, catalog of a few friendly indie titles (or open-source games), torrent-style downloads with seeding and credit receipts. Proves the distribution + credit loop end to end.
- **Phase 2 — Store:** payments, developer portal, payouts, refunds, reviews, discovery. First real third-party developers.
- **Phase 3 — Idle-resource pool:** opt-in GPU/CPU jobs with sandboxing, scheduling, electricity estimator; Omnius Persona as first compute customer.
- **Phase 4 — AI services:** public job market for image/video/voice/chat (generation/compute 21+); trust tiers; content-category routing; internal credit earning/spending matures across the family.
- **Phase 5 — Scale and federation:** community-run seed fleets, regional relays, possibly federated stores. Cash-out feasibility may be re-explored later with legal counsel, but it is shelved, not promised, and no phase depends on it.

Each phase must be useful on its own. Phase 1 alone is already a working game launcher that pays seeders; nothing depends on Phase 5 existing.

## 14. Biggest risks, stated plainly

1. **Cold start:** a store needs games, games need players, the pool needs contributors. Mitigation: start with indies and open-source titles, Omnius Persona as anchor compute customer, credits as the hook no competitor offers.
2. **Publisher refusal:** AAA publishers may never come. The platform must be viable as the best home for indies and mid-size studios, with AAA as upside, not requirement.
3. **Credit economy abuse:** if farming pays better than honesty, the economy collapses. The verified-value minting rule and audits are existential, not optional.
4. **Trust incident:** one story of the client misusing someone's GPU or bandwidth ends opt-in. Open-source client, granular controls, and plain-English transparency are the mitigation.
5. **Legal surface:** payments, taxes on developer payouts, age ratings, regional law, and Terms/Privacy stating the age tiers and internal-credits-only / no-cash-out rules (money-transmission questions only if the shelved cash-out feasibility is ever re-explored — not promised). Phased approach keeps early scope small.
6. **Electricity math:** if contributing costs members more in power than credits are worth, participation quietly dies. The estimator and honest rates prevent building on a fiction.

## 15. Open questions for Chris

1. ~~Name and branding~~ — decided 2026-12-19: **Freeport by
   Omnius** (Appendix D). Earlier candidates (Titan, Hydra) are
   recorded there for history.
2. ~~Fixed redemption vs floating credit~~ — decided 2026-12-19:
   Model A, fixed redemption (100 credits = $1, never expiring) with
   floating earn rates (Appendix C).
Cross-project accounts decided (Chris, 2026-12-19): one account across Freeport, Persona, and Gather (now planned as the Maxivisor identity core), actively encouraged — the more people buy in across the platforms, the more they should be rewarded for it by any means necessary.

Developer cut decided (Chris, 2026-12-19; Appendix B): 10% small indie/open-source DRM-free, 15% standard DRM-free, DRM duration scale 20–30%, revenue-tier adders +0–10% (half for DRM-free), max 40%.

First catalog decided (Chris, 2026-12-19): both tracks at once — recruit indie developers and start with open-source games to build the initial player base, then work toward bigger titles as the platform grows. Target archetype named by Chris: big indie studios like Hello Games (~50–55 staff per public filings, No Man's Sky) — independent, ambitious, player-trusted. "Small indie" for the 10% rate defined by team size: under 100 employees (Chris, 2026-12-19 — gives even Hello Games room to grow), with revenue adders scaling contribution as titles succeed. When a studio crosses 100 employees, treatment depends on revenue earned by then (Chris, 2026-12-19): the more a studio is punching above its weight and earning its playerbase's respect, the more the platform should reward it — success should earn continued indie-rate treatment rather than punishment for growing. Mechanism (Chris, 2026-12-19): earned indie status — a studio that reaches $10M+ lifetime revenue while under 100 employees keeps the 10% base permanently, even after growing past 100.

---

*Change log: v1 created 2026-12-19 from Chris's vision (marketplace/distribution core; opt-in idle CPU/GPU/bandwidth/disk network; floating-rate internal credits; peer-seeded downloads; AI models on the pool), his clarifications (illustrative numbers are not targets; cash-out shelved, not promised), and his directives (design the whole platform first; open-source solutions wherever possible). Updated 2026-12-23 for Chris's rulings: no credit auction/trading or cash-out in the public design, and age tiers aligned (general store any age / 13+ account floor, non-generated adult material 18+, generation/compute 21+).*

## Appendix A: Age assurance and SFW-by-default content gating

Added 2026-12-19 at Chris's direction: he does not like how Steam handles mature content and wants to do it better.

### The rule

1. **Every account starts SFW-only.** Logged-out browsing is SFW-only too. The general store is for any age, with a 13+ account floor.
2. **Proving adulthood unlocks eligibility, not display.** A member who proves 18+ gains the *ability* to enable non-generated adult material (NSFW games/content that is not AI-generated). Generation/compute is a separate, higher tier: requesting or running generation/compute jobs requires proven 21+, and compute operators also give explicit category opt-in (tiered thresholds chosen by Chris, 2026-12-19; aligned 2026-12-23).
3. **Display requires a separate opt-in toggle** in account settings, off by default even for verified adults. Granular categories (e.g. nudity/sexual content, gore) can be toggled independently.
4. **Instant SFW switch.** A button/hotkey, as in Omnius Persona, immediately returns the whole interface to SFW and revokes NSFW media access server-side for that session. Re-enabling can require PIN/passkey, so a shared or family computer stays safe.

### Enforcement is server-side, not cosmetic

SFW mode is not a blur filter. For unverified or toggle-off accounts, the server does not send NSFW titles, thumbnails, descriptions, tags, reviews, screenshots, workshop items, or recommendations at all — in the store, search, library, community, chat, or API. Direct links to NSFW pages return the same neutral response as a nonexistent page. Developers must label content accurately; mislabeling is a publishing violation with escalating penalties, backed by user reports and classifier spot-checks.

### Multiple proof methods — member's choice

No single method fits everyone, so members choose how to prove adulthood. All methods produce the same result: a minimal age token on the account. In recommended order:

1. **Digital ID wallet / mobile driver's license** — state-signed credential in Apple/Google/Samsung Wallet returns only a signed `ageOver18`/`ageOver21` boolean via selective disclosure; no birth date or identity shared. Open standards (OpenID4VP, SD-JWT, ISO mdoc) keep our verifier open source. Coverage is still uneven (~21 states issuing as of late 2026), so this cannot be the only path.
2. **Facial age estimation** — selfie analyzed for age only (not identity), image deleted immediately, with a safety buffer above the threshold; near-threshold results fall back to another method. Liveness detection required.
3. **ID document + liveness via a specialist vendor** — the vendor checks the document and selfie match and returns only pass/fail. The platform never receives or stores the ID.

Transactional checks (credit card, banking, carrier) and self-declaration are **excluded entirely** (Chris, 2026-12-19): neither is strong enough to be worth building. A payment instrument proves access to money, not age; a checkbox proves nothing.

### Multiple confirmations where possible

Ideally, more than one of the three methods confirms the same account (Chris, 2026-12-19). The methods are independent — a state-signed credential, a face, and a document check fail in different ways — so agreement between two of them is far stronger than either alone. Design:

- **18+ non-generated adult toggle:** one strong method required; a second confirmation is encouraged and recorded as higher assurance on the token.
- **21+ generation/compute:** proven 21+ required; compute operators need two independent methods, since the operator's machine will process other people's jobs and the exposure is higher.
- **Step-up cases:** account recovery, disputed verification, or a near-threshold facial estimate triggers a second method rather than a hard rejection.
- Confirmations must agree on the threshold; a conflict (e.g. wallet says 18+, estimation says clearly under) routes to the document check as tiebreaker, never to a weaker method.

### What we store

Only: verified threshold met (18+/21+), method categories confirmed, and dates — plus a vendor reference hash where applicable for dispute handling. Never the ID image, selfie, birth date, or document number. A breach of our database therefore cannot link real identities to adult-content accounts. With one account spanning Omnius projects (Freeport, Persona, Gather, via Maxivisor), age tokens use pairwise identifiers so verification on one service does not publicly link identities across services.

### Open choices in this appendix

- ~~Threshold: 18+ vs 21+~~ — decided 2026-12-19, aligned 2026-12-23: tiered — general store any age with a 13+ account floor, 18+ for non-generated adult material, 21+ for generation/compute.
- Re-verification interval, if any (e.g. token expiry after account recovery or long inactivity).
- Regional variation: stricter jurisdictions may require specific methods; the method menu adapts by region rather than weakening the global default.

## Appendix B: DRM — options, tradeoffs, and a proposed stance

Added 2026-12-19 for Chris's decision; stance chosen the same day
(see "Chosen stance" below).

### First, separate four things often lumped together

1. **Distribution encryption** — game chunks are encrypted while seeding/downloading so seeders cannot play or alter them. This protects the network, not the publisher's sales, and ends when the buyer installs.
2. **DRM / anti-tamper** — technology that restricts a buyer's use of a game they paid for (activation checks, always-online requirements, Denuvo-style wrapping) to delay piracy.
3. **Anti-cheat** — protects multiplayer fairness, not sales. A separate question with separate tradeoffs (kernel-level access, privacy, Linux support).
4. **Online services** — multiplayer servers, cloud saves, matchmaking. Legitimately require accounts and connections; the question is whether single-player content is held hostage to them.

### What users need

- Play single-player offline, forever, without asking permission.
- Back up installers and reinstall years later, even if the store or publisher disappears (preservation).
- No performance cost, no kernel drivers, no privacy invasion from protection software.
- Modding, accessibility tools, and Linux/compatibility layers not treated as piracy.
- Library survives account disputes, delistings, and server shutdowns (the always-online shutdown problem: when servers close, purchased games become unplayable).
- Honest labeling before purchase: exactly what restrictions exist, in plain English.
- Ideally: lending, family sharing, transfer, or resale — the things physical ownership allowed.

### What developers/publishers need

- **Launch-window revenue protection.** Evidence (Volckmann, Entertainment Computing 2025): when Denuvo is cracked very early, piracy is associated with roughly a 20% total-revenue fall; when protection survives at least 12 weeks, the revenue loss is near zero, and there is little justification for keeping it beyond about three months given user dislike and technical side effects. DRM's real value is delay, not prevention.
- Protection against key fraud, chargeback abuse, and regional-price arbitrage.
- Entitlement control for DLC, expansions, and in-game purchases.
- Licensor requirements: music, sports, film, and other IP holders sometimes contractually demand protection.
- Multiplayer integrity (anti-cheat) and a reason for pirates to convert (updates, servers, community).
- Investor/publisher expectations: large publishers may simply refuse a store with no protection option, whatever the evidence says.

### The options

**A. DRM-free only (the GOG model).** Every game ships with offline installers the buyer keeps forever; client optional for single-player. Pros: maximum trust, preservation, brand clarity, matches Chris's ownership philosophy; GOG has operated this way since 2008. Cons: many AAA publishers will not come; launch piracy is immediate; catalog skews indie/classic.

**B. Developer choice with honest labels (Steam-like, but transparent).** Each title is labeled DRM-free / platform license check / publisher DRM / always-online, shown before purchase, filterable in search. Pros: broadest catalog. Cons: brand promise dilutes; users must check every title; worst actors set the experience.

**C. Platform DRM for everything.** Account-bound license check on every game. Pros: publishers comfortable, simple entitlement model. Cons: betrays the ownership pitch, creates the revocation/shutdown risks users hate, no differentiation from Steam.

**D. Launch-window protection with a mandatory sunset (proposed compromise).** Developers may protect a game for a limited launch period (e.g. up to 90 days, matching the evidence on when protection stops paying), after which a DRM-free build with offline installer is delivered to all buyers automatically. The sunset date is printed on the store page before purchase. Pros: developers get the revenue protection that actually matters; users get guaranteed eventual ownership; preservation is built in. Cons: some publishers will still refuse; requires contractual enforcement and escrow of the DRM-free build so a vanished developer cannot break the promise.

**E. Watermarking instead of restriction.** Each buyer's copy is invisibly fingerprinted; leaked copies trace back to the source account. No usage restriction at all. Pros: ownership intact, deterrence for casual sharing, works with peer seeding. Cons: does not stop organized piracy; fingerprint must survive tampering; false-accusation handling must be careful.

### Chosen stance (Chris, 2026-12-19, after reading): developer choice + honest labels + mandatory sunset + watermarking

Chris arrived at the sunset idea independently before reading Option D above — same page. The stance combines Options B, D, and E:

- **Developer choice with honest labeling** (Option B): developers choose their protection level; the platform's job is radical transparency about that choice.
- **Mandatory sunset** (Option D): any protection sunsets after a fixed interval X (length TBD; evidence suggests ~90 days is where protection stops paying), after which all buyers automatically receive the DRM-free build with offline installer. Sunset date printed on the store page before purchase; DRM-free build held in escrow from listing so a vanished developer cannot break the promise.
- **Watermarking** (Option E): every buyer's copy invisibly fingerprinted, deterring leaks without restricting use.
- **Floor rules:** no kernel-level DRM games listed at all; any game with single-player content must include an offline option to be listed — offline single-player is always possible and unrestricted.
- **Irrevocable licenses:** purchased game licenses are not revoked for any reason. (Fraud/chargeback handling at purchase time is an operations question; it does not become a library-revocation lever.)
- **Preservation commitment:** if the platform takes off, commit to supporting servers for sunsetted/old/expired/closed games as much as possible — a big unmet need in the gaming community. The idle-resource pool is the natural infrastructure for community preservation servers; developer agreements should include end-of-life server escrow/release terms from the start.

Every store page carries a plain-English label, shown before purchase and filterable in search:

- **DRM-Free** — offline installer you keep; no activation, no account check for single-player.
- **Platform License** — one-time activation tied to your account; offline play thereafter.
- **Publisher DRM** — third-party protection (named on the page, e.g. Denuvo), with its requirements stated.
- **Online-Only (multiplayer)** — the game itself is an online service; labeled with its end-of-life commitment. Always-online requirements for single-player content are not permitted (floor rule below).
- **Launch-Protected until [date]** — time-boxed protection with a mandatory public sunset to DRM-free; every protected title carries its sunset date.

Labels also state: install limits (if any), offline behavior, account requirements, anti-cheat type (separately from DRM), and end-of-life commitment for online-dependent games. Mislabeling restrictions is a publishing violation. Users can filter the store to DRM-free only, and their preference is remembered. Anti-cheat is governed separately and never used as a back door for sales DRM. Legal note: even DRM-free purchases are licenses in law, not copyright ownership; California's AB 2426 (2025) requires license disclosure for revocable digital goods but exempts goods with permanent offline access — honest labels keep every tier truthfully described.

Kernel-level *anti-cheat* remains a separate open decision from kernel-level DRM (banned). Still open within this stance: the sunset interval X, watermarking implementation and false-accusation process, and the scope/funding of the preservation-server commitment.

### Sunset length as a priced choice (Chris, 2026-12-19; exact numbers TBD)

Instead of a single fixed cap, the developer chooses their sunset length and pays for protection through revenue share, in two phases:

1. **During protection:** an escalating surcharge on top of the base platform cut, rising per 30-day block chosen (illustrative schedule on a hypothetical 15% base: DRM-free 12%, 30 days 17%, 60 days 20%, 90 days 24%, 6 months 30%, 12 months 40%+ hard cap — Chris may move these numbers).
2. **Penalty tail after sunset:** the surcharge continues for a tail equal in length to the protection period, even though the DRM has ended. Example: 12 months of protection → surcharge applies months 1–12 (protected) and months 13–24 (tail), dropping off only after year two.

All surcharge revenue above the base cut is ring-fenced for the preservation fund (sunsetted-game servers), publicly accounted — "protection pays for preservation." DRM-free titles earn a cut discount.

Chris's numbers (2026-12-19): **10% platform cut for small indie developers and open-source games with no DRM** — undercutting Epic (12%) and Steam (30%) to lower the burden on small titles and encourage more of them rather than profit from them. For DRM games, a duration scale where longer protection costs more (Chris confirmed the flipped direction 2026-12-19): 30 days: 20%, 60 days: 22%, 90 days: 25%, 6 months: 27%, 12 months: 30%. Plus revenue-tier adders that stack on top: +0% under $1M sold, +2% at $1–10M, +4% at $10–30M, +7% at $30–50M, +10% over $50M — a reverse-Steam structure where the biggest titles subsidize discovery for smaller ones. Maximum total cut 40% (12-month DRM + $50M+ tier). Revenue adders apply to DRM-free titles at half the standard amounts (Chris, 2026-12-19: +0% / +1% / +2% / +3% / +5% across the same tiers (3% rounded down from 3.5% for round numbers, Chris)) — a happy medium rewarding good-faith actors while big titles still subsidize discovery. Non-indie DRM-free titles pay a 15% base (Chris, 2026-12-19), so a $50M+ DRM-free title tops out at 20% versus 40% with 12-month DRM. Reference point: Steam takes 30% of net revenue on a game's first $10M, 25% from $10–50M, 20% above $50M (per title, marginal tiers, since 2018) — our base cut is still an open question, and the surcharge stacks on top of whatever base is chosen. The tail is based on the developer's original agreement, not protection actually used (Chris, 2026-12-19, reversing an initial yes to proportional shortening): removing DRM early does not shorten the tail. Rationale: a proportional tail lets developers game the system — keep protection through the profitable launch window, drop it when the surcharge starts to bite, and dodge the penalty. That is friendly to developers, not gamers; the platform's position is the reverse. Developers may still sunset early for their players' benefit, but they pay what they agreed to.

## Appendix C: Credit model (Model A chosen by Chris, 2026-12-19)

The question: what is a credit worth, and what floats? Three models:

- **A. Fixed redemption, floating earn (Muse's proposal).** 100 credits always = $1 of store value, forever. What floats is the earn rate: how many credits an hour of GPU time, a GB seeded, or a GB-month stored pays, set by supply/demand and anchored to real replacement cost. Saved credits never lose value; the market signal lives on the earning side.
- **B. Fully floating credit.** The credit's redemption value itself moves with supply/demand (token-like). Earn rates can be simple, but saved balances gain/lose purchasing power, inviting speculation, hoarding, and "my credits got devalued" anger; also edges toward securities/money-transmission regulation.
- **C. Dollar-denominated balance (Salad model).** No credits at all; earnings shown in USD, redeemable in a storefront. Simplest to understand, but a dollar balance reads as money owed, with tax/reporting consequences from day one, and loses the cross-platform reward-currency feel.

Competitor normals (checked 2026-12-19): Steam Points are loyalty cosmetics only (100 per $1 spent, cannot buy games or convert to wallet); Epic Rewards is 5% back as store credit (20% in Epic's own games), expiring after 25 months, no cash value; Salad pays idle-GPU contributors a USD-denominated balance redeemable for gift cards/PayPal/crypto, with floating per-GPU hourly rates. Nobody combines contribution-earning with a game store — that combination is the differentiator.

Design entailments whichever model: credits minted only against verified value delivered; source-tagged ledger (how each credit was earned) and verified-work receipts from day one for audit and accounting; anti-farming verification; credits never expire; no transfer, trading, or auction between users and no cash-out (cash-out shelved, not promised — Chris, 2026-12-23); caps; what credits can buy (games, DLC, Omnius compute, social perks — cross-project accounts decided 2026-12-19, buy-in rewarded); tax treatment once balances grow.

### Model A in detail (chosen by Chris, 2026-12-19; specifics as decided below)

- **Denomination:** 100 credits = $1 store value, permanently. A $60 game costs 6,000 credits or $60, or any mix.
- **Earn rates float per resource**, anchored to real replacement cost, shown on a public rate board, smoothed (no minute-to-minute whiplash), and locked at job start so nobody works a job whose pay changes mid-task. Illustrative anchors from Dec 2026 research: seeding 20 GB saves ~$0.20–$1.70 of CDN cost (20–170 credits); an RTX 4090 hour rented out grosses ~$0.33 to the host on existing marketplaces (~33 credits before platform margin). GPU time is where meaningful earnings live; bandwidth/storage are slow drip.
- **Scarcity pricing:** when demand for a resource exceeds supply (launch night seeding, GPU queue), its earn rate rises; when supply floods, it falls toward a floor. This recruits exactly the resource the network needs, when it needs it.
- **Minting rule:** credits are minted only against verified value delivered — bandwidth actually served to a real downloader, a compute job verified complete, storage proven held. No verified work, no credits. This is the anti-inflation and anti-farming backbone.
- **Backing/liability:** every outstanding credit is a $0.01 liability. When a user buys a game with credits, the developer is paid real money by the platform at the normal revenue share — so minted credits must be funded by value received (bandwidth cost saved, compute sold to Omnius/users, preservation surcharges, store margin). A reserve ratio and public outstanding-credit accounting keep the promise honest.
- **Spending:** games, DLC, Omnius compute, Gather perks — one balance across the family (cross-project account via Maxivisor). Partial credit + cash payment allowed.
- **Specifics decided by Chris (2026-12-19; credit-transfer ruling 2026-12-23):** credits never expire; no direct trading/gifting and no credit auction between users; no cash-out — credits are internal only (100 credits = $1 of store value), earned and spent inside Omnius. Cash-out feasibility may be re-explored later, but it is shelved, not promised, and no phase or gate depends on it. Buying credits with cash allowed but not pushed; earn-on-purchases only possibly as a loyalty reward for full cross-platform buy-in; caps exist normally but fall away when demand for resources is in excess. Extreme transparency: client dropdown/dashboard showing current demand, current earn prices per resource, and as-accurate-as-possible directional estimates (queue depth, utilization, rate history, forecast ranges).

### Credits stay internal (Chris, 2026-12-23)

There is no credit auction, no trading or gifting of credits between
users, and no cash-out. The earning/spending design above stands on
its own: contribute verified resources, earn internal credits at
transparent floating rates, and spend them on games, DLC, and Omnius
services at the fixed 100 credits = $1 store value; credits never
expire. Cash-out feasibility may be re-explored later with legal
counsel — shelved, not promised, and not part of the public design
or any build phase. The unified Omnius Terms/Privacy must state
this plainly: internal credits only, no cash-out.

## Appendix D: Naming — **Freeport by Omnius** (chosen by Chris, 2026-12-19)

Brief from Chris: step back from Dune names; consider the thing itself — resource sharing for the betterment of the community and AI, intentional steps to reinforce and preserve what we love.

Candidates by theme:
- **The commons:** Commons / Commonpool / The Commons — shared resource governed by its users; the political philosophy in one word.
- **Living networks:** Mycelium (underground fungal network sharing nutrients tree to tree — the exact architecture), Grove, Coral, Rootstock.
- **Preservation:** Seedvault (Svalbard; games preserved against corporate winter), Keeper / Keepers, Archive, Ember (kept alive by many hands), Hearth (the fire everyone tends and gathers around).
- **Stewardship of AI:** Steward, Shepherd, Gardener, Custodian — how we treat the machines.
- **Reciprocity:** Kula (the gift-exchange ring of the Trobriand Islands), Potlatch, Covenant, Guild.
- **Light/keeping watch:** Lighthouse, Beacon, Lantern.
- **Steam-adjacent:** Confluence (many streams joining), Reservoir (pooled resource, drawn and refilled), Dynamo.

Muse's shortlist: Mycelium, Seedvault, Hearth, Commons, Ember. Trademark/domain checks not yet run on any candidate.

**Freeport** (Chris's candidate, 2026-12-19, from EVE Online where he has played since 2007): a player-owned citadel opened to everyone, where owners take on defending the assets of anyone who docks — mutual faith and trust between owners and users. Maritime free ports likewise: open harbor, goods held safely, trade without the usual tolls. Caveat: freeport.gg launched Nov 2026 as a grey-market game currency/account marketplace, a direct category conflict for the bare name; compound/umbrella forms ("Omnius Freeport") may be needed.

**Decision (Chris, 2026-12-19):** the platform is **Freeport by Omnius** — until the rest of the world just calls it Freeport. Chris is unconcerned about freeport.gg (grey-market RMT sites live on borrowed time, in his assessment).

*Documentation audit 2026-12-23: Omnius Studio renamed to Persona throughout (renamed 2026-12-20), social project named Gather, cornerstones/family/Packet Protocol added, decided items (name, Model A credits, DRM stance) marked decided, Phase 0 spike status stated. Design substance unchanged.*
