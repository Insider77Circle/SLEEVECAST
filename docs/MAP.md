# MAP — architecture of a peer-to-peer model network

Status: design map only (commission 2026-12-11, "map this out first"). Nothing here is built.
The map is written against the landscape in LANDSCAPE.md; candidate compositions are in CANDIDATES.md.

## 1. What the commission actually commits the design to

Darell's words: *"a peer to peer system network that can download and run open source models for those who
have the hardware and quantized models for everyone else — a peer-to-peer option."*

Parsed against the landscape, that sentence contains three separable systems:

1. **Discovery** — Napster's actual product: one search over everyone's inventory. (The hard part,
   legally and technically.)
2. **Distribution** — moving 5–400 GB artifacts peer-to-peer. (Solved: BitTorrent v2; adopt, don't invent.)
3. **Run** — executing the artifact. "For those who have the hardware" (full precision / high quant,
   locally) "and quantized models for everyone else" (tiered GGUF, locally). The sentence reads as
   **local run after download**, with the *network's* job being to deliver the right tier. The stronger
   reading — the network itself runs models cooperatively (Petals-style) — is a different product with a
   published failure record (LANDSCAPE §3) and a live occupant (PodTorrent). **This map takes the local-run
   reading as the base case and treats cooperative WAN run as Fork F5, defaulted OFF.** That is the single
   most consequential interpretation in the map and it is Darell's to confirm (VERDICT.md, Q1).

## 2. Components

| # | Component | Job | Precedent / substrate |
|---|-----------|-----|------------------------|
| C1 | **Client** | Search, hardware probe, tier selection, download, verify, hand off to a local runtime; seed what it holds | Napster UX; Ollama one-command pattern; Uncentral's cache-detection trick (the client's existing HF/Ollama/LM Studio caches are day-zero inventory) |
| C2 | **Hub (index node)** | Holds signed listings; answers search; anyone may run one; hubs gossip listings to each other | Napster's index, federated (HuggingSocial's key-owned hubs); Nostr relay pattern (Uncentral, NIP-94) |
| C3 | **Listing** | The unit of the index: **a derivation graph, not a file** (see §4) | in-toto link metadata in a Statement envelope |
| C4 | **Swarm** | Per-artifact BitTorrent v2 hybrid swarm; Mainline DHT for peer discovery; HF file as BEP-19 web-seed bootstrap | libtorrent 2.x; Pirate Face's web-seed pattern |
| C5 | **Verifier peer** | Re-derives quant tiers from source + recipe; publishes signed receipts that gossip like listings | ggufpacker verify-attestation; BOINC quorum pattern |
| C6 | **Tier engine** | Maps (hardware probe × trust policy × model) → the specific artifact to fetch | GGUF tier taxonomy; Ollama/LM Studio hardware heuristics |
| C7 | **Runtime hand-off** | Local execution: llama.cpp / Ollama / LM Studio locally; exo for the user's own LAN cluster | Solved layer — integrate, never rebuild |

## 3. Flows

**Publish.** Author (or any peer holding the source) publishes a *source listing*: source checkpoint hash
(safetensors), license class (unknown = not listable), publisher key. A quantizer publishes a *derivation listing* hanging off it:
{source hash → convert step (tool, commit) → quant step (tool, commit, fp_contraction flag, per-tensor
recipe, imatrix hash) → artifact (BEP-52 Merkle root, size, tier label)} + the quantizer's signature, and
optionally a self-attestation that they re-derived it clean. Hubs accept the listing into the graph.
Nothing about publication is permissioned; *visibility* is earned in the Verify flow.

**Index / discover.** Client queries its configured hubs (default set + user-added) for a model name;
hubs return the derivation graph: source node, all known tiers, each tier annotated with (a) swarm health,
(b) attestation status — *publisher-attested*, *independently re-derived (k receipts, key/hardware
diversity)*, or *unattested* — and (c) license class. DHT fallback carries infohash→peers if every hub is
unreachable: discovery degrades, data never does.

**Swarm.** Client joins the chosen artifact's v2 swarm (magnet from the listing), bootstrapped by the HF
web-seed when one exists. Piece verification is BEP-52-native (16 KiB block attribution). On completion the
client holds bytes whose Merkle root matches the listing — integrity of *transfer* is total and free.

**Verify.** Two distinct checks, never conflated:
- *Transfer integrity* (automatic): downloaded bytes == listing's Merkle root. Proves you got the artifact
  the listing names.
- *Manufacture integrity* (the new part): the artifact is what its derivation claims. Checked by
  re-derivation — a verifier peer (or the client itself, for small models) re-runs the recipe from the
  pinned source and compares bytes. Receipts gossip back to hubs and annotate the listing. A tier with zero
  receipts and no publisher attestation is listed but **labelled**, and the tier engine won't select it
  under a strict trust policy.

**Run.** Client hands the verified artifact to the local runtime (C7). If the user's hardware grows (or
they join their own devices via exo), the tier engine re-selects upward on the same listing — the graph,
not the file, is the durable object.

## 4. The tiering design

A *tier* = (parameter class) × (quant scheme) × (context/precision options), realized as a GGUF artifact.
The design rules that matter:

1. **Tiers are derivations, not uploads.** A tier exists in the index only as a node in a derivation graph
   rooted at a source checkpoint. An orphaned GGUF with no recipe is, at best, an *unattested* leaf.
2. **The recipe is data, not documentation.** Source hash, converter + quantizer commits, fp_contraction
   setting, per-tensor recipe, imatrix hash — the exact coordinate set Liu & Tsai (arXiv:2610.19498)
   proved necessary; the ecosystem records none of it today (IVR 0/198), so the network must require it at
   the listing boundary. This is the map's central bet: **make the coordinates an admission requirement
   and the verifiability gap closes by construction.**
3. **Tier selection is (hardware × policy).** The probe reads VRAM/RAM/bandwidth and the runtime target;
   the policy reads the user's trust floor. The engine picks the highest tier satisfying both, and says
   why ("Q5_K_M, re-derived ×3, fits 16 GB"). Downgrading past an unattested tier requires an explicit
   user override — silence is not consent to run unverified weights.
4. **Who quantizes?** Anyone — that's the point of the graph. The *first* quantizer of a tier publishes
   the recipe; every later verifier strengthens it. Reputation attaches to keys that accumulate
   confirmed derivations, which is the only reputation in the system (see §5).

## 5. Does the mcp-trust-registry port transfer? — evaluated piece by piece

Darell's trust registry binds entries to **schema hash + source commit + a certification chain**, with
signed publishes and a verify tool. Ported to weights:

| Registry element | Weight-world analogue | Transfers? |
|---|---|---|
| Schema hash (the tool's interface, hashed) | Artifact hash — for originals, the file's SHA-256 / BEP-52 root | **Yes, trivially** — and BitTorrent v2 already does it better (per-file Merkle, block attribution) |
| Source commit (the code state that produced the entry) | Source checkpoint hash **+ converter/quantizer commits + environment coordinates** (fp_contraction, recipe, imatrix hash) | **Yes — and this is the valuable transfer.** It is precisely the coordinate set the IVR audit found missing everywhere |
| Certification chain (curated vouching by the registry) | Chain of in-toto links across the transform DAG, terminating in **independent re-derivation receipts** | **The format transfers; the root does not.** A curated chain presumes a curator — a centre. In a trustless swarm the chain's terminal link must be a *reproduction anyone can check*, not an endorsement someone issued |
| registry_verify tool | Client/verifier re-derivation + receipt aggregation | **Yes**, as C5/C6 above |
| Curated bundles (registry's bundle tool) | Hub-level curated *views* (a hub operator's selection policy) | **Partially** — curation moves from the network (impossible without a centre) to each hub's local policy, which users choose. Curation becomes a subscription, not a gate |

**Verdict on the port: it genuinely transfers as a data model and fails as a trust model — and the failure
is instructive.** The registry's insight (bind the artifact to its provenance coordinates, in a chain a
verifier can walk) is exactly what the quant ecosystem lacks. Its assumption (a named curator at the root)
is exactly what a Napster-survivor cannot have. The fusion in CANDIDATES.md (NAPKIN) is the registry with
its root replaced by reproducible derivation — Darell's own pattern, re-grounded.

## 6. The design forks (open branches, with the cost of each)

**F1 — Index shape.** (a) *Single central index* (Napster): best UX, one defendant, one kill switch —
rejected by the case law itself. (b) *Pure DHT* (trackerless model): no defendant, but DHTs index hashes,
not searchable metadata — discovery UX collapses; nobody has shipped a good search-over-DHT for models.
(c) **Federated hubs + DHT fallback (this map's base case)**: Napster-grade search, no single throat;
cost = hub-quality variance, gossip spam, and the unresolved question of whether a hub operator who
*knows and can delist* is back inside A&M v. Napster's knowledge+control test (see F6). (d) *Ride an
existing public graph* (Nostr relays, à la Uncentral): fastest bootstrap, inherits a spam/abuse economy
built for social posts.

**F2 — What a listing names.** (a) Files (everyone else) vs (b) **derivation graphs (this map)**. (b) is
the differentiator and the burden: listing creation is heavier, and the graph only exists for artifacts
the network itself manufactures or re-derives.

**F3 — Verification depth.** (a) Publisher attestation only (cheap, Sybil-able). (b) Full independent
re-derivation (strong; cost scales with model size — ~652 s CPU at 0.6B published, day-scale at 70B).
(c) Sampled per-tensor re-derivation with committed randomness (affordable; guarantee degrades to
statistical — and the IVR paper shows targeted embedding edits evade exactly this). Base case: (a)+(b) for
small/mid models, (a)+(c) with honest labelling for large ones. This fork is NAPKIN's softest joint.

**F4 — Incentives.** Napster free-rode (altruism + first-mover UI) and died before it mattered; BitTorrent
tit-for-tat works *within* a swarm but says nothing about *long-term seeding* of a 140 GB artifact nobody
is currently downloading. Options: (a) pure tit-for-tat + cache-serendipity (Uncentral's bet: users' disks
already hold the catalog). (b) Reciprocity credit extended to *verification labour* (RE-DERIVE, CANDIDATES).
(c) Points/leaderboard (Uncentral ships this; gameable, but legible). (d) Money (PodTorrent's USD/x402
market: works, but converts the network into a business with a payment centre and a different legal shape).
Base case: (a)+(b), no token, no money in v1 — money is a one-way door.

**F5 — Run scope.** (a) **Local run only (base case)** — the network ends at a verified file on the user's
disk + runtime hand-off. (b) LAN cooperative (exo hand-off — free, already built). (c) WAN cooperative
inference (Petals pattern): published latency/attrition record, live competitor, excluded from v1.

**F6 — License posture.** (a) Permissive-only catalog (Apache/MIT; Pirate Face/Uncentral's choice): clean
redistribution rights, smaller catalog, and it *excludes the most-wanted family* (Llama). (b) License-class
routing: permissive = auto-seed; community-license (Llama) = listed with license text + attribution
carried in the listing, seeding opt-in per user; gated/restricted = never listed. (c) List everything
(the 2023 leak's posture): recreates Napster's fact pattern with better technology. Base case: (b), with
(a) as the fallback if counsel reads hub knowledge+delisting-ability as Napster's control test. **This
fork is legal, not technical, and it is above the design's pay grade — it is Darell's call with counsel,
flagged as such in VERDICT.md.** **Decided 2026-12-12:** Phase 1 takes (a) permissive-only; (b)
license-class routing is the Phase 2 posture for Llama-class community licenses; the project's own
code/spec is Apache 2.0 (LICENSE in the repo root).

**F7 — Bootstrap inventory.** (a) Empty network, publish-and-pray. (b) **Harvest the caches**: detect
artifacts users already hold from HF/Ollama/LM Studio and offer one-click seeding (Uncentral's move —
adopt it; it converts the incumbent's installed base into the swarm's day-zero supply). (c) Mirror HF
permissive catalog wholesale via web-seeds (Pirate Face's move): instant catalog, but the network is a
parasite until the day HF disappears — which is, of course, the scenario it exists for.

## 6b. Addendum (2026-12-11, second landscape leg) — what the promoted wave does to the forks

The promoted-projects leg (LANDSCAPE §7) landed after this map was drawn; three forks move:

- **F1 (index):** the field has already converged. Every Cluster A launch (Pirate Face, OpenFace,
  TensorSwarm, Uncentral, HuggingSocial) independently chose mirrorable catalogs / federated or
  key-owned indexes — nobody rebuilt Napster's single index. Fork F1's branch (c) is no longer a
  differentiator; it is table stakes. NAPKIN's index novelty now rests entirely on *what* the listing
  names (F2, derivation graphs), not on the index's shape.
- **F4 (incentives):** the no-token camp is winning this week's attention race (four launches, two in
  48 hours) against the token camp's five-year head start (Bittensor: 129 subnets, emissions-funded,
  external revenue estimated at only ~$3–15M/yr network-wide). Weak but real evidence for the base case
  (a)+(b), no money in v1.
- **F5 (run scope):** Cluster B (Mesh LLM over iroh, Latent0) is actively re-contesting WAN cooperative
  inference with new transport/cryptography. This does not change the base case (local-first) — neither
  has produced the large-model interactive proof — but C3's re-entry condition is now a *live race*
  rather than a hypothetical; see VERDICT.md addendum.

## 7. What this map deliberately does not contain

No token. No payment rail. No WAN inference. No central anything. No claim that federation defeats the
A&M v. Napster analysis — it *reduces the knowledge+control surface*; whether it reduces it enough is a
legal judgment the map cannot make. And no build plan beyond Phase 0/1 sketches in CANDIDATES.md: the
commission was to map first.
