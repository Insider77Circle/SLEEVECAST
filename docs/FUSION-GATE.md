# FUSION-GATE — DEADDROP, the phased NAPKIN × PODSWARM fusion (2026-12-11)

Gate: JEV Architectural Novelty Gate, run **from scratch** on the fused candidate per bounded-recursion
discipline — a composition is a new candidate, not an adjustment; neither parent's score carries over and
both parent verdicts stand unchanged in their own records. Weights — novelty .30, coherence .20,
feasibility .20, redundancy-safety .15, evidence .15. **Pass bar: weighted mean ≥ 0.65 AND novelty ≥ 0.60
AND redundancy-safety ≥ 0.60.** Engine record:
`~/workspace/research-innovation-engine/candidates/deaddrop-phased-fusion.json`.

## The candidate as proposed

- **Phase 1 = C1 NAPKIN, unchanged.** Federated hubs listing derivation graphs; a quant tier is served
  only if publisher-attested or independently re-derived (C2 RE-DERIVE absorbed as the verification tier);
  BitTorrent v2 transfer; hardware-probed tiering; local run hand-off. One design tax: derivation-graph
  terminal nodes carry layer-range addressing so tiers are shard-referenceable later.
- **Phase 2 = C3 PODSWARM as a serving layer on Phase 1 only.** Peers may serve cooperative WAN inference
  **exclusively over attested shards** — you can only serve what the network has verified. Phase 2 does
  not enter build on this gate's say-so: its entry gate is the pre-registered latency proof neither Petals
  nor PodTorrent produced (below). If the proof fails, Phase 2 dies and Phase 1 stands.

## Verdict: **PASS — 0.655** (margin over the bar: 0.005)

| Dimension | Weight | C1 NAPKIN (standalone) | DEADDROP fusion | Δ |
|---|---|---|---|---|
| Novelty | .30 | 0.64 | **0.62** | −0.02 |
| Coherence | .20 | 0.78 | **0.74** | −0.04 |
| Feasibility | .20 | 0.62 | **0.60** | −0.02 |
| Redundancy-safety | .15 | 0.72 | **0.68** | −0.04 |
| Evidence | .15 | 0.70 | **0.66** | −0.04 |
| **Weighted** | | **0.685** | **0.655** | **−0.030** |

### Does phasing raise or lower the score vs C1 alone? **It lowers it — and that is the honest result.**

Phasing is what makes the fusion passable at all: scored as an end-state system (both halves asserted
now), the fusion inherits PODSWARM's record and holds — the serving half standalone gated at 0.547 with a
novelty-floor failure. The phase gate converts that demonstrated infeasibility into a priced option, which
is worth real feasibility credit. But against C1 alone, every dimension pays something:

- **Novelty 0.62** (C1: 0.64). The fusion's joint — derivation attestation as the *admission ticket to a
  serving mesh* — is verified unoccupied (Petals: no attestation; PodTorrent: request receipts, gateway
  kept; Mesh LLM: transport only, peer trust conceded unsolved; Latent0: verifies *computation*, not
  weight provenance; OpenFace/TensorSwarm: attestation of originals, distribution only). But half the
  system is a re-composition of two occupied positions, and the novelty lives entirely in the gate between
  the halves.
- **Coherence 0.74** (C1: 0.78). One admission policy — *no attestation, no service* — elegantly governs
  both download and serving. Discounted because the design defers Darell's unanswered Q1 inside itself
  rather than resolving it, and the receipt economy gains a second consumer (serving admission) with
  different, unanalysed Sybil pressures.
- **Feasibility 0.60** (C1: 0.62). Phase 1's feasibility minus a design tax, plus credit for committing
  nothing to serving until its proof exists. The fusion's most likely single outcome is that it resolves
  to exactly C1 with extra schema.
- **Redundancy-safety 0.68** (C1: 0.72). Phase 1's redundancy is untouched and Phase 2 is firewalled
  (proof-gated; local run remains the default if serving degrades). Discounted for a second legal fact
  pattern (serving inference over others' weights is more exposure than distributing them) and a second
  collision surface.
- **Evidence 0.66** (C1: 0.70). More of the total design rests on contested ground, and the fusion's
  demand-engine claim has no supporting evidence (see below).

**What this PASS certifies — and what it does not.** It certifies the *phased programme*: a PASS-grade
Phase 1 carrying a strictly gated, differentiated option on serving. It does **not** certify Phase 2,
which remains behind its proof gate and would need its own re-gate if the proof ever lands. The fusion is
worth slightly *less* than NAPKIN alone today; its justification is strategic, not score-maximising — it
pre-positions the only attested serving design in a field launching weekly, and it converts Darell's Q1
from a scope fork into a sequenced option.

## The claimed joint, attacked both directions

**Claim 1: "Attestation solves cooperative inference's poisoned-shard problem." — TRUE, BOUNDED.**
Petals had no manufacture attestation at all: a volunteer could serve shards of anything. Attested
derivations eliminate the *weight* attack class from the mesh — wrong weights, substituted checkpoints,
and payloads hidden in the quantization step itself (Egashira et al., ICML 2025). That is a real,
documented attack class, not an invented one. But it is not the whole serving threat model: a peer holding
genuine attested weights can still return fabricated activations, skip layers, or substitute a smaller
model at runtime. Computation integrity is untouched by this design, and the field's serving-trust
frontier (Latent0: secret sharing + Freivalds verification) suggests computation cheating is the larger
half of the problem. Attestation is necessary hygiene for serving, not the unlock. The fusion's novelty
claim survives this attack; any stronger version of the claim does not.

**Claim 2: "A serving layer is a demand engine against NAPKIN's cold start." — MOSTLY DECORATION.**
NAPKIN's falsifier is about publishers and verifiers joining in the first 30 days. A deferred, conditional
Phase 2 — one that may never ship — does not change that math: Napster recruited because the service worked
on day one, and PodTorrent *already serves today*, so "we'll serve later, verified" is not a recruiting
edge against the live competitor. Discounted to near zero in this gate. What survives is narrower:
*endgame option value*. If Phase 1 manufactures an attested catalog, the fusion owns a serving position
incumbents cannot copy quickly (they would have to retrofit derivation attestation into a live mesh), and
cache-harvest bootstrap means the serving population and the seeding population are the same installed
base. That is a reason to pay the small Phase 1 design tax. It is not a reason to expect Phase 2 to rescue
Phase 1 adoption, and any pitch that says otherwise is overclaiming.

## Falsifiers for the fusion itself (distinct from the components')

- **FF1 — Demand-engine falsifier.** If Phase 1's 30-day public hub test runs and publisher/verifier
  participation shows no measurable influence from the Phase 2 serving prospect (participation decisions
  in interviews and listing behaviour are explained by distribution value alone) — or the hub fails
  cold-start anyway — the joint's demand half is falsified: the fusion was C1 with a press release.
- **FF2 — Serving-trust falsifier.** If a red-team exercise against an attested-shard serving prototype
  shows the dominant practical attacks are computation-integrity attacks (fabricated activations,
  layer-skipping, runtime model substitution) that weight attestation does not touch — i.e., weight
  poisoning ranks low in the real serving threat model — the joint's de-risking half is falsified:
  attestation is hygiene, not the serving unlock the fusion's novelty rests on.
- **FF3 — Phase-gate integrity falsifier.** If the entry proof can only be met by relaxing the
  attested-only constraint (unattested shards admitted to fill the mesh) or by reintroducing a
  gateway/centre (PodTorrent's move), the fusion's core rule — *serve only what's verified, with no
  centre* — is falsified in practice even if the latency number is hit.
- **FF4 — Composition falsifier.** If listing-schema work shows layer-shard addressing cannot be expressed
  in the derivation graph without breaking bit-exact tier admission (shard boundaries misalign with quant
  derivation units), the halves do not actually compose; the fusion is two products sharing a brand.

## Pre-registered kill criteria

**The fusion dies (as a fusion) if any of these is observed:**

1. **Phase 2 entry gate (the load-bearing one).** No Phase 2 build until a 70B-class model is served
   across 4+ WAN peers at interactive rates with a peer dropping mid-session — over attested shards only,
   no gateway. If the proof is attempted in good faith and fails on latency or churn, Phase 2 dies and
   this record closes as "Phase 1 + falsified option." (This is C3's re-entry condition, promoted to a
   structural feature; Mesh LLM's iroh transport claim is the live watch item against it.)
2. **Determinism failure** (carried from C1). The fp-contraction fix is rejected upstream *and* a bundled
   patched quantizer fails bit-exact re-derivation across x86 + arm64 for ≥ 8 of a top-10 model test set.
   Kills Phase 1, and therefore the fusion as designed.
3. **Cold-start death** (carried from C1). A public test hub running 30 days attracts zero independent
   publishers and zero independent verifier peers. Kills Phase 1 and the fusion; still the most likely
   criterion to fire.
4. **Legal shape failure** (carried from C1, widened). Counsel concludes a hub operator with listing
   knowledge and delisting ability falls within A&M v. Napster's knowledge + control test — now assessed
   against *two* fact patterns, distribution and serving. Either pattern failing kills the corresponding
   phase; the distribution pattern failing kills the fusion.
5. **Collision expiry — two surfaces now.** (a) Any incumbent ships derivation-attested tiered
   distribution (C1's original clause), OR (b) any serving system (Petals successor, Mesh LLM, PodTorrent,
   Latent0 lineage) ships serving restricted to derivation-attested weights. Either occupies a
   load-bearing joint; (b) alone kills the fusion's novelty even if (a) never fires. Cluster A's cadence
   (OpenFace launched today, TensorSwarm yesterday — four launches in twelve weeks) says the window is
   months, not years.
6. **Demand-engine deadline.** If Phase 1 clears cold-start but zero serving-layer interest materialises
   from its publisher/verifier population within the pilot window, Phase 2's rationale is void: proceed as
   C1 only, and stop paying any Phase 1 design tax (e.g., shard-addressable listings) on its behalf.

## Name check — DEADDROP: **badly occupied. Do not adopt.**

Sweep 2026-12-11 (GitHub + open web). The name is taken, repeatedly, in the worst possible neighbourhood
— AI-agent networking:

- **Tesliana-code/deaddrop** (GitHub, created 2026-09-26, active, Rust) — a local-first **peer-to-peer
  agent-coordination network** built on signed messages, provenance, and content-addressed artifact
  references, with a published design essay (Medium, Sep 2026). This is nearly this project's own
  conceptual territory: P2P + AI + provenance. Direct confusion risk.
- **KMX415/Dead-Drop** (GitHub) — an AI-agent coordination mailbox (MCP/CLI; works with Claude Code,
  Codex, Cursor), marketed through an AI-agent marketplace.
- **deaddrop.sh** — a commercial SaaS ("The Inbox for Your AI", paid tiers) bridging local AI tools.
- Plus a long tail of infosec tools named deaddrop (encrypted file relays, a dead-man switch, a web3
  "DeadDrop Protocol") — the word is also generic security vocabulary (USB dead drops), so it is noisy in
  search and unprotectable as an identity.

**Fallbacks, as requested — both are also compromised:**
- **GHOSTNET — worse than DEADDROP; disqualified.** It is the name of the 2009 Chinese state
  cyber-espionage network (Information Warfare Monitor / Citizen Lab; NYT front page; standing APT
  threat-group cards). A P2P model network named GHOSTNET would carry permanent search collision with an
  APT and reputational poison by association.
- **QUARTERMASTER — least-bad fallback, not clean.** Occupied in spots (laudendev/quartermaster, a
  license-issuance platform; EVE Quartermaster and Campaign Quartermaster, game tools; and Y Combinator's
  "QM" — explicitly short for quartermaster — an open-source agent harness announced Jul 2026, which is
  AI-adjacent though a different category). No P2P/model-distribution occupant. Usable as an internal
  label; a public adoption would still want a fuller clearance pass.

**Recommendation on record:** DEADDROP stays an internal working label only — the same status NAPKIN had.
If this advances, naming needs a fresh seeding round, not a fallback promotion.

## Darell's open questions — stakes changed by the fusion (not resolved)

- **Q1 Run scope:** the fusion *dissolves* the binary into sequencing — which is also its risk. It lets
  the question stay unanswered while a design tax accrues. Q1 is now: *when, if ever, does the Phase 2
  proof get attempted, and who pays for the attempt?* The fusion does not answer Q1; it defers it behind a
  proof, and Darell should adopt it only if that deferral is what he wants.
- **Q2 License posture:** stakes **rise**. License-class routing for *distribution* is one exposure;
  *serving* a community-license model (Llama) to third parties is a second, larger one — the network
  becomes an operator of the model, not a conduit. The fusion also creates a split the parents didn't
  have: permissive-only Phase 1 with license-gated Phase 2 eligibility is now a coherent posture.
- **Q3 Money:** stakes **rise**. Seeding is cheap altruism; serving burns GPU-hours continuously, and
  tit-for-tat is weaker reciprocity for inference than for file transfer — PodTorrent chose USD pricing
  for exactly this reason. Holding "no money" in Phase 2 forces receipt-credit to function as a real
  currency for serving time, which is C2's falsified-at-scale cost problem returning through the side door.
- **Q4 Artifact type:** stakes shift toward *protocol spec + reference client*: the phase gate is a
  spec-level construct, and an operated hub that later routes serving reaches the Q2/F6 legal question
  sooner and harder than a spec does.

## What the gate did NOT decide

No build is authorized. This PASS certifies the phased candidate is worth Darell's decision — Q1–Q4 (as
re-staked above) and the naming problem come first, and Phase 2 remains behind its proof regardless of any
build decision on Phase 1.
