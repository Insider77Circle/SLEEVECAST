# VERDICT — JEV gate, P2P model network run (2026-12-11)

Gate: JEV Architectural Novelty Gate. Weights — novelty .30, coherence .20, feasibility .20,
redundancy-safety .15, evidence .15. **Pass bar: weighted mean ≥ 0.65 AND novelty ≥ 0.60 AND
redundancy-safety ≥ 0.60.** Verdicts below are the engine's recorded outputs
(`~/workspace/research-innovation-engine/candidates/`), unsoftened.

## Scores

| Candidate | Novelty (.30) | Coherence (.20) | Feasibility (.20) | Redundancy-safety (.15) | Evidence (.15) | Weighted | Verdict |
|---|---|---|---|---|---|---|---|
| **C1 NAPKIN** — attested-tier swarm | 0.64 | 0.78 | 0.62 | 0.72 | 0.70 | **0.685** | **PASS** |
| **C2 RE-DERIVE** — verification-as-seeding | 0.66 | 0.70 | 0.48 | 0.68 | 0.55 | **0.619** | **HOLD** |
| **C3 PODSWARM** — swarm that also runs | 0.44 | 0.66 | 0.50 | 0.60 | 0.62 | **0.547** | **HOLD** |

### Score bases (abbreviated; full bases in the engine records)

**C1 NAPKIN — PASS 0.685.** Novelty 0.64: the composition (derivation-attestation-gated index admission ×
hardware tiering × torrent swarm) was verified unoccupied against five named live systems on 2026-12-11;
discounted because the attestation primitive itself was published in Oct 2026 (arXiv:2610.19498,
ggufpacker) — the novel joint is admission + tiering, not attestation. Coherence 0.78: four planes, one
crisp admission policy, the trust-registry port's trust root explicitly replaced rather than assumed.
Feasibility 0.62 — **the weakest passing dimension**: deterministic quantization depends on an unmerged
upstream fix (llama.cpp PR #25353) or a maintained patched quantizer, and the attested catalog must be
manufactured from zero because the ecosystem records none of the required coordinates (IVR 0/198).
Redundancy-safety 0.72: no single point by construction; the legal single-point is designed against but
untested. Evidence 0.70: every component has a dated working precedent; the composition has none.

**C2 RE-DERIVE — HOLD 0.619.** Fails the weighted bar. Failing dimensions: **feasibility 0.48**
(verification cost scales with model size — ~652 s CPU at 0.6B published, day-scale at 70B — while the
statistical fallback is demonstrably evadable by targeted edits) and **evidence 0.55** (one paper's 8-file
sample, one 0.6B public demo, nothing at network scale). Novelty (0.66) was the highest of the run — the
idea is good; the arithmetic is hostile. **Disposition: absorbed into C1 as its verification tier; not a
standalone candidate.** Re-entry: a measured 7–8B re-derivation cost curve showing verification cheap
enough to function as a currency, or a live host swarm demanding receipts.

**C3 PODSWARM — HOLD 0.547.** Fails the weighted bar **and the novelty floor** (0.44 < 0.60). Both halves
are occupied (Petals 2022; PodTorrent live alpha 2026), and the evidence base — unusually strong — is
mostly *against* the design: Petals' swarm wound down (repo dormant since 2024-09-07), and the live
competitor kept a central gateway and a price signal. Re-entry: a latency proof neither incumbent has
(70B-class, 4+ WAN peers, interactive rates, mid-session peer drop) or a WAN-serving mechanism absent from
both. Absent that, this candidate should not be re-argued from enthusiasm.

## The run's honest headline

The commission's base concept — *a peer-to-peer option for open-weight models* — **is already built, five times over,
as of this quarter** (Pirate Face 2026-09-20; PodTorrent 2026-10-21; HuggingSocial; Uncentral
2026-12-10; TorrentCDN). Filing it as novel would have been a false claim, and the gate record shows the
collision instead. What survives is narrower and better: **one candidate (NAPKIN) whose novelty lives in a
single joint — making quantized derivatives prove their manufacture before a network will serve them —
aimed at a measured, published hole (IVR 0/198) that none of the five incumbents address.** Its pass is
real but not comfortable: 0.685 against a 0.65 bar, with feasibility as the soft dimension and a
cold-start problem (below) that no amount of cryptography fixes.

## Pre-registered kill criteria (registered now, before any build decision)

**C1 NAPKIN dies if any of these is observed:**
1. **Determinism failure** — the fp-contraction determinism fix is rejected upstream *and* a bundled
   patched quantizer fails to hold bit-exact re-derivation across x86 and arm64 for ≥ 8 of a top-10 model
   test set.
2. **Cold-start death** — a public test hub running 30 days attracts zero independent publishers and zero
   independent verifier peers (operator-only activity does not count). Napster's index worked because it
   was the only door; a federated index has no door — this is the criterion most likely to fire.
3. **Legal shape failure** — competent counsel concludes a hub operator with listing knowledge and
   delisting ability falls within A&M v. Napster's knowledge + control test notwithstanding federation and
   license-class routing.
4. **Collision expiry** — any incumbent (Pirate Face, Uncentral, HuggingSocial, PodTorrent) ships
   attestation-gated tiered distribution first; per engine rules the composition is then occupied and C1
   returns to seeding, whatever has been spent.

**Run-level kill criterion:** if Darell's answer to Q1 below is "WAN cooperative run is the point," this
run's passing candidate does not satisfy the commission — C1 is a distribution design, and the run should
be re-seeded around the run problem with C3's falsification record as the starting evidence.

## Open questions — Darell's to answer before any build

1. **Run scope.** The map reads "download and run" as *download, then run locally* (with exo for your own
   LAN). Is that the commission — or is cooperative WAN running (the network itself serving models,
   Petals-style) part of what you want? This decides whether C1 answers the brief or misses it.
2. **License posture.** Permissive-only catalog (Apache/MIT — clean, but no Llama), or license-class
   routing that lists Llama-family weights with their conditions carried in the listing? This is the legal
   shape of the whole network (MAP.md Fork F6) and it wants counsel, not just a preference.
   **Resolved 2026-12-12:** split decision — the project's own code/spec is Apache 2.0 (LICENSE added to
   the repo); the catalog runs permissive-only in Phase 1 (option (a)); license-class routing (option (b))
   is deferred to Phase 2 for Llama-class community licenses, whose terms a conduit cannot silently
   absorb. Listings carry a `license_class` field; unknown = not listable. Counsel review remains
   advisable before Phase 2 opens.
3. **Money.** C1 is designed token-free (tit-for-tat + derivation credit). PodTorrent's counter-bet is
   USD pricing. Is a paid tier ever in scope, or is no-money a hard design constraint?
4. **What is this, as an artifact?** A protocol spec + reference client (the mcp-trust-registry pattern —
   spec repo first), a product you'd operate a hub for, or a defensive-research publication? The three
   have different Phase 1s and different exposure.
5. **Name.** The design needed its own name before anything public — NAPKIN was a run-internal working
   label, not a recommendation. Resolved 2026-12-11: the public name is SLEEVECAST (see NAME.md).

## Addendum (2026-12-11, second landscape leg) — kill-criteria check against the promoted wave

- **Kill criterion #4 (collision expiry) — NOT triggered, but the margin narrowed.** OpenFace (launched
  today) ships Ed25519-signed *witness manifests* and TensorSwarm ships publisher-signed release records.
  Both attest originals' bytes / a publisher's release — custody and publication, not manufacture.
  Neither ships derivation graphs, attestation-gated tier admission, or tiering. C1's joint remains
  unoccupied as of this addendum; the distance between the field and the seam is now one design step
  (sign the derivation instead of the download), and the launch cadence in Cluster A (four launches in
  twelve weeks) says that step could be taken by someone else at any time. If anything, this strengthens
  the case that C1's window is measured in months, not years — and strengthens kill criterion #2's
  importance: the race will be won or lost on adoption, not design.
- **C3 PODSWARM re-entry — watch item added, condition unchanged.** Mesh LLM (iroh transport) is a new
  mechanism claim against C3's falsification record, but it is a demo with its own coverage conceding
  residential latency and unsolved peer trust. The re-entry condition (70B-class, 4+ WAN peers,
  interactive rates, mid-session drop) stands unmet.
- **No score changes.** The gate scores candidates against the design space; new entrants that do not
  occupy a candidate's joint do not re-open its gate. C2's disposition (absorbed into C1) is unaffected.

## What the gate did NOT decide

No build is authorized by this verdict. C1's PASS certifies the candidate is worth Darell's decision —
per engine rules, prototyping, publishing, or spending each need his word, and Q1–Q4 above come first.
