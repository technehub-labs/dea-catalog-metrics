# dea:metric-cost-per-task

Candidate Performance Metric record for **Cost per Task** (CPT) in the OpenDEAM Metric catalog.

## 1. Identity

- **Canonical id:** `dea:metric-cost-per-task`
- **Name:** Cost per Task
- **Type:** Metric
- **Version:** 1.0.0
- **Lifecycle:** candidate
- **Short form:** CPT

## 2. Definition

Cost per Task (CPT) measures the fully attributed cost of executing an eligible task cohort assigned to a declared measurement subject (BusinessProcess, Actor, or Role), divided by the number of tasks in that cohort accepted as complete under the applicable acceptance criteria. The cost numerator includes successful and unsuccessful attempts, retries, execution infrastructure, tools, platform operations, human oversight, escalation, correction, and rework, with shared costs included only through a disclosed allocation method. Lower values indicate greater cost efficiency only when task definition, acceptance contract, attribution rule, cost boundary, allocation policy, and reporting cohort remain comparable.

## Formula

```
CPT = Total attributable cost of tasks attributed to subject S / Accepted completed tasks attributed to subject S
```

## Unit

- **Unit reference:** `dea:unit-currency`
- **Unit:** currency

## Classification

- **Subject classification:** operations
- **Purpose classification:** efficiency
- **Scope classification:** process (task/process cohort context; not an exclusive subject restriction)
- **Directionality:** lower_is_better
- **Management significance:** operational, managerial
- **Measurable entity kind:** `dea:Actor` (primary dual-anchor subject)
- **Intended subjects:** `dea:Actor`, `dea:Role`, `dea:BusinessProcess`
- **Reputability tier:** emerging

## Subject attribution rules

- **BusinessProcess:** include tasks and costs assigned to the measured BusinessProcess.
- **Actor:** include only tasks and costs directly assigned or otherwise explicitly attributed to the measured Actor.
- **Role:** include tasks assigned to the measured Role, or costs attributed through an Actor's temporal `dea:fulfills` relationship valid for the task assignment or execution interval.
- Do not copy, divide, weight, or infer an Actor or Role result from a process-level aggregate.
- Shared or fixed costs require a disclosed allocation method; cost categories must be mutually exclusive.
- Actor, Role, and BusinessProcess views are separate subject views, not automatically additive cost pools.

## Determination rules

- Include costs from successful and unsuccessful attempts, retries, tools, infrastructure, platform operations, human oversight, escalation, correction, and rework.
- Count each accepted completed task once in the denominator.
- Preserve the same currency, task definition, acceptance contract, cohort, attribution rule, and cost boundary when comparing results.
- If no tasks in the subject-specific cohort are accepted as complete, report CPT as not computable; report total cost and accepted-task count separately, not zero or infinity.

## Attribution and limitations

The definition is supported by Google Cloud's unit-economics guidance, CHAI's Cost-per-Success definition, and McKinsey's fully loaded workflow-cost analysis:

- https://services.google.com/fh/files/misc/google_cloud_unit_economics_of_agentic_ai_2026.pdf
- https://rai-content.chai.org/en/latest/agentic/t%26e-framework.html
- https://www.mckinsey.com/capabilities/quantumblack/our-insights/where-ai-agents-pay-off-a-practical-guide-to-the-economics-of-agentic-workflows

Actor and Role results require explicit task and cost attribution evidence. A BusinessProcess aggregate is not a substitute for a direct Actor or Role measurement.

## Provenance

- **Established by:** CR-MET-026 on 2026-12-23
- **Applicability amendment:** CR-MET-027 on 2026-12-23
- **Evidence:** Google Cloud, CHAI, and McKinsey references listed above
