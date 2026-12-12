#!/usr/bin/env python3
"""Validator tests for the SLEEVECAST listing schema.

Run: venv/bin/python schema/test_validate.py
Prints one PASS/FAIL line per case; exit 1 if any case fails.
"""
import copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate import (phase1_admissible, validate_listing, verify_signature)

EX = Path(__file__).resolve().parent / "examples"
source = json.loads((EX / "source-qwen2.5-0.5b.json").read_text())
deriv_q8 = json.loads((EX / "derivation-qwen2.5-0.5b-q8_0.json").read_text())
deriv_q4 = json.loads((EX / "derivation-qwen2.5-0.5b-q4_k_m.json").read_text())

results = []


def case(name: str, ok: bool) -> None:
    results.append((name, ok))
    print(("PASS" if ok else "FAIL"), "-", name)


# 1-3. The real worked examples validate, and their signatures verify.
case("example source listing validates", validate_listing(source) == [])
case("example derivation Q8_0 validates", validate_listing(deriv_q8) == [])
case("example derivation Q4_K_M validates", validate_listing(deriv_q4) == [])
case("example derivation Q8_0 signature verifies", verify_signature(deriv_q8))
case("example source signature verifies", verify_signature(source))

# 4. Unknown license class is NOT LISTABLE: the enum has no 'unknown'.
bad = copy.deepcopy(source)
bad["source"]["license_class"] = "unknown"
case("license_class 'unknown' rejected (not listable)", validate_listing(bad) != [])

# 5. A class string nobody defined is likewise rejected.
bad = copy.deepcopy(deriv_q8)
bad["source_ref"]["license_class"] = "apache-3.0-fictional"
case("undefined license class rejected", validate_listing(bad) != [])

# 6-7. A derivation listing missing a step fails validation.
bad = copy.deepcopy(deriv_q8)
del bad["steps"]["quant"]
case("derivation missing quant step rejected", validate_listing(bad) != [])
bad = copy.deepcopy(deriv_q8)
del bad["steps"]["convert"]
case("derivation missing convert step rejected", validate_listing(bad) != [])

# 8. 'independently-re-derived' demands receipts >= 1.
bad = copy.deepcopy(deriv_q8)
bad["attestation"] = {"status": "independently-re-derived", "receipts": 0}
case("independently-re-derived with 0 receipts rejected", validate_listing(bad) != [])
good = copy.deepcopy(deriv_q8)
good["attestation"] = {"status": "independently-re-derived", "receipts": 2}
case("independently-re-derived with 2 receipts validates (chain still links)",
     validate_listing(good) == [])

# 9. Admission policy is a separate layer from validity (F6 as decided).
llama = copy.deepcopy(deriv_q8)
llama["source_ref"]["license_class"] = "llama-community"
ok_schema = validate_listing(llama) == []
ok_adm, _ = phase1_admissible(llama)
case("llama-community listing is schema-valid but NOT Phase-1 admissible",
     ok_schema and not ok_adm)
ok_adm, _ = phase1_admissible(deriv_q8)
case("apache-2.0 derivation is Phase-1 admissible", ok_adm)
gated = copy.deepcopy(source)
gated["source"]["license_class"] = "gated-restricted"
ok_adm, _ = phase1_admissible(gated)
case("gated-restricted is never admissible", not ok_adm)

# 10. Tampering breaks the signature, and a broken chain link is caught.
bad = copy.deepcopy(deriv_q8)
bad["artifact"]["sha256"] = "0" * 64
case("tampered artifact hash fails signature verification",
     not verify_signature(bad))
case("tampered artifact hash fails consistency (chain link)",
     validate_listing(bad) != [])

failed = [n for n, ok in results if not ok]
print(f"\n{len(results) - len(failed)}/{len(results)} passed")
sys.exit(1 if failed else 0)
