#!/usr/bin/env python3
"""SLEEVECAST listing validator.

Three layers, kept separate on purpose:
  1. Schema validity  -- jsonschema (draft 2020-12) against
     sleevecast-listing.schema.json. A listing that fails here is NOT
     LISTABLE at all. Unknown license classes fail here, because the
     license_class enum has no 'unknown' value (Darell, 2026-12-12).
  2. Consistency      -- cross-field equalities the schema cannot express:
     the chain must actually link (quant input == convert output,
     quant output == artifact hash, tier agreement).
  3. Admission policy -- Phase 1 admits permissive license classes only
     (Fork F6 as decided 2026-12-12). A listing can be schema-valid and
     still not be Phase-1 admissible (e.g. llama-community: Phase 2).

Plus signature verification (Ed25519 over the canonical JSON of the
listing with the signature object removed).

CLI: validate.py LISTING.json [--phase1] [--verify-signature]
Exit 0 = valid (and, with --phase1, admissible). Exit 1 = not.
"""
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

SCHEMA_PATH = Path(__file__).resolve().parent / "sleevecast-listing.schema.json"
_validator = Draft202012Validator(json.loads(SCHEMA_PATH.read_text()))

PERMISSIVE_CLASSES = {
    "apache-2.0", "mit", "bsd-2-clause", "bsd-3-clause", "isc",
    "mpl-2.0", "other-permissive",
}
NEVER_ADMITTED = {"gated-restricted"}


def canonical_bytes(doc: dict) -> bytes:
    body = {k: v for k, v in doc.items() if k != "signature"}
    return json.dumps(body, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode("utf-8")


def schema_errors(doc: dict) -> list[str]:
    return [f"{list(e.absolute_path)}: {e.message}"
            for e in sorted(_validator.iter_errors(doc),
                            key=lambda e: list(e.absolute_path))]


def consistency_errors(doc: dict) -> list[str]:
    errs = []
    if doc.get("listing_type") != "derivation":
        return errs
    conv, quant, art = doc["steps"]["convert"], doc["steps"]["quant"], doc["artifact"]
    if quant["input_sha256"] != conv["output_sha256"]:
        errs.append("quant.input_sha256 != convert.output_sha256 (chain does not link)")
    if quant["output_sha256"] != art["sha256"]:
        errs.append("quant.output_sha256 != artifact.sha256")
    if quant["tier"] != art["tier_label"]:
        errs.append("quant.tier != artifact.tier_label")
    if conv["input_sha256"] != doc["source_ref"]["checkpoint_sha256"]:
        errs.append("convert.input_sha256 != source_ref.checkpoint_sha256")
    return errs


def validate_listing(doc: dict) -> list[str]:
    """Schema + consistency. Empty list = a listable listing."""
    errs = schema_errors(doc)
    if errs:
        return errs
    return consistency_errors(doc)


def license_class_of(doc: dict) -> str | None:
    if doc.get("listing_type") == "source":
        return doc["source"]["license_class"]
    if doc.get("listing_type") == "derivation":
        return doc["source_ref"]["license_class"]
    return None


def phase1_admissible(doc: dict) -> tuple[bool, str]:
    lc = license_class_of(doc)
    if lc is None:
        return False, "no license_class found"
    if lc in NEVER_ADMITTED:
        return False, f"license_class {lc!r} is never admitted"
    if lc in PERMISSIVE_CLASSES:
        return True, f"license_class {lc!r} is permissive (Phase 1)"
    return False, f"license_class {lc!r} is a community class: Phase 2 only (F6, decided 2026-12-12)"


def verify_signature(doc: dict) -> bool:
    import base64
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
    key_block = doc.get("publisher_key") or doc.get("quantizer_key")
    if not key_block or "signature" not in doc:
        return False
    pub = Ed25519PublicKey.from_public_bytes(base64.b64decode(key_block["public_key"]))
    try:
        pub.verify(base64.b64decode(doc["signature"]["value"]), canonical_bytes(doc))
        return True
    except Exception:
        return False


def main(argv: list[str]) -> int:
    args = [a for a in argv[1:] if not a.startswith("--")]
    flags = {a for a in argv[1:] if a.startswith("--")}
    if len(args) != 1:
        print(__doc__)
        return 2
    doc = json.loads(Path(args[0]).read_text())
    errs = validate_listing(doc)
    if errs:
        print("INVALID (not listable):")
        for e in errs:
            print(" -", e)
        return 1
    print("schema+consistency: VALID")
    if "--verify-signature" in flags:
        ok = verify_signature(doc)
        print("signature:", "VERIFIED" if ok else "FAILED")
        if not ok:
            return 1
    if "--phase1" in flags:
        ok, why = phase1_admissible(doc)
        print("phase-1 admission:", ("ADMISSIBLE — " if ok else "NOT ADMISSIBLE — ") + why)
        if not ok:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
