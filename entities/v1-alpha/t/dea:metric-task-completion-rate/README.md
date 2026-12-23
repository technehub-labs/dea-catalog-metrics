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

Task Completion Rate (TCR) measures the proportion of eligible tasks assigned to a BusinessProcess and due in a reporting period that reach the process's defined acceptance state no later than their committed completion time. It is calculated as accepted eligible tasks completed by their committed due time divided by eligible tasks due in the reporting period, expressed as a percentage. Higher values indicate more reliable execution against commitments, provided the acceptance criteria and task cohort remain consistent.

## Formula

```
TCR = (Eligible tasks accepted by committed due time / Eligible tasks due in the reporting period) × 100
```

## Unit

- **Unit reference:** `dea:unit-ratio-percent`
- **Unit:** percent

## Classification

- **Subject classification:** operations
- **Purpose classification:** performance, effectiveness
- **Scope classification:** process
- **Directionality:** higher_is_better
- **Management significance:** operational, managerial
- **Measurable entity kind:** `dea:BusinessProcess`
- **Reputability tier:** emerging

## Determination rules

- Count each eligible task once, in the cohort whose committed due time falls within the reporting period.
- Count a task in the numerator only when the process's declared acceptance criteria are satisfied by its committed due time.
- Exclude a task only when it is cancelled or withdrawn before its committed due time.
- Failed, abandoned, cancelled-after-due, and incomplete tasks remain in the denominator.
- Finalize the period only after the measurement implementation's disclosed acceptance and late-arrival window closes.
- If no eligible tasks are due in the period, report the metric as not computable, not zero or 100 percent.

## Attribution and limitations

The definition is informed by the UpBench completion-rate approach, which requires all critical and important rubric criteria to pass before a job is considered complete: https://www.upwork.com/static/webflow/assets/webflow-human-agent-productivity-index/upbench_paper_v6.pdf

The measured BusinessProcess owns the task cohort and acceptance contract. This Metric does not itself define universal acceptance criteria, assess quality beyond those criteria, or attribute a process result to an Actor or Role.

## Provenance

- **Established by:** CR-MET-026 on 2026-12-23
- **Evidence:** UpBench, Human-Agent Productivity Index, section 5.2.1
