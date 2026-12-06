#!/usr/bin/env python3
"""Canonical admission wave for the metrics corpus (CR-MET-025).

Admits MECE-admissible candidates to `lifecycle_status: admitted`:

  1. Regenerates the readiness report (scripts/admission_readiness.py).
  2. Contested signatures (candidates sharing one MECE signature): the
     representative is the shortest id (tie-break alphabetical — the
     base concept name beats derived variants such as `-deep-dive`);
     the other members stay candidates (the axis model admits at most
     one record per signature).
  3. For every remaining candidate, the two admission blockers are
     closed by the documented rule tables (CR-MET-025 §Rules):
       - orientation_classification: first-match rule table over the
         record's own name/description text; the fallback is `lagging`
         (reports realized historical conditions). The matched rule id
         is recorded per record in metadata.orientation_basis.
       - measurement_nature_detail: a descriptive sentence rendered from
         the record's own measurement_nature and unit (the schema asks
         for a human-readable description of measurement_nature).
  4. metadata.established_by -> CR-MET-025; a change_history entry is
     appended; lifecycle_status -> admitted.
  5. Regenerates CATALOG.yaml and the readiness report; callers then run
     the full gate suite (gates 1-8) and pytest.
"""
import pathlib
import re
import subprocess
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
CR_ID = "CR-MET-025"
DATE = "2026-12-06"
REPORT = ROOT / "classifications" / "admission-readiness.yaml"

# --- rule table: orientation_classification (first match wins) -------------
ORIENTATION_RULES = [
    ("concurrent/real-time", re.compile(
        r"real[- ]?time|near.real.time|uptime|availability|latency|response time"
        r"|queue depth|concurren|session|in[- ]flight|heartbeat|current[- ]state")),
    ("leading/forward-looking", re.compile(
        r"forecast|project\w*|predict\w*|leading|pipeline|backlog|readiness score"
        r"|risk score|early warning|attrition risk|churn risk|coverage gap")),
    ("diagnostic/current-issue", re.compile(
        r"diagnos\w*|root.cause|anomal\w*|defect|error rate|incident|failure rate"
        r"|drift|rework|first.pass|escape")),
]
ORIENTATION_FALLBACK = "lagging"


def classify_orientation(name, description):
    text = f"{name} {description}".lower()
    for rule_id, pattern in ORIENTATION_RULES:
        if pattern.search(text):
            return rule_id.split("/")[0], rule_id
    return ORIENTATION_FALLBACK, "fallback/realized-conditions"


def nature_detail(m):
    nature = m.get("measurement_nature")
    unit = m.get("unit")
    if nature == "numeric":
        if unit == "percent":
            return "Numeric measurement expressed as a percentage."
        if unit:
            return f"Numeric measurement expressed in {unit}."
        return "Numeric measurement."
    return {
        "nominal": "Categorical (nominal) classification.",
        "ordinal": "Rank-ordered (ordinal) classification.",
        "boolean": "Boolean indicator.",
        "composite": "Composite measurement combining multiple inputs.",
    }.get(nature, "Numeric measurement.")


def main():
    # 1. fresh readiness report
    subprocess.run([sys.executable, str(ROOT / "scripts" / "admission_readiness.py")],
                   check=True, capture_output=True)
    report = yaml.safe_load(REPORT.read_text())

    # 2. contested signatures -> representative choice
    contested = [s for s in report["signatures"] if s.get("candidates", 0) > 1]
    blocked = set()
    for sig in contested:
        ids = sorted((r["id"] for r in sig["records"]),
                     key=lambda i: (len(i), i))
        blocked.update(ids[1:])
    print(f"contested signatures: {len(contested)}; "
          f"representatives: {len(contested)}; blocked: {len(blocked)}")

    sys.path.insert(0, str(ROOT / "scripts"))
    from _catalog import iter_record_yaml_paths  # noqa: E402

    changed = 0
    for path in iter_record_yaml_paths():
        doc = yaml.safe_load(path.read_text())
        if doc.get("lifecycle_status") != "candidate":
            continue
        if doc["id"] in blocked:
            continue
        orientation, basis = classify_orientation(
            doc.get("name", ""), doc.get("description", ""))
        doc["orientation_classification"] = orientation
        doc["measurement_nature_detail"] = nature_detail(doc)
        meta = doc["metadata"]
        meta["established_by"] = CR_ID
        meta.setdefault("change_history", []).append({
            "cr": CR_ID, "date": DATE,
            "change": "Admitted to canonical (orientation + measurement-nature detail per the CR-MET-025 rule tables)",
        })
        meta["orientation_basis"] = basis
        doc["lifecycle_status"] = "admitted"
        path.write_text(yaml.safe_dump(doc, sort_keys=False, width=100))
        changed += 1
    print(f"admitted {changed} candidates")

    # 5. regen catalog + readiness (report written via the script's --write flag)
    subprocess.run([sys.executable, str(ROOT / "scripts" / "regenerate_catalog.py")],
                   check=True)
    subprocess.run([sys.executable, str(ROOT / "scripts" / "admission_readiness.py"),
                    "--write"], check=True)
    after = yaml.safe_load(REPORT.read_text())
    print(f"after: admitted={after['admitted']} candidates={after['candidates']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
