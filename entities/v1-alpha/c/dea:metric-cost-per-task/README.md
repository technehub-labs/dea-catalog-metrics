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

Cost per Task (CPT) measures the fully attributed cost of executing an eligible BusinessProcess task cohort divided by the number of tasks in that cohort accepted as complete under the process's declared acceptance criteria. The cost numerator includes successful and unsuccessful attempts, retries, execution infrastructure, tools, platform operations, human oversight, escalation, correction, and rework, with shared costs included only through a disclosed allocation method. Lower values indicate greater cost efficiency only when the task definition, acceptance contract, cost boundary, allocation policy, and reporting cohort remain comparable.

## Formula

```
CPT = Total attributable cost of the task cohort / Accepted completed tasks in the cohort
```

## Unit

- **Unit reference:** `dea:unit-currency`
- **Unit:** currency

## Classification

- **Subject classification:** operations
- **Purpose classification:** efficiency
- **Scope classification:** process
- **Directionality:** lower_is_better
- **Management significance:** operational, managerial
- **Measurable entity kind:** `dea:BusinessProcess`
- **Reputability tier:** emerging

## Determination rules

- Include costs from successful and unsuccessful attempts, retries, tools, infrastructure, platform operations, human oversight, escalation, correction, and rework.
- Count each accepted completed task once in the denominator.
- Allocate shared/fixed costs only through a disclosed and consistent method.
- Keep cost categories mutually exclusive to prevent double counting.
- If no tasks in the cohort are accepted as complete, report CPT as not computable; report total cost and accepted-task count separately, not zero or infinity.
- Preserve the same currency, task definition, acceptance contract, cohort, and cost boundary when comparing results.

## Attribution and limitations

The definition is supported by Google Cloud's unit-economics guidance, CHAI's Cost-per-Success definition, and McKinsey's fully loaded workflow-cost analysis:

- https://services.google.com/fh/files/misc/google_cloud_unit_economics_of_agentic_ai_2026.pdf
- https://rai-content.chai.org/en/latest/agentic/t%26e-framework.html
- https://www.mckinsey.com/capabilities/quantumblack/our-insights/where-ai-agents-pay-off-a-practical-guide-to-the-economics-of-agentic-workflows

The measured BusinessProcess owns the task cohort and acceptance contract. Currency and cost-allocation policy are measurement-implementation decisions; this Metric defines no universal currency, benchmark, target, or Actor/Role cost attribution.

## Provenance

- **Established by:** CR-MET-026 on 2026-12-23
- **Evidence:** Google Cloud, CHAI, and McKinsey references listed above
