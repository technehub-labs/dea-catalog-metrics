# dea:metric-actor-utilization

Candidate Performance Metric record for **Actor Utilization** (AU) in the OpenDEAM Metric catalog.

## 1. Identity

- **Canonical id:** `dea:metric-actor-utilization`
- **Name:** Actor Utilization
- **Type:** Metric
- **Version:** 1.0.0
- **Lifecycle:** candidate
- **Short form:** AU
- **Primary subject:** `dea:Actor`
- **Intended applicability:** `dea:Actor` only

## 2. Definition

Actor Utilization (AU) measures the proportion of an Actor's declared available execution capacity that is occupied by assigned work during a reporting period. It is calculated as occupied actor capacity-unit time divided by available actor capacity-unit time, expressed as a percentage. Capacity-unit time integrates the Actor's time-varying usable capacity over the period; occupied capacity is counted only while work executes or holds a capacity unit unavailable to other work. The capacity basis, availability calendar, concurrency model, reservation policy, and attribution rules must be disclosed. The metric is Actor-scoped across processes and does not infer utilization from process aggregates. An agreed target band, rather than maximization, is used to interpret the result.

## 3. Formula

```
AU = (Occupied actor capacity-unit time / Available actor capacity-unit time) × 100
```

Both inputs are measured in the same capacity-unit-time basis over the same reporting period. Capacity-unit time is the time integral of the number or fractional share of capacity units.

## 4. Capacity basis and determination

### 4.1 Define the Actor's capacity unit

Before calculating AU, the measurement implementation must declare what one capacity unit means for the measured Actor. Examples include:

- One concurrently usable execution slot for an AI agent.
- One scheduled work slot for a human Actor.
- A fractional share of a defined execution capacity where work can consume less than one full unit.

The unit is Actor-specific. A percentage for one Actor is not directly comparable with another Actor unless their capacity-unit semantics, concurrency model, and availability policy are equivalent.

### 4.2 Available capacity-unit time

Integrate the Actor's declared effective capacity over the reporting period:

```
Available capacity-unit time = Σ (available capacity units in interval × interval duration)
```

The availability calendar, capacity changes, timezone, interval granularity, and treatment of planned and unplanned unavailable intervals must be disclosed. Capacity that is not eligible to accept work under the declared operating schedule is not available capacity.

### 4.3 Occupied capacity-unit time

Integrate the capacity units occupied by work:

```
Occupied capacity-unit time = Σ (occupied capacity units in interval × interval duration)
```

Count capacity while work executes or holds a capacity unit unavailable to other work. Queue waiting and external waiting that do not reserve capacity are excluded. A capacity unit can be counted at most once at an instant. Concurrent work is represented by the number or fractional share of distinct capacity units it occupies, not by blindly summing overlapping task wall-clock durations.

### 4.4 Interpretation

- A positive available-capacity denominator and zero occupied capacity produce a valid 0% result.
- If no available capacity-unit time exists in the period, AU is not computable.
- A result above 100% must be preserved and flagged as overcommit or a capacity-model mismatch; it must not be clipped.
- AU is a capacity-occupancy measure, not a task-success, quality, throughput, autonomy, cost, availability, or queueing metric.
- Utilization is managed to an agreed operating band. Higher is not inherently better: sustained saturation can reduce resilience, increase queueing, and constrain recovery capacity.

## 5. Subject boundary

AU is directly applicable to one `dea:Actor` across the processes in which that Actor performs work. It is not directly applicable to `dea:Role` or `dea:BusinessProcess`.

- The same Actor may perform work across many processes; the measurement cohort remains Actor-scoped.
- Process names and task references may be retained as attribution dimensions, but process-level aggregates cannot be copied, divided, or inferred into an Actor result.
- A Role may describe the Actor's function, but Role-level capacity is a different aggregation and is not this Metric.
- Runtime Measurement, Baseline, and PerformanceTarget records remain outside this catalogue and are tracked separately under dea-metamodel #225.

## 6. Distinction from existing utilization metrics

This candidate is deliberately not a duplicate of:

- **Analyst Utilization Rate** (`dea:metric-analyst-utilization-rate`): billable or project hours divided by total hours, with a workforce/time-accounting interpretation and a BusinessProcess anchor.
- **Agent Occupancy Rate** (`dea:metric-agent-occupancy-rate`): contact-centre handle time divided by scheduled time, with a contact-centre occupancy interpretation and a BusinessProcess anchor.
- **Asset Utilization Rate** (`dea:metric-asset-utilization-rate`): productive asset hours divided by available asset hours, with an asset/maintenance context.

AU uses a declared Actor-specific capacity-unit-time basis that can represent concurrent execution slots and cross-process work. It does not reuse those metrics' denominators or reinterpret their existing records.

## 7. Evidence and limitations

The operations-management references support the generic ratio structure and the need to distinguish capacity, availability, and utilization. They do not define an Actor-specific or AI-agent capacity unit; this CR makes that modelling choice explicit and leaves the capacity basis to the measurement implementation.

- ETH Zurich, *Capacity, Work Center Efficiency, and Rated Capacity*: https://opess.ethz.ch/course/section-14-1/14-1-1-capacity-work-centers-and-capacity-determination/
- TeamViewer, *How to Calculate Utilization for IT Resource Planning*: https://www.teamviewer.com/en/insights/how-to-calculate-utilization/
- ISO 22400-2:2014, *Key Performance Indicators for Manufacturing Operations Management*: https://www.iteh.ai/catalog/standards/iso/8a9efc01-6c74-42a2-ad8f-ec19e84b48f0/iso-22400-2-2014

Known limitations include Actor-specific capacity-unit semantics, telemetry and attribution quality, and the context-dependent nature of the target band. Percentages must not be treated as cross-Actor comparable without a compatible capacity basis.

## 8. Provenance

- **Established by:** CR-MET-028 on 2026-12-24
- **Lifecycle:** candidate; no admission or industry-standard claim is made.
