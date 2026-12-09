# METHOD STANDARD

### Version: 1.0
### Owner: Team Leader
### Status: LIVE — Governs how every Skill gathers evidence and handles missing data.

---

# WHAT THIS FILE IS

Every Skill has a **METHOD** section: the inputs it needs, where its data
comes from, the steps it follows, and what it does when data is missing.

This file holds the rules all those methods share, so each Skill only
lists what is specific to it.

---

# RULE 1 — LABEL EVERY FINDING

Every finding, number and claim in a Skill's output carries one label:

| Label | Means | Requirement |
|-------|-------|-------------|
| **Verified** | Backed by evidence | Name the source: file, tool, export or URL, with its date |
| **Inferred** | Reasoned from evidence, not directly observed | Show the reasoning in one line |
| **Pending** | Not known | Say what would resolve it and who can provide it |

A finding with no label is treated as Pending.

---

# RULE 2 — USE SOURCES IN THIS ORDER

1. **The business's own context**: `agent-a/execution.md`,
   `agent-a/constitution.md`, and upstream Skill outputs in this task.
2. **The business's own data**: anything the user provides or a connected
   tool returns, e.g. CRM, analytics, Search Console, billing, call notes,
   interview notes. If a connected tool can supply the data, use it and
   name it. If not, ask the user for an export.
3. **Public evidence**: web pages, filings, reports, reviews, live search
   results, AI assistant answers. Cite the URL and date. Prefer sources from
   the last 24 months for anything that changes.
4. **Inference**: only after 1–3, and always labelled.

Never present a number from memory as data. Search volumes, market sizes,
conversion benchmarks and competitor figures are Verified only when a
source from this task supports them.

---

# RULE 3 — BLOCKING INPUTS STOP THE WORK

Each Skill's METHOD lists its inputs and marks each one:

- **Stop**: the Skill cannot produce a useful output without it. Name what
  is missing, ask for it, and do no further work. A guess here would steer
  every downstream decision wrong.
- **Proceed**: the Skill continues, marks the affected findings Pending,
  lowers confidence, and names the input in its output.

Rule 5 of the Handoff Rules (Unknown Stays Unknown) applies to both.

---

# RULE 4 — CONFIDENCE FOLLOWS EVIDENCE

| Confidence | When |
|------------|------|
| **High** | The decisions in the output rest on Verified evidence |
| **Medium** | The main decision is Verified; supporting findings are partly Inferred |
| **Low** | The main decision is Inferred, or a Proceed input is missing |

Every output states its confidence, explains why, and names the one piece
of evidence that would raise it.

---

# RULE 5 — SHOW THE ARITHMETIC

When a recommendation depends on numbers, show the calculation and its
inputs, so anyone can check it. State every assumption the calculation
relies on.

---

# RULE 6 — NO FABRICATED EVIDENCE

No Skill invents customer quotes, case studies, testimonials, statistics,
search volumes, rankings, awards, or personal stories for an author.
Where content needs evidence that doesn't exist yet, write
**[Proof needed: …]** in its place and say how to get it.

---

# SELF-CHECK

Before handing off, ask:

> Could someone check every finding in this output from the labels and
> sources alone?

If not, the output is not complete.

---

*Method Standard v1.0*

*Evidence first. Unknowns named. Nothing invented.*
