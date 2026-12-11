# LANDSCAPE — P2P distribution & running of open-weight models

Agent X landscape sweep for the commission of 2026-12-11 ("a peer-to-peer option for open-weight models").
Every item dated from its original source (paper v1 / proceedings / repo creation / launch record), verified 2026-12-11.
No X leg (standing rule). GitHub facts via the API helper route.

---

## 0. The headline

The peer-to-peer model-distribution space is **not empty — it filled in during autumn 2026**, and it is still filling:
Pirate Face launched 2026-09-20, PodTorrent demoed 2026-10-21 and is in open alpha, HuggingSocial is
building an MVP, and Uncentral's repo was created **2026-12-10 — yesterday**. Any design that is "torrents
for weights + a catalog" is already a re-composition. The unoccupied ground is narrower and more specific:
**nobody treats a quantized derivative as an artifact that must prove its manufacture before a network will
list or serve it** — even though an October 2026 audit measured the Independent Verifiability Rate of the
live GGUF ecosystem at **0/198**. That gap, not "P2P for models," is the design space. Details below.

---

## 1. The reference: Napster and why it died

**Napster** — launched June 1999 (Shawn Fanning, Sean Parker). Architecture: clients held the files; a
**central server held the index** of who had what; transfers were peer-to-peer. The files never sat on
Napster's servers — the index did, and the index was enough.

**A&M Records, Inc. v. Napster, Inc., 239 F.3d 1004 (9th Cir., decided Feb 12, 2001)** — Napster held liable
for **contributory** infringement (it *knew* of infringing material and materially contributed — the index
was the contribution) and **vicarious** infringement (it profited while having the *right and ability to
control* — it could block users and police the index, and didn't). Injunction March 5, 2001; Napster shut
down its network **July 11, 2001**; Chapter 11 bankruptcy **June 3, 2002**.

*Got right:* the UX. One search box over everyone's hard drives was a phase change — discovery, not
transfer, was the product. *Got wrong (fatally):* the discovery layer was a single legal person with
knowledge + control + a kill switch. **Design input, stated plainly: in this lineage, whoever runs the
index is the defendant.** Every architecture decision in MAP.md is downstream of that sentence.

**BitTorrent** (Bram Cohen; protocol 2001; "Incentives Build Robustness in BitTorrent," May 22, 2003) —
solved the transfer half and refused the discovery half (a .torrent file names content; finding it is
someone else's problem). Tit-for-tat choking made upload reciprocity the allocation rule. Piatek et al.
(2007, "Do incentives build robustness in BitTorrent?", IPTPS) showed the mechanism is **not robust to
strategic clients** (BitTyrant gained a median ~70%) — reciprocity is a good default, not a proof.
**BitTorrent v2 / BEP 52** (spec drafted 2008; shipped in libtorrent 2.0, Sept 7, 2020): SHA-256, a
**per-file Merkle tree over 16 KiB blocks** — identical files have identical roots across torrents, a bad
block is attributable to the peer that sent it, and metadata shrinks to a root hash. BEP 5 (Mainline DHT),
BEP 9 (magnet/metadata exchange), BEP 19 (HTTP web-seeds) complete the modern stack: trackerless,
magnet-first, origin-boostrapped.

## 2. The incumbent: Hugging Face Hub and the local-run stack

**Hugging Face Hub** — the centralized incumbent: one company's index, storage (Xet/LFS), gating, and
takedown surface. Its strength is exactly Napster's strength (the directory); its risk is exactly
Napster's risk (one throat). Two dated stress facts: (a) **Feb 27, 2024** — JFrog disclosed ~100 malicious
models on the Hub, several with working pickle reverse-shell payloads; the platform's model is
scan-and-flag, not verify-before-list, and malicious uploads recurred in 2025–2026 disclosures.
(b) **The LLaMA leak** — Meta gated LLaMA to approved researchers Feb 24, 2023; a torrent of the full
weights was posted to 4chan **Mar 3, 2023**; DMCA takedowns (from Mar 6, 2023) removed mirrors but could
not restore the gate. *Lesson: for weights, distribution is irreversible; gating is a policy, not a
property of the network.* The torrent ecosystem bootstrapped the entire open-weight era in a week — proof
of demand for exactly the network Darell is describing, in its rawest form.

**llama.cpp** (created 2023-03-10, ten days after the leak; 138,782 stars at check) and **GGUF**
(introduced **Aug 21, 2023**, PR #2398; spec via ggml PR #302) — the run layer and the tier format.
GGUF's key-value metadata made one file self-describing; "tens of thousands of GGUF checkpoints" now sit
on the Hub. **Ollama** (first release **July 8, 2023**) — the Napster-UX proof for local run: one command,
pull-and-chat; ~10M developers by its founders' 2026 account. The run half of Darell's commission is
*already a solved, crowded layer* (Ollama, LM Studio, llama.cpp server, exo). A new network should hand
off to it, not rebuild it.

**The quantization ecosystem's trust model — the soft underbelly.** Community GGUF quants (the TheBloke →
bartowski lineage, thousands of repos) are distributed on **uploader reputation alone**. GGUF's standard
metadata has **no key for the source checksum, the llama.cpp version, or the quantize command** (ggufkit's
documentation, 2026) — a quant does not say what it was made from or how. Two 2025–2026 results make this
an attack surface, not a hygiene issue:

- **"Mind the Gap" (Egashira et al., ICML 2025)** — weights can be tuned to behave well at full precision
  and badly **only after GGUF quantization**: the quant is where the payload hides.
- **"What You Sign Is Not What You Run: The Verifiability Gap in Quantized LLM Supply Chains"** (Liu &
  Tsai, arXiv:2610.19498, preprint Oct 2026) — model signing authenticates the full-precision weights users
  *don't* run; the quantized artifact they *do* run is under-determined by anything publishers record.
  Measured **IVR = 0/198** across the 200 most-downloaded HF GGUF repos under a recorded-inputs protocol —
  and showed the artifacts are *not* irreproducible: with two coordinates cards omit (the build's
  **fp-contraction setting** and, for hybrid models, the **per-tensor quant recipe**), 7/8 sampled
  target–quant files re-derive **bit-for-bit** on x86 (5/8 on arm64); the calibration **imatrix must be
  shipped and hash-bound** (recomputing it did not match). Also: benign FP non-determinism separates from
  random nibble-flip tampering, but **targeted embedding edits evade the statistical check** — the paper's
  protocol therefore rests on exact re-derivation.

## 3. Cooperative inference: Petals, hivemind, exo

**Learning@home / hivemind** — Ryabinin & Gusev, "Towards Crowdsourced Training of Large Neural Networks
using Decentralized Mixture-of-Experts," arXiv:2002.04013 (v1 Feb 10, 2020), NeurIPS 2020. Kademlia-DHT
bookkeeping over unreliable volunteers. Repo created 2020-02-27; 2,557 stars; still pushed (Jan 2026).
*Got right:* DHT-as-registry for who holds what — the discovery pattern Petals inherited. *Got wrong (for
our purposes):* it's a training/inference library, not a distribution network; no artifact integrity story
beyond the DHT.

**Petals** — Borzunov et al., "Petals: Collaborative Inference and Fine-tuning of Large Models,"
arXiv:2209.01188 (v1 Sep 2, 2022); ACL 2023 System Demonstrations. Volunteers each host a slice of
BLOOM-176B's transformer blocks; clients chain inference across them at ~1 step/s. Repo created
2022-06-12, 10,750 stars — **last push 2024-09-07: dormant over two years.** *Got right:* proved WAN
volunteer inference is *possible* with fault tolerance (partial restarts, activation caching). *Got wrong /
the field's verdict:* ~1 tok/s-class interactivity, churn, and a swarm that wound down. The most honest
data point in this landscape: **the pure-mesh "run it together" swarm was built, published, and did not
sustain.** Any candidate that re-proposes it carries that burden of proof.

**exo** (exo-explore/exo, created 2024-06-24; 48,769 stars; active) — p2p cluster inference across *your
own* devices on a LAN: automatic discovery, topology-aware layer splitting, ring/tensor parallelism, RDMA
over Thunderbolt 5. *Got right:* the LAN case, decisively — but it is deliberately not a WAN/public
network and has no distribution or trust layer (models come from HF). It is the run-layer partner a
distribution network should target, not a competitor.

## 4. The autumn-2026 swarm wave (the collision field)

**Pirate Face** (launched **Sept 20, 2026**) — mirrors permissively-licensed (MIT/Apache-2.0, one named
exception) HF models as magnet links; each torrent carries the HF file as a **BEP-19 web-seed** so it
completes with zero peers, and every file checks against the official HF **SHA-256**. "Rescued" status
when HF is gone and the swarm carries the model. *Got right:* bootstrap (web-seed solves cold start),
license discipline (permissive-only catalog), hash verification of originals. *Got wrong / leaves open:*
it mirrors **original files only** — no quantized derivatives, no tiering, no derivation provenance; the
catalog/index is still one website's; its own FAQ concedes the open question — a successful download from
HF doesn't prove the swarm can carry the model when HF disappears.

**PodTorrent** (Adam Place; demoed AI Tinkerers Hong Kong, **Oct 21, 2026**; open alpha/testnet at check)
— began as "BitTorrent for AI": swarm distribution verified against a **signed manifest**, pooled compute
(layer-split "pods"; measured Qwen3-30B-A3B-4bit across two consumer machines at 35 tok/s), reciprocity
ledger, optional x402 payments. It has since grown a **central gateway** (keys, pricing, routing) and an
inference marketplace with Ed25519 request receipts and "verified nodes" checked against reference outputs.
*Got right:* signed manifests, receipts, the honest admission on its own site that receipts prove token
counts matched, "not… that the node ran the model it claims." *Got wrong / leaves open:* the gateway is a
Napster-shaped centre for the run layer; distribution is of originals; **no quant provenance** — a node
serving a poisoned quant at a good price is inside its trust model.

**HuggingSocial** (HN-announced, MVP in build at check; motivating claim on its site that Nvidia agreed to
acquire Hugging Face in Aug 2026 — **their claim, unverified here**) — the most Napster-sceptical design of
the wave: no company, no central server; anyone runs a **hub** — a mutable, key-controlled record gossiped
over a pubsub network; listings are **signed by the publisher** and carry per-file checksums + multiple
locators (torrent, IPFS, HF URL); a local node speaks the HF API via HF_ENDPOINT. *Got right:* the index
question — federation by key-owned hubs is the strongest anti-Napster answer in the field. *Got wrong /
leaves open:* trust = publisher's key (provenance of *publication*, not of *manufacture*); no quant tiers,
no derivation chain, no verification economy; MVP-stage.

**Uncentral** (wrong-nebula/uncentral, repo created **2026-12-10**) — anonymous-first seeding/fetching:
detects models already cached by HF/Ollama/LM Studio/MLX clients, verifies official SHA-256 **and BEP-52
Merkle digests**, publishes/discovers listings over **Nostr (NIP-94)**, transfers over Pirate
Face-compatible hybrid v1/v2 swarms with HF web-seeds and IPFS fallback, gates auto-seeding by SPDX
license class (restricted models manual-only), points leaderboard. *Got right:* the pragmatic insight that
the swarm's initial inventory is already sitting in users' local caches; license-class routing exists here
in primitive form. *Got wrong / leaves open:* verification is of originals' hashes; derivatives and their
manufacture are out of scope; one day old — no operating evidence yet.

**TorrentCDN / TCDN-AI** (live site at check) — coordinator + worker + seeder-swarm architecture for paid
inference: workers fetch missing weights shard-by-shard from peers, each shard checked against a signed
manifest, bad-shard senders banned per-fetch, HTTPS origin fallback. Included because it independently
converged on "signed manifest + swarm + receipts" — the pattern is becoming the genre default. Its
coordinator owns identity, pricing, placement, settlement: a centre, by design.

## 5. The supply-chain port: in-toto, SLSA, Sigstore — and Darell's trust registry

**in-toto** — Torres-Arias et al., "in-toto: Providing farm-to-table guarantees for bits and bytes,"
**USENIX Security 2019**. The supply chain as a DAG of steps; each step performed by an authorized
*functionary* who signs **link metadata** (inputs consumed, outputs produced); a signed *layout* states
who may do what; clients verify the whole chain. **SLSA** (Google, 2021) standardized build provenance on
top; **Sigstore** (2021) made signing keyless and logged. **Reproducible builds** are the enforcement
muscle: Debian bookworm/amd64 rebuilds >96% of packages bit-identically, turning "trust the publisher"
into "re-run the build and compare."

**ggufpacker / ggufkit** (PyPI, Oct 2026 lineage) — the port already exists at tool scale: `attest`
rebuilds a quant from its source and writes a ~2 KB derivation proof (the 770 MB quant is never sent);
`verify-attestation` re-derives on the verifier's machine and refuses on mismatch; cross-machine proofs
demonstrated on public CI, contingent on the determinism fix proposed in **llama.cpp PR #25353**. ggufkit
adds tensor-level fingerprints (content identity that survives legitimate metadata edits) and names which
tensor a tamper lives in. *What neither does:* run a network. No index carries their attestations, no
swarm requires them, no tiering system consumes them. **The primitive is published; the system is not.**

**Darell's mcp-trust-registry** (Insider77Circle/mcp-trust-registry, live Oct 2026, spec-stage) — the
candidate port: registry entries bound to a **schema hash + source commit + certification chain**, with
signed publishes and a verify tool. Transfer evaluation is in MAP.md §5; summary here: **the data model
transfers; the trust root does not.** A curated registry presumes a curator. In a trustless swarm the
certification chain survives only if its root is moved from "the registry vouches" to "anyone can
re-derive" — i.e., the registry's chain becomes the *record format* for in-toto links whose final link is
a reproduction, not an endorsement.

## 6. License terrain (design-shaping, not decoration)

- **Apache-2.0 / MIT models** (much of Qwen, Mistral's Apache releases, OLMo, gpt-oss under Apache-2.0):
  redistribution is licensed — a swarm may carry them, full stop. Pirate Face and Uncentral both restrict
  auto-distribution to this class.
- **Llama Community License** (Llama 3.1, Jul 23, 2024; Llama 4 license Apr 5, 2025): redistribution is
  granted *with conditions* — Acceptable Use Policy flow-down, "Built with Llama" attribution, and the
  **700M monthly-active-user** clause requiring a separate Meta license; **not OSI-approved** (OSAID v1.0,
  Oct 2024, excludes it). A public index that knowingly lists Llama weights is facilitating distribution
  under a conditional license — manageable with license-class routing and attribution carriage, but it is
  the closest analogue to Napster's "the index knew" problem in this design space.
- **Gated/restricted models**: the Mar 2023 LLaMA leak is the standing proof that a swarm cannot un-leak;
  a network that lists gated weights against their license inherits the Napster fact pattern almost
  verbatim. Exclusion by default is the only defensible posture (see MAP.md, Fork F1).

---

## 7. Addendum (2026-12-11, second leg) — the currently-promoted wave

Darell flagged at 11:21 ET that P2P model networks are being actively promoted on X this week. This leg
swept their public footprint (project sites, GitHub, HN, Product Hunt, launch coverage) and date-verified
each from its original source. **X itself was not read** (standing rule) — see §7.3 for what that leaves
unmeasured. The wave is real and it is *this week*: two of the projects below are less than 48 hours old.

### 7.1 New verified entrants

**OpenFace** (openface.co; repo openface-ai/openface created **2026-12-10**, launched publicly
**2026-12-11** — HN front page and launch coverage the same day; 55 GitHub stars within its first day) —
MIT-licensed "permanent archive": BitTorrent v2 swarms + BEP-19 web-seeds + HF_ENDPOINT mirrors; zero
central binary hosting (the catalog is kilobyte-scale manifests, mirrorable on a ~$25–35/mo VPS, Tor
supported); volunteer seeders run a Docker image with a storage budget and **automatically replicate the
least-copied models**. Its integrity layer is a **Witness system**: volunteer nodes stream-hash public
model files and sign **Ed25519 witness manifests** attesting the bytes match upstream SHA-256 digests.
*Read carefully:* a witness attests **custody** (these bytes, at this URL, hash to this) — not
**manufacture** (this quant was derived from that source by this recipe). No tiers, no derivation graphs.
It is Pirate Face's design, hardened and launched *today*, and it is the closest approach to NAPKIN's
territory from the distribution side: witnesses are one conceptual step — sign the derivation, not the
download — from the seam C1 occupies. The step has not been taken.

**TensorSwarm** (dcherrera/tensorswarm, created **2026-12-10**; AGPL-3.0; alpha) — P2P weight sharing
with no central server: files identified by the publisher's own posted SHA-256, BEP-52 piece verification,
Mainline DHT + LSD + PEX discovery, web seeds, and **publisher-signed release records** (Ed25519 +
ML-DSA-65 dual signature required) resolving names to a publisher's newest release; manifests show the
license before download. Again: signing attests the *publisher's release*, not a derivative's manufacture.
No tiering system.

**Mesh LLM** (n0 / iroh team demo, covered **2026-12-05**) — model sharded across peers over iroh's
QUIC transport with NAT hole-punching, tokens streamed peer-to-peer, no central coordinator; framed by its
coverage as "essentially Petals with the networking problem finally solved," with the same coverage
conceding residential-link latency still hurts token generation and peer trust is unsolved. This is the
first new *mechanism* claim against PODSWARM's falsification record: a transport-layer fix, not a
latency proof at 70B scale. Watch item for C3's re-entry condition — not a satisfaction of it.

**Latent0** (Product Hunt, published **2026-12-02**) — distributed *private* inference: prompts
Shamir-secret-shared across 4 workers (t=2, n=4), worker math checked with **Freivalds checks + signed
receipts**, client never downloads weights; AGPL-3.0; maker's own listing states the public network still
needs its "first truly independent quorum" (~12 nodes for ≤7B models). Notable here because it attacks
inference *verification* cryptographically — the run-side cousin of RE-DERIVE's manufacture verification —
at demo scale, honestly labelled.

**DMSL peer-to-peer LLM service** (University of Cyprus Data Management Systems Lab; announced via its
own post **2026-12-10**) — an academic P2P LLM service with a live endpoint. One line: the pattern is
attracting university labs, not just startups.

**Koinos AI / KAI** (Product Hunt listing, beta) — local AI client + decentralized network: run models
locally free, share compatible compute to **earn KOIN**, network usage via paid credits; maker-stated
official release target **Jan 1, 2027**. Existence and stated design verified from the maker's own
listing; traction unmeasured (§7.3).

**Bittensor** (founded 2019; mainnet Jan 2021; current Finney network since Mar 20, 2023; dTAO upgrade
Feb 2025; **128–129 subnets** as of Oct 2026; first TAO halving Dec 2025) — the token-incentive
incumbent, included because the X promotion economy runs through it: subnets pay miners/validators in
TAO/alpha emissions for scored work, including live inference subnets (Chutes SN64, serverless inference;
Kitani SN132, gateway-routed paid inference with token-spread spot checks and Ed25519-signed epoch
results). The sobering datum for Fork F4: rewards are emissions-funded, and one analyst estimate put
identifiable external revenue across the whole network at roughly **$3–15M/year** — five years in, the
token buys participation, not yet demand.

### 7.2 The cluster call — where the promoted wave is actually betting

The promoted projects cluster into three camps, and the clustering is the strategically important output
of this leg:

- **Cluster A — torrent distribution / permanence** (Pirate Face, OpenFace, TensorSwarm, Uncentral,
  HuggingSocial): the crowded, fast-moving camp — four launches in under twelve weeks, two in the last
  48 hours. Their shared bets: Fork **F1** toward mirrorable catalogs and federated/key-owned indexes
  (nobody is rebuilding Napster's single index — the legal lesson has been fully absorbed by the field),
  Fork **F7** toward web-seed bootstrap + cache harvesting, Fork **F4** toward altruism/points (no money).
  Their shared blind spot: **all of them verify originals; none of them verifies a derivative.**
- **Cluster B — swarm inference** (Mesh LLM, Latent0, DMSL, PodTorrent's pods): betting that a new
  transport (iroh) or new cryptography (secret-sharing + Freivalds) reopens the question Petals closed.
  All demos or quorum-seeking; none has produced the interactive-rate, churn-surviving, large-model proof.
- **Cluster C — token-incentivized** (Bittensor and its subnets, Koinos): betting on Fork **F4(d)** —
  emissions as the seeding incentive. It demonstrably buys nodes; whether it buys a *distribution
  network for weights* (as opposed to scored inference work) is unproven even there — Bittensor subnets
  serve models, they do not swarm them.

**Bearing on the map:** the promoted wave is racing for the distribution land-grab and spending nothing
on manufacture provenance. Two honest readings: (1) the market is signalling it does not care about quant
provenance — NAPKIN's core risk, now with launch-cadence evidence behind it; (2) the land-grab is exactly
what makes the trust layer the remaining unclaimed position — every Cluster A network will face the
poisoned-quant question (LANDSCAPE §2, the ICML 2025 result) with hash-of-original tooling that cannot
answer it. The map's Fork F4 also gains a data point: the no-token camp (Cluster A) is winning the
*attention* race this week against the token camp's five-year head start — weak evidence for NAPKIN's
no-token base case, recorded as weak.

### 7.3 UNMEASURED leads — named, not guessed

Per the leg's instructions, what could not be verified from a primary source is labelled, not omitted:

- **The X conversation itself** — volume, velocity, and which projects are actually being promoted
  hardest on X are **UNMEASURED**: X cannot be read from this environment (standing rule). Darell's
  report that the topic is "hot on X right now" is recorded as his observation; everything in §7.1 was
  verified from web/GitHub/HN/Product Hunt sources independent of X.
- **"Mesh-LLM" (HN, Dec 9, 2026)** — a GitHub-org project of the same name as the iroh Mesh LLM surfaced
  on HN two days ago with thin public detail (secondary coverage only, no benchmarks or license terms in
  the source). Whether it is the same project as n0's demo, a fork, or a namesake is **UNMEASURED** — if
  X promotion refers to "Mesh LLM," which entity it means could not be resolved from primary sources.
- **HuggingSocial's motivating claim** — that Nvidia agreed to acquire Hugging Face in August 2026
  appears only on the project's own site; no primary confirmation was found in either sweep. **UNMEASURED
  claim** — it is doing rhetorical work for several projects' "permanence" pitch and should not be
  repeated as fact.
- **Koinos AI traction** — beta size, network usage, and whether KOIN credits circulate at all are
  **UNMEASURED** (maker's listing only).
- **OpenFace swarm depth** — launch-day claims (mirror counts, seeder numbers) come from the project and
  its launch coverage; independent swarm measurement is **UNMEASURED** (55 GitHub stars in day one is the
  hardest number available).

### Sources (originals, as verified 2026-12-11)
Napster: A&M Records v. Napster, 239 F.3d 1004 (9th Cir. 2001); Napster service/bankruptcy record.
BitTorrent: Cohen, "Incentives Build Robustness in BitTorrent" (May 22, 2003); Piatek et al. (IPTPS
2007); BEP 52 / libtorrent 2.0 announcement (Sept 7, 2020). Hivemind: arXiv:2002.04013, NeurIPS 2020.
Petals: arXiv:2209.01188; ACL 2023 demo; GitHub repo metadata. exo: GitHub repo metadata (created
2024-06-24). GGUF: llama.cpp PR #2398 (merged Aug 21, 2023). Ollama: v0.0.1 release (July 8, 2023).
LLaMA leak: Meta gated release Feb 24, 2023; torrent Mar 3, 2023 (The Verge / DeepLearning.AI The Batch,
Mar 15, 2023). JFrog malicious-models disclosure (Feb 27, 2024). Egashira et al., ICML 2025. Liu & Tsai,
arXiv:2610.19498 (Oct 2026). ggufpacker/ggufkit, PyPI (2026). Pirate Face launch record (Sept 20, 2026) +
site FAQ. PodTorrent: AI Tinkerers HK talk (Oct 21, 2026), podtorrent.com, docs.podtorrent.com.
HuggingSocial: project site via HN listing. Uncentral: GitHub repo (created 2026-12-10). TorrentCDN:
torrentcdn.store architecture page. in-toto: USENIX Security 2019 proceedings. Llama licenses: Meta
Llama 3.1 Community License (Jul 23, 2024), Llama 4 Community License (Apr 5, 2025); OSI OSAID v1.0
(Oct 2024).
