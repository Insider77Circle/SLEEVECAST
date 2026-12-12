# SLEEVECAST

**Verified minds, cast peer-to-peer.**

A peer-to-peer option for open-weight AI models: full weights for those who have the hardware, quantized models for everyone else — where every quantized tier carries proof of how it was made, verified by independent re-derivation before the network will serve it.

![SLEEVECAST architecture](docs/sleevecast-diagram.png)

## The problem

Open-weight models increasingly reach users as community-made quantized derivatives (GGUF and friends). Those derivatives circulate on uploader reputation alone:

- GGUF metadata does not record the source checkpoint's checksum or the quantize command that produced the file.
- A 2026 audit of the ecosystem (Liu & Tsai, arXiv:2610.19498) measured its **Independent Verifiability Rate at 0 out of 198** — while proving that bit-exact re-derivation *is* possible when the right recipe coordinates are recorded.
- Egashira et al. (ICML 2025) showed malicious payloads can be hidden **inside the quantization step itself**.

Meanwhile, peer-to-peer model distribution is having a land-grab moment — Pirate Face, PodTorrent, OpenFace, TensorSwarm, Uncentral and others launched within weeks of each other in late 2026. Every one of them attests *custody* of bytes ("these bytes hash to X"). **None of them verifies a derivative.** SLEEVECAST is the design aimed at that open position.

## How it works

1. **Publish** — anyone lists a source checkpoint: its hash, license class, and a signature. No permission, no center.
2. **Derive** — a quantizer publishes the full recipe for each tier: converter and quantizer commits, the fp-contraction setting, the per-tensor recipe, the imatrix hash.
3. **The listing is a derivation graph, not a file** — source → convert → quant → artifact. Every tier hangs off its source, with the coordinates needed to reproduce it bit-for-bit.
4. **Verifier peers re-derive** — independent peers re-run the recipe from the pinned source and publish signed receipts. Trust is a count of reproductions, not a curator's endorsement.
5. **Federated hubs hold the index** — anyone runs one; hubs gossip listings and receipts. Napster's central index was its legal kill point (*A&M v. Napster*, 2001). This design has no center to kill. A DHT fallback keeps discovery alive if every hub is down.
6. **The swarm moves the bytes** — stock BitTorrent v2, with the Hugging Face copy as a web-seed bootstrap and your existing local caches as day-zero inventory.
7. **The tier engine picks your sleeve** — it probes your hardware, applies your trust floor, and tells you why: *"Q5_K_M · re-derived ×3 · fits 16 GB."* Unattested tiers are visible but labelled — never silently served.
8. **It runs locally** — hand-off to llama.cpp / Ollama / LM Studio. The network's job ends at a verified artifact on your disk.

## Phase 2 — gated, off by default

The fused design includes a cooperative-serving layer: peers pooling attested shards to run one model together across the internet. It is **not** part of the Phase 1 build and unlocks only on a proof nobody has produced yet: a 70B-class model served across 4+ WAN peers at interactive rates, with a peer dropping mid-session, attested shards only, no gateway. Petals demonstrated the pattern in 2022 and has been dormant since 2024; the burden of proof sits with the design, and a good-faith failed attempt closes Phase 2 while Phase 1 stands.

## Status — read this first

**This is a design with its first code — not a built network.** The design has been through an adversarial gate review (the JEV gate in the Research & Innovation Engine). The first build step landed 2026-12-12: a determinism spike proving the specified quantize pipeline re-derives bit-exact artifacts from source on the same machine (both tiers tested), and listing schema v0.1 with a working validator. Cross-architecture determinism is untested; no client, swarm, or hub exists yet:

- **Phase 1 (attested-tier swarm): PASS — 0.685**
- **Fused design (Phase 1 + gated Phase 2): PASS — 0.655**, margin 0.005 over the bar; phasing *lowered* the score vs Phase 1 alone, and the pass certifies the phased programme, not Phase 2
- **Verification-as-seeding (standalone): HOLD — 0.619**, absorbed into Phase 1 as its verification tier
- **Cooperative run (standalone): HOLD — 0.547**, fails the novelty floor

Pre-registered kill criteria are in the verdict documents. If the 30-day public-hub test attracts no independent publishers or verifiers, the design dies on its own terms — that outcome would be published here too.

## Documents

- [LANDSCAPE.md](docs/LANDSCAPE.md) — prior art and the current launch wave, every item dated from its original source
- [MAP.md](docs/MAP.md) — the architecture: components, flows, tiering rules, and the seven design forks
- [CANDIDATES.md](docs/CANDIDATES.md) — the candidate compositions, their falsifiers, and what would kill each
- [VERDICT.md](docs/VERDICT.md) — gate scores with bases, kill criteria, open questions
- [FUSION-GATE.md](docs/FUSION-GATE.md) — the re-gate of the fused two-phase design
- [NAME.md](docs/NAME.md) — why SLEEVECAST, and the names that died in collision checks getting here
- [SPIKE-REPORT.md](docs/SPIKE-REPORT.md) — the determinism spike: procedure, hashes, verdict (PASS, same-machine scope), and what remains untested
- [schema/](schema/) — listing schema v0.1 (JSON Schema), the validator and its tests (16/16), and worked examples generated from the spike's real runs
- Diagrams: [architecture PNG](docs/sleevecast-diagram.png) · [architecture SVG](docs/sleevecast-diagram.svg) · [schema PNG](docs/schema-diagram.png) · [schema SVG](docs/schema-diagram.svg)

## Open questions (decisions, not bugs)

1. **License posture — DECIDED 2026-12-12.** This repo's code and spec are Apache 2.0 (see LICENSE). The catalog is permissive-only for Phase 1; Llama-class community licenses are gated to Phase 2, where their redistribution terms get license-class routing instead of silent absorption. Listings carry a `license_class` field — unknown means not listable.
2. **Money** — token-free by design. Is a paid tier ever in scope, or is no-money a hard constraint? (Phase 2 serving burns GPU-hours, which pressures this.)
3. **Artifact type** — protocol spec + reference client, an operated hub, or a research publication first? Each implies a different Phase 1.

## Design principles

- No token. No payment rail. No central anything.
- The chain of trust terminates in a reproduction anyone can re-run — never in a curator.
- Silence is not consent to run unverified weights.
- Label honestly: design ≠ built ≠ live.
