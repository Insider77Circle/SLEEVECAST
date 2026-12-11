# CANDIDATES — fusion candidates for the P2P model network

Agent X seeding → Meta-Architect synthesis → JEV gate (engine records:
`~/workspace/research-innovation-engine/candidates/`). Gate bar: weighted mean ≥ 0.65 AND novelty ≥ 0.60
AND redundancy-safety ≥ 0.60 (weights: novelty .30, coherence .20, feasibility .20, redundancy-safety .15,
evidence .15). Scores with bases are in VERDICT.md; this file carries mechanism, falsifier, and kill
conditions per candidate.

Collision discipline: the base idea "torrent swarm + model catalog" **collided** with five live systems
(Pirate Face, Uncentral, HuggingSocial, PodTorrent, TorrentCDN) and was discarded as a candidate per
engine rules. What follows are the compositions the collision check left standing.

---

## C1 — NAPKIN: the attested-tier swarm

**Constituents (4 domains):** BitTorrent v2/DHT (P2P infrastructure) × in-toto/SLSA attestation + the
mcp-trust-registry data model (supply-chain security) × GGUF deterministic quantization (local inference)
× federated-hub indexing (discovery).

**Mechanism.** Napster's UX on a spine Napster never had. The index lists **derivation graphs**: source
checkpoint → convert → quant, every step an in-toto link carrying the coordinates bit-exact reproduction
requires (tool commits, fp-contraction setting, per-tensor recipe, imatrix hash). A quant tier is *served
by the tier engine* only if it is publisher-attested or independently re-derived (receipts gossiped like
listings); unattested tiers are visible but labelled and never silently selected. Transfer is stock
BitTorrent v2 with HF web-seed bootstrap. Run is a hand-off to local runtimes. Full design: MAP.md.

**Why it might be the one.** It is the only composition aimed at the measured hole in the ecosystem —
IVR 0/198 (arXiv:2610.19498) — rather than at distribution, which five competitors already cover. Its
admission rule manufactures the provenance data the whole field currently fails to record.

**Falsifier.** If, in a toy deployment, publishers will not pay the listing cost (publishing full recipe
coordinates + re-derivable artifacts) — i.e., if an attested catalog cannot reach even the top-20 open
models while unattested mirrors of the same models circulate freely — then the admission rule is a
self-imposed boycott and the mechanism fails on adoption, not on cryptography.

**What would kill it.** (1) The determinism dependency breaks: llama.cpp PR #25353-class fp-contraction
fix rejected upstream *and* a bundled patched quantizer cannot hold bit-exactness across x86 + arm64 for
the target model set. (2) Cold-start death: a 30-day public hub attracts no independent publishers or
verifiers beyond the operator. (3) Counsel's read: a hub operator with knowledge + delisting ability sits
inside A&M v. Napster's control test despite federation. Any one of the three kills it; (2) is the most
likely.

**JEV: PASS — 0.685** (novelty 0.64, coherence 0.78, feasibility 0.62, redundancy-safety 0.72, evidence 0.70).

---

## C2 — RE-DERIVE: verification-as-seeding

**Constituents (3 domains):** BitTorrent tit-for-tat (P2P incentives) × deterministic GGUF re-derivation
(local inference supply chain) × volunteer-computing credit (crowdsourced compute).

**Mechanism.** Generalize piece-checking one level up: the swarm's rewarded, metered contribution is not
uploaded bytes but **verified derivations**. Verifier peers claim re-derivation jobs, re-run the recipe,
and gossip signed bit-exact-or-not receipts; reciprocity credit (priority unchokes, index visibility, tier
access) is paid in receipts. A quant's trust = the count and diversity of its independent reproductions —
Sybil-costly because every receipt burns real compute.

**Why it might matter.** It is the only incentive design in the field that pays for the exact act the
ecosystem is missing (nobody is paid to check a quant; everybody is paid, in points or money, to move
bytes). As a *component* of C1 it is the strongest single mechanism in this run.

**Falsifier.** The cost curve: published full re-derivation is ~652 s CPU for a 0.6B Q4_K_M. If measured
verification cost at 7–8B class exceeds the value peers will spend for the credit on offer (i.e., verifier
supply ≈ 0 without money), the economy has no sellers and the mechanism is void. The sampled-verification
fallback does not rescue it: the IVR paper demonstrates targeted embedding edits evade statistical checks,
so a sampled receipt certifies less than it appears to.

**What would kill it.** As a standalone: it already fails the gate on feasibility/evidence (below) — it is
a mechanism in search of a host network. It dies entirely if C1 dies, or if receipt-diversity accounting
cannot be made Sybil-resistant without an identity layer (which would reintroduce a centre).

**JEV: HOLD — 0.619** (novelty 0.66, coherence 0.70, feasibility 0.48, redundancy-safety 0.68, evidence
0.55). Held on the weighted bar; failing dimensions: feasibility, evidence. **Disposition: absorbed into
C1 as its verification tier** — not pursued standalone. Re-entry condition: a measured re-derivation cost
curve at 7–8B showing verification is cheap enough to be a currency (e.g., GPU re-derivation under ~10
minutes), or a host swarm with real demand for receipts.

---

## C3 — PODSWARM: the swarm that also runs

**Constituents (3 domains):** Petals/hivemind DHT inference × BitTorrent v2 swarming × signed-receipt
reciprocity.

**Mechanism.** One graph, two flows: peers that swarm a model's shards also register them in a DHT and
serve pipeline-parallel inference across the WAN; downloading a model is joining its serving mesh.

**Why it was filed.** To put the maximal reading of "download and run" on the record and let the gate
judge it against the field — not because the sweep supported it.

**Falsifier (already substantially met by the record).** Petals (arXiv:2209.01188) demonstrated the pattern
in 2022 at ~1 tok/s-class interactivity on BLOOM-176B and its repo has been dormant since 2024-09-07;
PodTorrent (live alpha, Oct 2026) contests the same ground and chose a central gateway + priced market to
make it work. A re-entry must first produce the number neither has: a 70B-class model served across 4+
WAN peers at interactive rates with a peer dropping mid-session.

**What would kill it.** It is held, not killed — but the honest label is that the burden of proof has
inverted: the design must now argue against published evidence, not merely assert a composition.

**JEV: HOLD — 0.547** (novelty 0.44, coherence 0.66, feasibility 0.50, redundancy-safety 0.60, evidence
0.62). Held on the weighted bar **and the novelty floor** (0.44 < 0.60). Re-entry condition: the latency
proof above, or a genuinely new WAN-serving mechanism absent from both Petals and PodTorrent.

---

## Also considered and not filed

- **"Torrent mirror of HF" (Pirate Face clone)** — collided outright; discarded per engine rules.
- **License-routed index as a standalone candidate** — a governance layer, not a system; folded into
  MAP.md as Fork F6 and into C1's Phase 3.
- **Persistence insurance (proactive mirroring of deletion-risk models)** — Pirate Face's "Rescued"
  mechanic already occupies it.
- **Token-incentivized seeding** — no candidate was built on it: every token design in the field imports a
  payment centre and a securities-shaped legal surface, and Darell's commission named no token. Recorded
  as a fork (MAP.md F4), not a candidate.
