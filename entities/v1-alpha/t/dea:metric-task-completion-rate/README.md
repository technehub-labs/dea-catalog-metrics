# dea:metric-task-completion-rate

Candidate Performance Metric record for **Task Completion Rate** (TCR) in the OpenDEAM Metric catalog.

## 1. Identity

- **Canonical id:** `dea:metric-task-completion-rate`
- **Name:** Task Completion Rate
- **Type:** Metric
- **Version:** 1.0.0
- **Lifecycle:** candidate
- **Short form:** TCR

## 2. Definition

Task Completion Rate (TCR) measures the proportion of eligible tasks attributed to a declared measurement subject (BusinessProcess, Actor, or Role) and due in a reporting period that reach the applicable acceptance state no later than their committed completion time. The subject-specific cohort is determined by explicit task assignment or attribution; a process-level result is never inferred or distributed to an Actor or Role. It is calculated as eligible tasks accepted by committed due time divided by eligible tasks due in the reporting period, expressed as a percentage. Higher values indicate more reliable execution against commitments when acceptance criteria and cohort rules remain consistent.

## Formula

```
TCR = (Eligible tasks attributed to subject S and accepted by committed due time / Eligible tasks attributed to subject S and due in the reporting period) × 100
```

## Unit

- **Unit reference:** `dea:unit-ratio-percent`
- **Unit:** percent

## Classification

- **Subject classification:** operations
- **Purpose classification:** performance, effectiveness
- **Scope classification:** process (task/process cohort context; not an exclusive subject restriction)
- **Directionality:** higher_is_better
- **Management significance:** operational, managerial
- **Measurable entity kind:** `dea:Actor` (primary dual-anchor subject)
- **Intended subjects:** `dea:Actor`, `dea:Role`, `dea:BusinessProcess`
- **Reputability tier:** emerging

## Subject attribution rules

- **BusinessProcess:** include tasks assigned to the measured BusinessProcess.
- **Actor:** include only tasks directly assigned or otherwise explicitly attributed to the measured Actor.
- **Role:** include tasks assigned to the measured Role, or attributed through an Actor's temporal `dea:fulfills` relationship valid for the task assignment or execution interval.
- Do not copy, divide, weight, or infer an Actor or Role result from a process-level aggregate.
- The task acceptance contract and subject-specific attribution rule must be disclosed and evidenced.

## Determination rules

- Count each eligible task once in the reporting cohort for the measured subject.
- Count a task in the numerator only when the applicable task acceptance criteria are satisfied by its committed due time.
- Exclude a task only when it is cancelled or withdrawn before its committed due time.
- Failed, abandoned, cancelled-after-due, and incomplete tasks remain in the denominator.
- Finalize the period only after the measurement implementation's disclosed acceptance and late-arrival window closes.
- If no eligible tasks are due in the period for the subject, report the metric as not computable, not zero or 100 percent.

## Attribution and limitations

The definition is informed by the UpBench completion-rate approach, which requires all critical and important rubric criteria to pass before a job is considered complete: https://www.upwork.com/static/webflow/assets/webflow-human-agent-productivity-index/upbench_paper_v6.pdf

Actor and Role results require explicit task attribution evidence. A BusinessProcess aggregate is not a substitute for a direct Actor or Role measurement.

## Provenance

- **Established by:** CR-MET-026 on 2026-12-23
- **Applicability amendment:** CR-MET-027 on 2026-12-23
- **Evidence:** UpBench, Human-Agent Productivity Index, section 5.2.1
