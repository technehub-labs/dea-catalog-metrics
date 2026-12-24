# CR-MET-027 — Direct Actor and Role Applicability for Task Performance Metrics

| Field | Value |
|---|---|
| CR id | CR-MET-027 |
| Status | Implemented (PR #23; post-merge qualification passed) |
| Owner / Author | Emmanuel A. Otchere |
| Reviewer | Emmanuel A. Otchere |
| Date | 2026-12-23 |
| Target repository | `technehub-labs/dea-catalog-metrics` |
| Depends on | CR-MET-025 (Actor/Role measurement-subject eligibility); CR-MET-026 (candidate Metric identities); CR-MET-007/009 (applicability and dual-anchor contracts) |
| Related | dea-catalog-metrics #20; dea-metamodel #224 (implemented by PR #227); dea-metamodel #225 (runtime measurement binding, separate) |

## 1. Objective

Adopt the Actor/Role measurement-subject eligibility established by dea-metamodel CR-MET-025 for the two candidate Metric identities introduced by CR-MET-026:

- `dea:metric-task-completion-rate`
- `dea:metric-cost-per-task`

The change makes direct Actor and Role measurement applicability explicit while retaining BusinessProcess applicability. It does not infer Actor or Role performance from an aggregate process result.

## 2. Normative decisions

### R1 — Supported subject vocabulary

The Metric catalogue's supported measurable-entity vocabulary is extended from the 16 CR-MET-007 types to the 18 types accepted by the metamodel after CR-MET-025: `dea:Actor` and `dea:Role`.

The schema's `measurable_entity_kind` anchor and the `applicability.intended_subjects` / `applicability.excluded_subjects` references MUST use this 18-type vocabulary. The metamodel remains authoritative for whether a subject can be measured.

### R2 — Existing Metric identities are retained

No new Metric identity is created for the Actor/Role forms. Both existing records remain version `1.0.0`, lifecycle `candidate`, and reputability `emerging`.

For this actor-performance tranche:
- `measurable_entity_kind` is `dea:Actor`, the primary dual-anchor subject.
- `applicability.intended_subjects` contains `dea:Actor`, `dea:Role`, and `dea:BusinessProcess`.
- Existing process context and task acceptance semantics remain explicit.

The retained `scope_classification: process` classifies the task/process cohort context inherited from CR-MET-026; it does not restrict the direct measurement subject to BusinessProcess. Direct Actor and Role subjects are governed by the 18-type subject vocabulary and the explicit `applicability.intended_subjects` declaration above. The Metric is calculated separately for each subject S under its own evidenced cohort and attribution rule.

This does not admit either Metric or establish an industry standard.

### R3 — Subject-specific task cohort

For a measurement subject S, the eligible task cohort MUST be explicitly attributable to S:

- **BusinessProcess:** tasks assigned to the measured BusinessProcess.
- **Actor:** tasks explicitly assigned to, or otherwise directly attributed to, the measured Actor under an evidenced assignment rule.
- **Role:** tasks explicitly assigned to the measured Role, or attributed through an Actor's `dea:fulfills` relationship where that temporal relationship is valid for the task assignment/execution interval.

The measurement implementation MUST identify the subject reference and cohort rule. A process-level aggregate MUST NOT be copied, divided, weighted, or otherwise inferred into Actor or Role results. If direct attribution evidence is absent or ambiguous, the subject-specific result is not computable.

### R4 — Task Completion Rate

The subject-relative formula is:

`TCR = (Eligible tasks attributed to subject S and accepted by committed due time / Eligible tasks attributed to subject S and due in the reporting period) × 100`

Acceptance is determined by the task's declared acceptance contract in its BusinessProcess context. The numerator, denominator, cancellation rules, reporting-period finalization window, and zero-denominator semantics from CR-MET-026 remain in force.

### R5 — Cost per Task

The subject-relative formula is:

`CPT = Total attributable cost of tasks attributed to subject S / Accepted completed tasks attributed to subject S`

The cost boundary includes successful and unsuccessful attempts, retries, tools, infrastructure, platform operations, human oversight, escalation, correction, and rework. Shared costs require a disclosed allocation method; cost categories MUST remain mutually exclusive. Actor, Role, and BusinessProcess views are separate subject views and MUST NOT be summed as though they were disjoint cost pools. If attribution cannot be established, the result is not computable.

### R6 — Runtime boundary

This CR changes Metric specifications and catalogue conformance only. It does not create runtime `dea:Measurement`, `dea:Baseline`, or `dea:PerformanceTarget` records and does not bind those entities to a catalogue. That remains separate under dea-metamodel #225.

### R7 — Actor Utilization remains separate

Actor Utilization is not added by this CR. It is a cross-process capacity measure requiring its own capacity basis, availability denominator, and attribution rules. Its candidate specification will be handled separately; it is no longer blocked by the metamodel subject-eligibility gap.

## 3. Consumer implementation

1. Extend the catalogue schema's measurable-entity and applicability subject enums to the metamodel's 18 eligible subject types.
2. Align the dual-anchor validator with the 18-type vocabulary.
3. Update both candidate records with Actor as the primary anchor and explicit Actor, Role, and BusinessProcess intended subjects.
4. Make formula inputs and validation rules subject-relative and require explicit subject attribution.
5. Update each record README and the generated `CATALOG.yaml` description projection.
6. Add conformance tests proving the supported vocabulary, explicit applicability, and no process-to-Actor/Role inference.

## 4. Acceptance criteria

1. The schema accepts all and only the 18 currently eligible measurement-subject types in the relevant subject fields.
2. Both Metric records remain candidate and emerging, with unchanged canonical IDs and versions.
3. Both records identify Actor as the primary measurable-entity anchor and declare Actor, Role, and BusinessProcess as intended subjects.
4. Both formulas and their determination rules define subject-specific cohorts and require explicit attribution.
5. No process aggregate is represented as an Actor or Role result without direct attribution evidence.
6. The record READMEs match the YAML definitions and explain the Actor/Role attribution boundary.
7. `CATALOG.yaml` is current; admission-readiness and subject-concept projections remain unchanged unless the generator demonstrates otherwise.
8. All repository gates, seed-fidelity checks, pytest, and post-merge CI pass.

## 5. Explicit exclusions

- No new Metric IDs or versions are introduced.
- No Metric is admitted or promoted to an industry-standard status.
- No Actor Utilization Metric is authored.
- No runtime Measurement, Baseline, or PerformanceTarget record is created.
- No result is inferred from a process aggregate to an Actor or Role.
- No change is made to the metamodel's normative subject vocabulary; CR-MET-025 already established that vocabulary.


## 7. Post-merge verification

PR #23 merged on 2026-12-24 as commit `c8e528ffadc22d57c4026d11978374491f86b77a`. The post-merge `validate-allocation` workflow and `validate-metrics` workflow both completed successfully on that merge commit.

The consumer catalogue now accepts direct Actor and Role applicability for the two CR-MET-026 task-performance candidate identities. Actor Utilization remains a separate cross-process candidate specification under CR-MET-028; it is not part of this CR.
