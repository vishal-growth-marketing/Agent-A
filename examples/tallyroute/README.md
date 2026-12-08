# Worked example: "Double our organic traffic"

> **Fictional.** Tallyroute is an invented company. Every number was made up
> to show how Agent-A reasons. Any resemblance to a real business is
> unintended.

## The situation

Tallyroute sells scheduling and dispatch software to HVAC and plumbing
contractors at $49 per technician per month. The founder asks:

> "Build us an SEO strategy to double organic traffic in the next six months."

A prompt would give them an SEO strategy for doubling traffic. Agent-A
checks the request against the business's own data first. Here, it
concludes the goal is wrong.

## Read it in two minutes

1. [`agent-a/execution.md`](agent-a/execution.md): the business context
   created at setup. Look at the CRM table in §3.
2. [`05-final-answer.md`](05-final-answer.md): the one answer the founder
   receives.

## Read how it got there

| File | Role | What to notice |
|---|---|---|
| [`01-team-leader-plan.md`](01-team-leader-plan.md) | Team Leader, Legal Review | Refuses to start SEO without an ICP; skips skills the task doesn't need |
| [`02-icp-research.md`](02-icp-research.md) | ICP Research | Separates CRM facts from inferences; says who to exclude |
| [`03-seo-strategist.md`](03-seo-strategist.md) | SEO Strategist | Says volumes are Pending instead of inventing them; includes a flawed title on purpose |
| [`04-gates.md`](04-gates.md) | Reviewer, Legal Review, CMO | Legal catches the "#1" claim; CMO rules the request is the wrong problem |
| [`05-final-answer.md`](05-final-answer.md) | Team Leader | One answer, plus a proposed Execution update that waits for approval |

## What this example shows

- **Unknown stays unknown.** No keyword volumes, so none are invented.
- **Handoffs carry decisions.** SEO works from the ICP decision, not from
  "home service businesses".
- **Gates catch real problems.** An unsupported ranking claim is caught and fixed.
- **The system can say no.** The CMO verdict changes the goal, not just the plan.

## How it was produced

The business data was written first, as the founder's setup answers. Then
Agent-A v1.1.0 ran in Claude, following the role files in order. Each file
here is that role's output. Light edits were made for length only.
