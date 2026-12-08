# Changelog

All notable changes to this project will be documented in this file.

The format is inspired by [Keep a Changelog](https://keepachangelog.com/) and follows Semantic Versioning where possible.

---

## [Unreleased]

### Added

- Worked example in `examples/tallyroute/`: a fictional SaaS founder asks to
  "double organic traffic"; Agent-A runs ICP Research and SEO Strategist,
  Legal Review catches an unsupported "#1" claim, and CMO rules the request
  the wrong problem. Linked from a new "See It Work" section in the README.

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
