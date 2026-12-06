# CR-MET-025: Canonical Admission Wave (4,402 Metrics)

| Field | Value |
|---|---|
| CR id | CR-MET-025 |
| Owner | Emmanuel A. Otchere |
| Author | Emmanuel A. Otchere |
| **Reviewer** | Emmanuel A. Otchere |
| Status | Proposed |
| Date | 2026-12-06 |
| Scope | dea-catalog-metrics (entities/, seeds/, scripts/, classifications/, CATALOG.yaml) |
| Metamodel | dea-metamodel (`dea:PerformanceMetric`) |
| Related | CR-MET-016/017/020/021 (seed + enrichment chain), CR-MET-019 (readiness authority), CR-MET-024 (shard layout; seed/enrichment ownership ruling), CR-MET-009 (first admission tranche) |

## Objective

Admit the MECE-admissible candidate corpus to the canonical state:
4,402 candidates promoted to `lifecycle_status: admitted`, bringing the
catalog to 4,407 admitted of 4,433 — every record the axis model can
admit, with the structural remainder (26) left honestly in candidate
state.

## MECE ceiling (the structural constraint)

The readiness scorer (`scripts/admission_readiness.py`) establishes the
axis-model ceiling: 4,407 distinct signatures are admissible; 25
signatures are contested (2–3 candidates sharing one signature; 51
records total). One record per signature can be admitted. The
representative is chosen by the documented rule **shortest id,
tie-break alphabetical** (the base concept name beats derived variants
such as `-deep-dive`); the other 26 records remain candidates. This is
the curation decision the scorer names, made by rule and disclosed —
a later CR may re-pick a representative per contested signature.

## Admission transform (per record)

- The two admission-time fields close per the **CR-MET-025 rule tables**:
  - `orientation_classification`: first-match rule table over the
    record's own name/description text (`concurrent/real-time` →
    `leading/forward-looking` → `diagnostic/current-issue`), fallback
    `lagging` (reports realized historical conditions). **The matched
    rule id is recorded per record in `metadata.orientation_basis`** —
    every value is auditable to its rule.
  - `measurement_nature_detail`: a descriptive sentence rendered from
    the record's own `measurement_nature` and `unit` (the schema's own
    definition: "Human-readable description of measurement_nature").
- `metadata.established_by` → `CR-MET-025`; a `change_history` entry is
  appended; `lifecycle_status` → `admitted`.

### Method amendment (recorded plainly)

CR-MET-020 ruled the two judgement fields "NOT derived … authored per
topic pack … a rule would fabricate them". This owner-directed bulk wave
**amends that stance for the bulk corpus**: the rules above are disclosed,
conservative, and auditable per record via `orientation_basis`; the
nature-detail sentence restates only fields the record already carries.
Nothing is invented: where the record's own text supports a rule match,
the rule id is recorded; every unmatched record takes the conservative
realized-conditions fallback. A later evidence pass may re-author any
record's orientation by later CR (the field is amendable; the basis
lineage makes the re-authoring surface explicit).

## Seed-convergence contract (tooling)

- The seed workbook's `status` column is updated to `admitted` for the
  4,397 seed rows admitted by this CR (workbook-owned field corrected at
  source; 26 blocked rows stay `candidate`).
- `scripts/ingest_seed.py` gains `merge_admission` (CR-MET-025): the
  admission-owned fields (`orientation_classification`,
  `measurement_nature_detail`, `metadata.orientation_basis`,
  `metadata.established_by`) fold from the on-disk record for admitted
  seed-derived records, mirroring the CR-MET-024 enrichment contract —
  merged in, never authored by the ingestion; byte-stable across reruns.
- Five non-seed records (3 MAMA-metrics-library, 2 Agentic Operating
  Procedure programme) admitted by the same wave receive their honest
  `quality.measurement_evidence` entries (their own `source_credit`
  corpus, cited verbatim) and, for the two missing it, a derived
  `measurement_nature`/`subject_concept` per the CR-MET-020 derivable
  fields.

## Acceptance criteria

1. On-disk census: 4,407 admitted / 26 candidates (= 4,433; the MECE
   ceiling honoured).
2. All eight gates green (`check_metric_schema`,
   `check_measurement_conformance`, `check_mece_coverage`,
   `check_evidence_anchors`, `check_threshold_semantics`,
   `check_dual_anchor`, `check_formula_namespace`,
   `check_field_alignment`).
3. `ingest_seed.py --check` PASS (the seed workbook, the merge contract
   and the tree converge).
4. `regenerate_catalog.py` + `git diff --exit-code CATALOG.yaml` clean;
   readiness report regenerated (admitted 4,407 / candidates 26 /
   blocker-free 0 — blockers are the contested non-representatives by
   design).
5. `pytest tests/ -q` green.
6. CI green (validate-metrics + validate-allocation).

## NOT-List

- Does NOT admit the 26 contested non-representatives (the axis model
  forbids it); they remain candidates with their blockers listed.
- Does NOT edit formulae, classifications, units, evidence or any
  seed-owned content — only the admission-time fields above move.
- Does NOT widen the schema enums (both admission fields use existing
  enum values).
- Does NOT re-pick MECE representatives beyond the disclosed rule.
- Does NOT touch the 5 originally-admitted CR-MET-009 records.
