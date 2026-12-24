# CR-MET-028 — Actor Utilization Metric Candidate

| Field | Value |
|---|---|
| CR id | CR-MET-028 |
| Status | Implemented (PR #24; post-merge qualification passed) |
| Owner / Author | Emmanuel A. Otchere |
| Reviewer | Emmanuel A. Otchere |
| Date | 2026-12-24 |
| Target repository | `technehub-labs/dea-catalog-metrics` |
| Depends on | CR-MET-025 (Actor measurement-subject eligibility); CR-MET-027 (consumer subject vocabulary and direct applicability); CR-MET-007/009 (applicability and dual-anchor contracts) |
| Related | dea-catalog-metrics #20; dea-metamodel #225 (runtime Measurement/Baseline/PerformanceTarget binding, separate) |

## 1. Objective

Add `dea:metric-actor-utilization` as a reusable, pre-admission Metric specification for measuring an Actor's capacity occupancy across the processes in which it performs work.

This is the remaining Actor-performance content item from dea-catalog-metrics issue #20. It is a cross-process Actor measure, not a BusinessProcess metric and not a role-level aggregate.

## 2. Normative decisions

### R1 — Direct Actor subject only

The Metric's primary measurable-entity anchor is `dea:Actor`. Its applicability declaration:

- MUST include `dea:Actor`.
- MUST exclude `dea:Role` and `dea:BusinessProcess` as direct measurement subjects.
- MUST NOT derive an Actor result by copying, dividing, weighting, or otherwise inferring from a process-level or Role-level aggregate.

The measured Actor may perform work across multiple BusinessProcesses. Process and task references may be retained as attribution dimensions, but the measured subject remains the Actor.

### R2 — Capacity-unit-time basis

The metric is:

`AU = (Occupied actor capacity-unit time / Available actor capacity-unit time) × 100`

A capacity unit is a declared, Actor-specific unit of concurrently usable execution capacity. Examples include one execution slot for an AI agent, one scheduled work slot for a human Actor, or a declared fractional share of capacity.

Capacity-unit time is the time integral of capacity units over the reporting period. Numerator and denominator MUST use the same capacity-unit definition, time basis, timezone, interval granularity, and reporting period.

The capacity basis is not assumed to be universal. Cross-Actor comparisons require equivalent capacity-unit semantics, concurrency models, and availability policies.

### R3 — Available capacity

Available actor capacity-unit time is derived from the Actor's declared effective-capacity schedule over the reporting period. The implementation MUST disclose:

- the Actor capacity model and any time-varying capacity;
- the availability calendar and timezone;
- planned and unplanned unavailability treatment;
- interval granularity and any fractional capacity allocation.

Capacity not eligible to accept work under the declared operating schedule is not available capacity. Availability exclusions MUST be consistently applied and evidenced.

### R4 — Occupied capacity

Occupied actor capacity-unit time includes capacity while work executes or holds a capacity unit unavailable to other work.

- Queue waiting and external waiting that do not reserve capacity are excluded.
- A capacity unit is counted at most once at an instant.
- Concurrent tasks are measured through the distinct or fractional capacity units they occupy, not by blindly summing overlapping task wall-clock durations.
- Work across multiple processes may contribute to the Actor's occupied capacity, provided the same Actor attribution and capacity accounting rules are applied.

### R5 — Overcommit and denominator semantics

- A positive denominator with zero occupied capacity yields a valid 0% result.
- If no available capacity-unit time exists during the reporting period, the result is not computable; zero MUST NOT be substituted.
- If measured occupied capacity exceeds the declared available capacity basis, preserve the result above 100% and flag overcommit or a capacity-model mismatch. Do not clip the result.
- The Metric measures occupancy, not work demand, throughput, productivity, availability, reliability, task success, quality, autonomy, cost, or queueing delay.

### R6 — Directionality and interpretation

Directionality is `target_band`. Higher utilization is not inherently better and MUST NOT be maximized without regard to resilience, queueing, quality, recovery capacity, or Actor sustainability. The operating band is context-dependent and must be governed by the consumer; this CR establishes no universal target or threshold.

### R7 — Distinction from existing records

This Metric is not a duplicate or rename of:

- `dea:metric-analyst-utilization-rate` (billable/project hours divided by total hours; workforce time-accounting interpretation);
- `dea:metric-agent-occupancy-rate` (contact-centre handle time divided by scheduled time);
- `dea:metric-asset-utilization-rate` (productive asset hours divided by available asset hours).

AU has a distinct Actor subject, cross-process scope, and capacity-unit-time basis capable of representing concurrent execution. It MUST NOT rewrite or silently broaden the existing records.

### R8 — Runtime boundary

This CR publishes a Metric specification only. Runtime `dea:Measurement`, `dea:Baseline`, and `dea:PerformanceTarget` records remain outside this catalogue and are tracked separately under dea-metamodel #225.

## 3. Candidate record

- **Canonical id:** `dea:metric-actor-utilization`
- **Name:** Actor Utilization
- **Short form:** AU
- **Lifecycle:** candidate
- **Reputability:** emerging
- **Measurable entity:** `dea:Actor`
- **Intended applicability:** `dea:Actor` only
- **Unit:** `dea:unit-ratio-percent`
- **Directionality:** `target_band`
- **Scope:** `individual_subject`

The record intentionally omits admission-only fields such as `subject_concept`, `measurement_nature`, and `orientation_classification`. No admission or industry-standard claim is made.

## 4. Evidence basis

- ETH Zurich, *Capacity, Work Center Efficiency, and Rated Capacity*, explains the relationship between capacity, availability, utilization, and actual load: https://opess.ethz.ch/course/section-14-1/14-1-1-capacity-work-centers-and-capacity-determination/
- TeamViewer, *How to Calculate Utilization for IT Resource Planning*, describes utilization as actual usage divided by available capacity using consistent units: https://www.teamviewer.com/en/insights/how-to-calculate-utilization/
- ISO 22400-2:2014, *Key Performance Indicators for Manufacturing Operations Management*, provides a work-unit and time-period operational KPI precedent: https://www.iteh.ai/catalog/standards/iso/8a9efc01-6c74-42a2-ad8f-ec19e84b48f0/iso-22400-2-2014

These references support the general capacity-utilization ratio and the need for explicit capacity/time bases. They do not define an Actor-specific or AI-agent capacity unit; the capacity-unit model is an explicit design choice of this candidate and must be supplied by each measurement implementation.

## 5. Acceptance criteria

1. The candidate exists at the CR-MET-024 id-derived path with YAML and matching README.
2. It remains lifecycle `candidate`, reputability `emerging`, and version `1.0.0`.
3. The schema-valid subject anchor is `dea:Actor`; applicability includes Actor and excludes Role and BusinessProcess.
4. The formula uses occupied and available capacity-unit time in the same unit and reporting period.
5. Concurrency, overlapping reservations, time-varying capacity, unavailability, zero denominator, and overcommit semantics are explicit.
6. The README distinguishes this candidate from Analyst Utilization Rate, Agent Occupancy Rate, and Asset Utilization Rate.
7. `CATALOG.yaml`, admission-readiness, and relevant projections are current.
8. The full repository gate suite, seed fidelity, pytest, allocation validation, and post-merge workflows pass.
9. Issue #20 remains open until the requested Actor Utilization candidate is merged and qualified.

## 6. Explicit exclusions

- No Role-level or BusinessProcess-level direct applicability.
- No automatic inference from process/Role aggregates.
- No universal capacity unit, utilization target, or benchmark threshold.
- No runtime Measurement, Baseline, or PerformanceTarget records.
- No admission or industry-standard claim.
- No changes to the existing Analyst, Agent Occupancy, or Asset Utilization Metric records.


## 7. Merge and qualification record

PR #24 merged on 2026-12-24 as commit `2d5ea6928b2c366cfea567b4bc60530fb1c5f71e`. The post-merge `validate-allocation` workflow (run [#51480849125](https://github.com/technehub-labs/dea-catalog-metrics/actions/runs/51480849125)) and `validate-metrics` workflow (run [#51480849200](https://github.com/technehub-labs/dea-catalog-metrics/actions/runs/51480849200)) both completed successfully against that merge commit. Catalogue regeneration/currentness, seed fidelity, coverage and reconciliation projections, Gates 1–8, pytest, and allocation validation all passed.

The candidate remains lifecycle `candidate`, reputability `emerging`, and version `1.0.0`. Merge and technical qualification do not constitute Metric admission or establish a benchmark.
