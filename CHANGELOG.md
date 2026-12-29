# Changelog

All notable changes to this project will be documented in this file.

The format is inspired by [Keep a Changelog](https://keepachangelog.com/) and follows Semantic Versioning where possible.

---

## [Unreleased]

### Added

- Worked example in `examples/harrowbeck/`: market research, an article, a
  landing page, Legal Review and Release Manager working on one request, plus
  a gate test with planted mistakes.

## [1.4.1] - 2026-12-29

Ready for the Claude plugin directory. No changes to the skills.

### Added

- Plugin icon, and a README section on what the plugin runs and sends.

### Changed

- Plugin description rewritten for GTM, SEO and digital marketing
  professionals.
- Agent-A is now aimed at marketing professionals in GTM, SEO and digital
  marketing. README and FAQ updated.
- Build plan: five pilot users start on 18 January instead of February. Settled
  decisions and key dates added.
- FAQ: Agent-A is not connected to Ahrefs. New answers on the pilot, client
  work, the name, ownership of output, privacy, publishing, legal advice and
  reporting mistakes.
- README: pilot invitation, and a License and Name section.
- LICENSE names Vishal Solanki as the copyright holder.

---

## [1.4.0] - 2026-12-25

The penalty system: helps you catch AI that is lazy, misses points, fakes
checks or answers with nothing behind it.

### Added

- **Penalty Log** in the final output: every strike is shown to the user,
  including the first.
- **Double-Check list** in every final output: one to three things the user
  should verify, and where.
- Reviewer compares the output with the request line by line. A silently
  missed point is a strike.
- **Compulsory acknowledgement:** after a strike, the role's next response
  must open by saying what was wrong, which rule it broke and what changed.
- README, workflow, FAQ and glossary now explain the penalty system.

### Changed

- Constitution v1.2: Rule 3 is now **Penalty and Accountability**, with three
  strikes per role within a task: redo, recheck and tell the user, then retire
  the role for that task. Only the user can bring it back, on its last
  chance. The rule defines what earns a strike and protects honest gaps.
- Every skill and gate now states the penalty rule in its own file, and the
  repository check fails if one doesn't.
- Output Standard v1.1: violations are no longer hidden from the user.
- Quality Gates v1.3: explains when a failed gate is a normal return and when
  it is also a strike.
- Team Leader keeps the strike count, and Reviewer reports strikes.
- All gates now use the same three outcomes: PASS, RETURN or BLOCK. CMO's four
  verdicts map to them.
- Team Leader no longer blocks on a missing context file when the request
  already holds the facts the task needs.
- SEO Strategist says what to do when live search results can't be checked.
- The Tallyroute example shows a strike, its acknowledgement, the Penalty Log
  and the Double-Check list.

---

## [1.3.1] - 2026-12-25

Easier to install, and a public build plan. No changes to the skills.

### Added

- `docs/build-plan.md`: monthly build plan for January to March 2027, with one
  update every Friday. Linked from the roadmap.

### Changed

- README: new **Get Agent-A** section at the top, with install steps for the
  Claude app (Customize → Plugins → Add marketplace), Claude Code, and other
  AI tools (download ZIP and add as project knowledge), plus how to update.
  Works With and Quick Start now point to it.

### Fixed

- README: the ZIP steps for other AI tools now include every gate
  (`orchestra/`) and the setup `templates/`, which were missing, and explain
  `${CLAUDE_PLUGIN_ROOT}` and duplicate `SKILL.md` file names.

---

## [1.3.0] - 2026-12-09

Phase 3: from marketing to pipeline.

### Added

- **Demand Generation** skill: chooses inbound, outbound, ABM or paid per
  segment, and designs plays with a trigger, a message, an owner, a test,
  a success signal and a stop rule. Checks the plan against capacity.
- **Sales Enablement** skill: maps the current handoff and its leaks, drafts
  qualification criteria for sales sign-off, and sets routing and follow-up
  rules, the context passed to sales, talk tracks, objection handling,
  battlecards and the lead-quality feedback loop.
- **Pipeline Measurement** skill: stage definitions, tracking gaps and
  fixes, funnel by source and play (cohorts, not snapshots), an honest
  attribution note, and a scale / keep testing / stop decision per play.
- `templates/execution.md` §11 Pipeline: stage definitions, sales cycle,
  where qualified pipeline comes from, plays running.
- CMO's **pipeline test**: before any verdict, CMO names the path from the
  work to qualified pipeline or revenue. Work with no plausible path can't
  be APPROVED. Added to Quality Gates (v1.2) Gate 4.
- Glossary: Demand Generation, Sales Enablement, Qualified Pipeline,
  Pipeline Test.

### Changed

- Product Positioning covers product marketing: new offer-messaging step
  and output table (who it's for, problem, outcome, proof, price framing,
  call to action).
- Team Leader routing, the standard execution flow, README, architecture,
  workflow and FAQ docs include the three new skills.
- Tallyroute example: CMO's verdict now shows the pipeline test.
- Roadmap: Phase 3 complete; Phase 4 (proof) is next. Phase 3 was narrowed
  to Demand Generation, Sales Enablement and pipeline measurement. Product
  Marketing folds into Product Positioning; Customer Success and PR &
  Communications are out of scope.
- Plugin description and keywords.

---

## [1.2.0] - 2026-12-09

### Added

- `governance/method-standard.md`: shared rules for every Skill's method.
  Evidence labels (Verified / Inferred / Pending), source order, Stop vs
  Proceed inputs, confidence levels, showing the arithmetic, and no
  fabricated evidence.
- A **METHOD** section in all ten Skills: inputs (each marked Stop or
  Proceed), where the data comes from, steps, what to do when data is
  missing, and when the work is done.
- An output template in every Skill's **OUTPUT** section. All original
  output items are kept.
- Glossary entries for Method and Evidence Labels.
- The validator checks that every Skill has a complete METHOD and an output
  template with Confidence.

### Changed

- **Gates match the risk** (Quality Gates v1.1). Reviewer and CMO always
  run. Legal Review runs only when the work contains claims a buyer or the
  public could read, or when Team Leader's risk screen flags the request.
  Release Manager runs only when publishing. Team Leader records which
  gates are skipped and why.
- Team Leader now does the request risk screen itself (Gate 1); Legal
  Review checks the request only when that screen flags something.
- Reviewer checks that each Skill followed its METHOD, then routes the work
  to Legal Review or straight to CMO.
- Constitution v1.1: the penalty system (suspend, reset) is replaced by an
  accountability rule that can actually be applied. Violations are
  recorded, stated, and the work is redone from that point; repeated
  violations are escalated to the user.
- The Tallyroute example now uses evidence labels and shows a skipped gate
  (request check) next to a triggered one (claims check).
- README, architecture, workflow and glossary docs describe the new gate flow.
- Roadmap: Phase 2 complete.

---

## [1.1.0] - 2026-12-08

### Added

- Installable Claude plugin: `.claude-plugin/plugin.json` and `marketplace.json`.
  Install with `/plugin install agent-a --marketplace vishal-growth-marketing/Agent-A`.
- Team Leader setup: creates the business's own `agent-a/execution.md` (and
  optional `agent-a/constitution.md`) in the user's working folder.
- `templates/execution.md` and `templates/constitution.md`.
- Every skill now opens by reading the Constitution, the business context and
  the handoff rules, so a skill called on its own still follows governance.
- `scripts/validate_repo.py` and a `Validate` CI workflow that also runs
  `claude plugin validate`.
- Worked example in `examples/tallyroute/`: a fictional SaaS founder asks to
  "double organic traffic"; Agent-A runs ICP Research and SEO Strategist,
  Legal Review catches an unsupported "#1" claim, and CMO rules the request
  the wrong problem. Linked from a new "See It Work" section in the README.

### Changed

- Each role moved from `skills/<name>.md` / `orchestra/<name>.md` to
  `<folder>/<name>/SKILL.md`, the format Claude loads as a skill.
- Skill descriptions now say when to use each skill, which is what decides
  when Claude loads it.
- Team Leader picks the minimum skills a task needs; the full ten-step
  pipeline is only for building a strategy from nothing.
- Constitution command chain now includes Legal Review, matching every other
  document.
- `CLAUDE.md` moved to `.claude/CLAUDE.md` and rewritten for contributors.
- README: real install steps, current repository structure, honest release
  status (worked example marked as next).
- `SECURITY.md` replaced GitHub's placeholder text with a real policy.

### Fixed

- `execution.md` footer said v2.0 while the header said v1.0.
- Quick Start pointed to `YOUR_USERNAME`.

### Removed

- Placeholder "Hello, world" CI workflow.

---

## [1.0.0] - 2026-08-03

### Added

#### Governance Framework

- Constitution
- Execution Rules
- Quality Gates
- Handoff Rules
- Output Standards

#### Orchestrators

- Team Leader
- Reviewer
- Legal Review
- CMO
- Release Manager

#### Specialist Skills

- Market Research
- ICP Research
- Competitor Analysis
- Product Positioning
- SEO Strategist
- GEO Strategist
- Content Marketing
- Landing Page Strategist
- LinkedIn Strategist
- Marketing Audit

#### Documentation

- Project README
- Architecture Documentation
- Workflow Documentation
- Philosophy Guide
- Design Principles
- FAQ
- Glossary

#### Repository

- MIT License
- Contributing Guide
- Code of Conduct
- GitHub Community Files
- Documentation Structure
- Templates
- Examples Directory

### Initial Release

- Introduced **Agent-A**, a Human-Governed AI Marketing Operating System.
- Established a specialist-based marketing execution framework.
- Implemented shared governance across all Skills and Orchestrators.
- Released as an open-source project under the MIT License.

---

## Upcoming

Future releases may include:

- Additional marketing playbooks
- End-to-end examples
- New specialist skills
- Community contributions
- Workflow improvements
- Documentation enhancements
