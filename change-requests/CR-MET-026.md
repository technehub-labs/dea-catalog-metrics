# CR-MET-026 — Actor-Performance Metric Candidate Specifications

| Field | Value |
|---|---|
| CR id | CR-MET-026 |
| Status | Implemented (PR #22; initial process-level tranche) |
| Owner / Author | Emmanuel A. Otchere |
| Reviewer | Emmanuel A. Otchere |
| Date | 2026-12-23 |
| Target repository | `technehub-labs/dea-catalog-metrics` |
| Depends on | CR-MET-001/002/003/005/007/009/014/015/020/024/025 |
| Related | dea-catalog-metrics #20; dea-metamodel CR-MET-025 / PR #227 (Actor/Role measurement subjects); #225 (runtime Measurement/Baseline/PerformanceTarget binding); CR-MET-027 (Metric consumer applicability adoption) |

## 1. Objective

Add two reusable, pre-admission Metric specifications requested by the Actor performance-operations programme:

- `dea:metric-task-completion-rate`
- `dea:metric-cost-per-task`

Both are candidate records, not admitted metrics. Their current measurable subject is `dea:BusinessProcess`. The specifications describe process-level performance and must not be presented as direct Actor- or Role-level measurements.

## 2. Scope and subject boundary

### R1 — Process-level subject only

Both candidates use `measurable_entity_kind: dea:BusinessProcess` and process scope. At this CR's initial landing, the consumer catalogue still used the 16-type CR-MET-007 vocabulary. The metamodel subsequently added `dea:Actor` and `dea:Role` under CR-MET-025 / PR #227. This CR's first tranche remains process-anchored; it does not itself implement the later consumer adoption.

### R2 — Actor/Role applicability is a later, conditional amendment

The metamodel prerequisite is now implemented by CR-MET-025 / PR #227. The subsequent consumer adoption is governed separately by CR-MET-027. That change must distinguish direct Actor/Role measurement from process-level measurement; no automatic inference from a process result to an Actor or Role result is permitted.

### R3 — Actor Utilization remains deferred

Actor Utilization is not authored in this tranche. It is a cross-process capacity measure and has no valid single BusinessProcess subject. CR-MET-025 has since established Actor/Role measurement-subject eligibility; Actor Utilization now requires a separate capacity-basis, availability-denominator, and attribution specification.

### R4 — Runtime records remain out of scope

This catalogue publishes Metric specifications only. Runtime Measurement observations and Baseline/PerformanceTarget governance records are not added here; the proposed binding and governed home are tracked separately in dea-metamodel #225.

## 3. Candidate definitions

### 3.1 Task Completion Rate

**Definition.** The proportion of eligible tasks assigned to a BusinessProcess and due in a reporting period that reach the defined acceptance state no later than their committed completion time.

**Formula.**

`TCR = (Eligible tasks accepted by committed due time / Eligible tasks due in the reporting period) × 100`

The denominator is the cohort of eligible tasks whose committed due time falls within the reporting period. Tasks cancelled or withdrawn before their committed due time are excluded; tasks cancelled, abandoned, failed, or still incomplete at the due time remain in the denominator and do not count as completed. Each task is counted once. Acceptance must be determined by the process's declared completion/quality criteria, not merely by an agent emitting an output. A reporting-period result is finalized only after the applicable acceptance/late-arrival window has closed; that window must be disclosed by the measurement implementation. If no eligible tasks are due in the period, the rate is not computable and must not be represented as zero or 100 percent.

**Interpretation.** Higher is better, subject to a stable acceptance contract. The metric does not measure quality beyond the acceptance criteria, cycle time among successful tasks, autonomy, or Actor attribution.

### 3.2 Cost per Task

**Definition.** The fully attributed cost of executing an eligible BusinessProcess task cohort, divided by the number of tasks in that cohort accepted as complete under the process's declared acceptance criteria.

**Formula.**

`CPT = Total attributable cost of the task cohort / Accepted completed tasks in the cohort`

The numerator includes costs incurred by successful and unsuccessful attempts needed to process the cohort: model/inference, retrieval and tool calls, execution infrastructure, orchestration/platform operations, retries and failure recovery, human review/approval, escalation, correction and rework. Shared or fixed costs may be included only through a disclosed and consistently applied allocation method. Cost categories must be mutually exclusive to prevent double counting. The denominator counts accepted tasks once; failed, abandoned, or rejected tasks contribute cost but not completed-task volume. Currency and cost boundary must be held consistent for comparisons. If no tasks in the cohort are accepted as complete, CPT is not computable; report total cohort cost and accepted-task count separately rather than substituting zero or infinity.

**Interpretation.** Lower is better only when the task definition, acceptance contract, cost boundary, allocation policy, and reporting cohort remain comparable. This is not token cost, cost per invocation, or a direct measure of Actor efficiency.

## 4. Classification and dual-anchor treatment

Both candidates are classified under the operations subject area, with process scope and a BusinessProcess measurable-entity anchor. Task Completion Rate is a performance/effectiveness measure with higher-is-better directionality. Cost per Task is an efficiency measure with lower-is-better directionality. Both are assigned the `emerging` reputability tier because this CR proposes reusable specifications; it does not claim an industry-standard definition.

Candidate lifecycle status remains `candidate`. Candidate dual-anchor fields are informational and do not constitute admission. Orientation and admission-time semantic fields are not fabricated in this CR.

## 5. Evidence basis

- UpBench's published evaluation paper defines completion rate in terms of jobs satisfying the required rubric criteria, supporting the acceptance-based rather than output-emission definition: https://www.upwork.com/static/webflow/assets/webflow-human-agent-productivity-index/upbench_paper_v6.pdf
- Google Cloud's 2026 unit-economics guidance defines cost per successful task using total spend divided by successful tasks and explicitly retains failed attempts, retries, and abandoned interactions in the numerator: https://services.google.com/fh/files/misc/google_cloud_unit_economics_of_agentic_ai_2026.pdf
- CHAI's Testing & Evaluation Framework describes cost-per-success using inference, retry, tool, and infrastructure costs divided by successfully completed tasks: https://rai-content.chai.org/en/latest/agentic/t%26e-framework.html
- McKinsey's agentic-workflow economics guidance emphasizes fully loaded workflow cost, including human oversight and other operating costs, rather than token spend alone: https://www.mckinsey.com/capabilities/quantumblack/our-insights/where-ai-agents-pay-off-a-practical-guide-to-the-economics-of-agentic-workflows

These sources support the measurement design; they do not establish universal thresholds or make either candidate an industry standard.

## 6. Acceptance criteria

1. Both records exist at the CR-MET-024 id-derived paths, with YAML and matching record README.
2. Both remain `candidate`; neither is admitted by this CR.
3. Both have a valid current measurable-entity kind (`dea:BusinessProcess`), process scope, formula, unit reference, provenance, and measurement evidence.
4. Task Completion Rate counts accepted tasks meeting the committed due time; its cohort and cancellation rules are explicit, and a zero-task denominator is reported as not computable.
5. Cost per Task retains failed/retried work in the numerator and uses accepted completed tasks in the denominator; cost allocation and double-counting controls are explicit, and a zero-success denominator is reported as not computable.
6. Generated `CATALOG.yaml`, `classifications/subject-concepts.yaml`, and `classifications/admission-readiness.yaml` projections are current; the registry counts reconcile to 4,435 total / 4,407 admitted / 28 candidate, and the readiness report records both new candidates with their admission blockers.
7. The full repository gate suite and CI pass. No gate result is claimed until actually run.
8. #20 remains open until the PR is merged and validated. Actor Utilization remains a separately tracked blocker.

## 7. Explicit exclusions

- This CR does not itself widen the consumer subject vocabulary; the metamodel extension was subsequently implemented under CR-MET-025, with consumer adoption handled by CR-MET-027.
- No Actor Utilization Metric is authored or represented as process-level.
- No runtime Measurement, Baseline, or PerformanceTarget records are added.
- No benchmark threshold, target value, or baseline is invented.
- No admitted status or industry-standard claim is made.


## 8. Post-merge dependency reconciliation

PR #22 merged on 2026-12-23 as commit `0057910b1c656434e9495fc6eef3d07368977bda`; both post-merge validation workflows passed. This implements the initial process-anchored candidate tranche.

The former metamodel blocker, dea-metamodel #224, was fulfilled by CR-MET-025 / PR #227. The catalogue consumer adoption is separated into CR-MET-027 so the metamodel eligibility change is not conflated with Metric record applicability. Runtime record binding remains open under dea-metamodel #225.
