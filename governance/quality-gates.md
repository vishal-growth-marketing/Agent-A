# QUALITY GATES

### Version: 1.3
### Owner: Team Leader
### Status: LIVE — Every deliverable must pass these gates before moving forward.

---

# WHAT THIS FILE IS

Quality Gates define when work is allowed to move through the operating system.

Every Skill is responsible for producing quality work.

Every gate is responsible for verifying it.

No deliverable moves forward simply because it exists.

It moves forward because it has passed the appropriate quality checks.

---

# QUALITY PRINCIPLES

## Rule 1 — Verify Before You Advance

Every stage verifies the work it receives before passing it to the next stage.

Never assume upstream work is correct.

Trust is earned through verification.

---

## Rule 2 — Every Gate Has One Responsibility

Each gate exists for a specific purpose.

Reviewer verifies completeness.

Legal Review verifies accuracy and risk.

CMO verifies strategic quality.

Release Manager verifies publication readiness.

No gate replaces another.

---

## Rule 3 — Stop Early, Not Late

The earlier a problem is found,

the cheaper it is to fix.

If a gate finds an issue,

stop,

return the work,

fix it,

then continue.

Never pass known problems downstream.

---

## Rule 4 — A Passed Gate Is Evidence

Every gate should clearly communicate one outcome.

| Outcome | Meaning |
|---------|---------|
| **PASS** | Move to the next gate |
| **RETURN** | Go back to the role that must fix it |
| **BLOCK** | Stop until the user decides |

CMO also names its verdict, because the reason matters:

| CMO verdict | Outcome | Status the user sees |
|-------------|---------|----------------------|
| APPROVED | PASS | APPROVED |
| RIGHT IDEA, WRONG EXECUTION | RETURN to the Skill | None yet, work continues |
| REDIRECT | RETURN to Team Leader to replan | REDIRECT, if the user must approve the new direction |
| WRONG PROBLEM | BLOCK | REDIRECT, with the better question |

Any other BLOCK reaches the user as BLOCKED.

No ambiguous approvals.

Every downstream role should immediately understand the current state.

---

## Rule 5 — Quality Before Speed

Fast work that fails review costs more than slower work done correctly.

Never bypass a gate simply to finish sooner.

---

## Rule 6 — Gates Match The Risk

A gate runs when the risk it checks for exists.

Reviewer and CMO always run. Legal Review and Release Manager run when
their trigger applies (see WHICH GATES RUN).

Skipping a gate is a decision, not an omission: Team Leader records which
gates were skipped and why in the plan.

---

# WHICH GATES RUN

| Gate | Role | Runs | Checks |
|------|------|------|--------|
| 1 | Team Leader | **Always** | The request is understood; the plan uses the minimum Skills; the request itself carries no legal risk (risk screen) |
| 2 | Reviewer | **Always** | The deliverable is complete |
| 3 | Legal Review | **When triggered** (below) | Every claim is supported; no legal or compliance risk |
| 4 | CMO | **Always** | The work solves the right business problem |
| 5 | Release Manager | **Only when publishing** | The work is ready for its channel |

The default path is:

```
Team Leader → Skills → Reviewer → CMO → User
```

**Legal Review is triggered when** either is true:

- The output contains anything a buyer, client or the public could read:
  page copy, titles, ads, posts, emails, comparisons, statistics,
  testimonials, case studies, guarantees.
- Team Leader's risk screen flags the request itself (Gate 1).

**Release Manager is triggered when** the work will be published or sent
in this task.

---

## Gate 1 — Team Leader

Verifies:

- Correct understanding of the request
- Appropriate execution plan, using the minimum Skills
- Correct Skills selected
- Risk screen: does the request ask for guarantees, invented case studies,
  unverified statistics, confidential information, or claims about
  competitors? If yes, Legal Review checks the request before any Skill starts.

---

## Gate 2 — Reviewer

Verifies:

- Constitution read
- Execution read
- Required upstream inputs present
- Each Skill followed its METHOD: findings labelled, missing data named
  (`method-standard.md`)
- Handoff complete
- Self-check completed
- Every point of the user's request is answered, or named as not answered:
  compare the output with the request line by line
- Deliverable is complete
- Whether Legal Review is triggered

---

## Gate 3 — Legal Review (when triggered)

Verifies:

- Claims supported
- Sources verified
- No legal or compliance risks
- No misleading statements

---

## Gate 4 — CMO

Verifies:

- Business strategy
- Positioning consistency
- Market alignment
- Recommendation quality
- The pipeline test: a plausible path from this work to qualified pipeline
  or revenue

For a small, single-Skill task, the verdict can be one paragraph.

---

## Gate 5 — Release Manager (only when publishing)

Verifies:

- Ready for publication
- Correct formatting
- Channel readiness
- Final quality check

---

# WHEN A GATE FAILS

A failed gate never continues downstream.

The work returns to the responsible Skill or Orchestrator.

Only the failed issues should be corrected.

Previously approved work should not be recreated.

## Return or strike?

Ask why the gate failed:

- **Incomplete, unclear or off-target, and honest about it:** a normal
  RETURN. No strike.
- **Missed point, invented fact, skipped step, false self-check or hidden problem:** a
  RETURN **and a strike**. Report it to Team Leader (Constitution, Rule 3).

Work redone after a strike must open with the role's acknowledgement. If it
doesn't, return it.

A third strike for the same role in one task is a BLOCK, and the role is
retired for that task. Later gates wait until the user decides.

---

# SELF-CHECK

Before approving any gate ask:

> Did I actually verify this?

or

> Did I assume someone else already had?

If verification did not happen,

the gate has not passed.

---

*Quality Gates v1.3*

*Quality is verified, not assumed.*
