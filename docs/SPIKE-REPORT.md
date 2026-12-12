# SLEEVECAST — Determinism Spike + Listing Schema: Report

Built 2026-12-12 under Darell's authorization ("Build the determinism spike +
listing schema"). Local build only; nothing published. All artifacts under
`~/workspace/sleevecast-spike/`.

## Verdict

**SPIKE PASSES — same-machine scope only.** Both tiers (Q8_0 and Q4_K_M)
re-derived **bit-exact**: run B, rebuilt from the pristine source checkpoint
with the intermediate wiped, produced byte-identical artifacts to run A
(sha256 equal, `cmp` clean), and the F16 intermediate was also byte-identical,
so the whole pipeline — convert and quantize — reproduced on this machine,
with this binary.

**What this does not establish:** cross-architecture or cross-compiler
reproduction. That is kill criterion #1's actual bar, and it remains untested:
there is no arm64 machine in this build, and the upstream fix that targets it
(llama.cpp PR #25353) is still unmerged, so the stock toolchain cannot even
express the fp_contraction coordinate. The spike retires the *same-machine*
half of the determinism question for the cost of an afternoon; the
*second-machine* half is exactly as open as the gate scored it.

## Part 1 — the spike

### Model

| | |
|---|---|
| Model | Qwen/Qwen2.5-0.5B (Hugging Face) |
| Revision | `060db6499f32faf8b98477b0a26969ef7d8b9987` (pinned; files fetched at this revision) |
| license_class | **apache-2.0** (repo LICENSE is the Apache 2.0 text — Phase-1 admissible under F6 as decided) |
| Source file | `model.safetensors`, 988,097,824 bytes |
| Source sha256 | `88c142557820ccad55bb59756bfcfcf891de9cc6202816bd346445188a0ed342` |
| config.json sha256 | `479dcf0c5286339e41ad3992cd08ae88a467c4187587936248e2b7c96283484b` |

### Toolchain (exact, as recorded in the listings)

| Step | Tool | Version / commit |
|---|---|---|
| Convert | llama.cpp `convert_hf_to_gguf.py` | build 13171, commit `88405c1afe4557e6e90e078650d94d61a3a568aa` (tag b13171, 2026-12-11) |
| Quantize | llama.cpp `llama-quantize` (official prebuilt ubuntu-x64 release binary) | `1.1.1-dev (build 13171, commit 88405c1af)`, built with GNU 11.4.0 for Linux x86_64 |
| Convert runtime | Python venv | torch 2.15.0+cpu, transformers 5.27.1 |
| Host | AMD EPYC 9D25 (x86_64); the release's runtime-dispatched CPU backend loaded was `libggml-cpu-zen4.so`; quantize threads pinned to 4 in both runs | |

No compiling was needed — the official release binaries ran as-is.

### Procedure

Per tier: convert source → F16 GGUF intermediate (hash) → quantize →
artifact A (hash). Then, in a separate directory from the pristine source:
convert again → intermediate B (hash) → quantize → artifact B (hash).
Compare sha256, then confirm with `cmp`. No imatrix was used (neither tier
needs one; the schema binds an imatrix by hash when one is used, because it
cannot be recomputed to a match).

Commands (verbatim, also recorded inside the listings):

- Convert: `venv/bin/python src/llama.cpp/convert_hf_to_gguf.py models/qwen2.5-0.5b --outfile run-{a,b}/qwen2.5-0.5b-F16.gguf --outtype f16`
- Quantize: `tools/llama-b13171/llama-quantize run-{a,b}/qwen2.5-0.5b-F16.gguf run-{a,b}/qwen2.5-0.5b-<TIER>.gguf <TIER> 4`

### Hashes (A = first derivation, B = independent re-derivation)

| Artifact | Size (bytes) | sha256 A | sha256 B | Result |
|---|---|---|---|---|
| F16 intermediate | 994,156,320 | `240ced6d16d81c1ec216a6b257cf8ee5948054f254f7e63eb3966d16ed2ccaec` | identical | ✅ byte-identical (`cmp` clean) |
| Q8_0 | 531,067,680 | `4afd6432d4217937c733c399ae5b443f5bd50676b22065db1e36a42f5ed5b4da` | identical | ✅ byte-identical (`cmp` clean) |
| Q4_K_M | 397,807,392 | `352996f72c78f7cfdb35c5554ceaf4d71108d32373ec9b88fa567e9bae68c643` | identical | ✅ byte-identical (`cmp` clean) |

BEP 52 pieces roots (for the listings' `artifact.merkle_root`): F16
`c6e061b468688b42d9645bffe1bef13ac320a6653293bd5128059e5193fa34c9`, Q8_0
`0bcfdabdfee0177b88533d016d16f430f071e2ccbafe66ba0e12a43a496cede5`, Q4_K_M
`bab4ad59c8bfc70379010ee73693fe75cdad13a283c7bbea048cd3cdb91f3f9e`.
Full record: `results/hashes.txt`, `results/artifact-facts.json`; run logs in
`logs/`. No run failed and none was discarded: the first torch install attempt
timed out on a slow wheel download and was retried with a longer timeout —
that is the only retry in the build, and it was infrastructure, not results.

### The fp_contraction state (checked live, 2026-12-12)

- **PR #25353 is still open and unmerged** (GitHub API: state `open`,
  `merged_at: null`). Title: *"ggml: make quantization bit-reproducible
  across compilers and architectures (-ffp-contract=off on ggml-quants.c)"*.
- The b13171 toolchain exposes **no** fp-contraction control: no flag in
  `llama-quantize --help`, no fp-contract setting anywhere in the source
  tree's build files. The listings therefore record
  `fp_contraction.status: "not-exposed-by-tool"` — the schema has the honest
  value the design needs, because "we didn't set it" and "the tool cannot
  set it" are different facts and only the second is true here.
- Meaning for the verdict: same-binary, same-machine reproduction does not
  depend on the flag, so the PASS stands as scoped. Cross-compiler and
  cross-architecture reproduction — the paper's 7/8-on-x86, 5/8-on-arm64
  terrain — is precisely what the PR addresses; until it merges (or a
  patched build is carried, as ggufpacker does), that half of kill
  criterion #1 cannot be closed with stock tooling.

### ggufpacker — inspected, not run

ggufpacker 0.5.0 (PyPI) was downloaded and its manifest format read as text:
its recipe coordinate set (qtype / overrides / use_imatrix / cli_flags, plus
the quantize binary's path + sha256 + version banner) is consistent with the
schema's, which is reassuring for P2's wrapper plan. It was **not executed**:
an execution-risk check flagged the downloaded package content, so it was
treated as text-only evidence and the spike ran entirely on stock llama.cpp.
That costs the spike nothing — ggufpacker's verify path presumes the patched
llama.cpp build that does not exist upstream yet — but P2 planning should
note the flag and re-clear it before any run.

## Part 2 — the listing schema

Files: `schema/sleevecast-listing.schema.json` (JSON Schema, draft 2020-12),
`schema/validate.py` (validator), `schema/test_validate.py` (tests),
`schema/examples/` (worked examples), `schema/generate_examples.py`
(regenerates the examples from the spike's facts).

**Shape** — implements MAP.md §3 as two listing types in one schema:

- **Source listing**: `source.model_id`, `source.revision`,
  `source.checkpoint_hash` (sha256 + per-file manifest), `source.license_class`,
  `publisher_key` (Ed25519), `signature`.
- **Derivation listing**: `source_ref` → `steps.convert` {tool, tool_commit,
  input/output hashes, output_format, command} → `steps.quant` {tool,
  tool_commit, tier, fp_contraction, imatrix, per_tensor_recipe} →
  `artifact` {sha256, size, tier_label, merkle_root (BEP 52)}, `quantizer_key`,
  `attestation`, `signature`. Both steps are `required` — a derivation listing
  missing a step fails validation.
- **license_class** is an enum of known classes (apache-2.0, mit, bsd-2/3-clause,
  isc, mpl-2.0, other-permissive, llama-community, community-other,
  gated-restricted) with **no `unknown` value**: an unknown class fails
  validation, and a listing that fails validation is not listable — Darell's
  Dec 12 rule, encoded rather than documented. Validity ≠ admission: the
  validator's policy layer admits only permissive classes in Phase 1
  (llama-community is schema-valid but Phase-2; gated-restricted never).
- **attestation.status**: `publisher-attested` / `independently-re-derived`
  (schema forces `receipts` ≥ 1) / `unattested`, plus the optional
  `self_attested_rederived` flag from MAP §3.
- The validator adds the chain-link checks JSON Schema cannot express
  (quant input == convert output, quant output == artifact hash, tier
  agreement, convert input == source checkpoint) and Ed25519 signature
  verification over the canonical JSON.

**Worked examples — the schema's first instances are the spike itself.** One
source listing and two derivation listings (Q8_0, Q4_K_M) were generated from
the run's real hashes, tool commits, and commands, and signed with a
throwaway Ed25519 key made for the spike (private key at
`results/spike-ed25519-key.pem`; it signs only these examples and authorizes
nothing; the source listing is spike-authored *about* Qwen's checkpoint, not
issued by Qwen). Their attestation is recorded honestly: run B was the same
operator on the same machine, so the status is `publisher-attested` with
`self_attested_rederived: true`, `receipts: 0` — **not**
`independently-re-derived`. Independence is the one thing a self-check
cannot confer, and the example refuses to claim it.

**Tests: 16/16 pass** (`schema/test_validate.py`), covering: all three
examples validate and their signatures verify; `license_class: "unknown"`
rejected; an undefined class rejected; missing quant step rejected; missing
convert step rejected; `independently-re-derived` with 0 receipts rejected
and with 2 receipts accepted; llama-community valid-but-not-admissible;
gated-restricted never admissible; a tampered artifact hash caught by both
the signature and the chain-link check.

**Diagram:** `schema-diagram.svg` / `schema-diagram.png` — the chain
(source listing → derivation listing → artifact + attestation) with the
three validation gates drawn as gates, in the visual family of the repo's
main diagram; field names match the schema file exactly, and the footer
carries the spike's real values.

![Listing schema diagram](schema-diagram.png)

## What remains open before this can speak to kill criterion #1

Kill criterion #1 fires when a bundled patched quantizer fails bit-exact
re-derivation **across x86 and arm64** on ≥ 8 of a top-10 test set. The spike
is one model, one architecture, one compiler build. Still owed, in order:

1. **Cross-architecture run** — the same recipe re-derived on arm64 (the
   paper's numbers drop from 7/8 to 5/8 there; expect the fight to be real).
   Needs an arm64 machine; none was available to this build.
2. **A quantizer that can express fp_contraction** — PR #25353 merged, or a
   carried patched build. Without it the recipe has a hole exactly where
   cross-machine divergence lives.
3. **The top-10 test set** — 0.5B was chosen to fit this VM (~6 GB RAM);
   the criterion is written against the models people actually download,
   and re-derivation cost at 7–8B is the published ~652 s-at-0.6B curve
   extrapolated, unmeasured.
4. **Independent receipts** — a second operator (or at minimum a second
   machine) re-deriving from the listing alone, which is also P2's reason
   to exist. The listing format supports it today; nobody has done it yet.
5. **Schema v0.2 item, noted so it is not silently dropped:** the fusion's
   layer-range addressing on terminal nodes (FUSION-GATE falsifier FF4) is
   **not** in v0.1. It belongs in before any Phase-2 shard talk, and P1 is
   where the misalignment it warns about would be found cheaply.

## Workspace map

- `SPIKE-REPORT.md` — this file
- `schema-diagram.svg` / `schema-diagram.png` — schema diagram
- `schema/` — schema, validator, tests, examples, generator
- `run-a/`, `run-b/` — the two derivations (F16 + Q8_0 + Q4_K_M each)
- `models/qwen2.5-0.5b/` — the pristine pinned source checkpoint
- `results/` — hash record, artifact facts, spike signing key (throwaway)
- `logs/` — convert/quantize logs for both runs
- `src/` — artifact-facts and diagram scripts; pinned llama.cpp tree
- `tools/` — llama.cpp b13171 release binaries; ggufpacker wheel (text-inspected only)
