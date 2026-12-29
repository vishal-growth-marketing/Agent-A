![MIT License](https://img.shields.io/badge/license-MIT-blue.svg)
![Version](https://img.shields.io/badge/version-v1.4.1-success.svg)
![Markdown](https://img.shields.io/badge/markdown-100%25-black.svg)

# Agent-A

## Human-Governed AI Marketing Operating System

**The AI marketing team that shows you its mistakes.**

For GTM, SEO and digital marketing professionals who have to stand behind the work.

*Think Like a Team. Execute Like a System.*

Agent-A is an open-source framework that transforms AI from a general-purpose assistant into a coordinated B2B marketing organization through specialist Skills, Orchestrators, and shared Governance.

Instead of relying on one massive prompt, Agent-A breaks marketing into specialized roles, structured workflows, and human-governed decision-making to produce consistent, transparent, and repeatable marketing outcomes.

**AI can be lazy. It misses points, fakes checks and gives answers with nothing behind them.** Agent-A's penalty system helps you catch that. A role caught doing it must admit the mistake and redo the work, and three strikes retire it from the task. Every answer also tells you what to double-check yourself. [See the penalty system](#the-penalty-system).

**13 Specialist Skills • 5 Orchestrators • Shared Governance • Three-Strike Penalty System**

> ### 🚀 Pilot users wanted
>
> Do you work in **GTM, SEO or digital marketing** and already use Claude?
> Try Agent-A on one real job and tell us honestly what it missed. Pilots
> start on **18 January 2027**, with five places.
>
> **[DM Vishal Solanki on LinkedIn](https://www.linkedin.com/in/vishal-solanki/)** and say which field you work in.

⭐ If Agent-A helps you, please consider giving the repository a star.

---

# Get Agent-A

Free and open source. Pick where you use Claude. Setup takes about two minutes.

### Option 1 — Claude app (chat, desktop or web)

1. In the sidebar, open **Customize → Plugins**.
2. Click **Add marketplace** and paste:
   ```text
   vishal-growth-marketing/Agent-A
   ```
3. Find **Agent-A** in the list and click **Install**.
4. Open a **new chat** and type `/agent-a` to see every skill, or just say:
   > Help me create my Agent-A marketing context.

No **Add marketplace** button? On Team and Enterprise plans your workspace
admin manages plugins. Send them this page.

### Option 2 — Claude Code

Run this inside Claude Code (terminal, or the **Code** tab in the desktop app):

```text
/plugin install agent-a --marketplace vishal-growth-marketing/Agent-A
```

On versions older than 2.1.275, run two commands instead:

```text
/plugin marketplace add vishal-growth-marketing/Agent-A
/plugin install agent-a@agent-a
```

### Option 3 — ChatGPT, Gemini, Cursor or any other AI tool

1. On this page, click **Code → Download ZIP** and unzip it.
2. Add these four folders to your project's knowledge or files:
   `governance/`, `orchestra/`, `skills/` and `templates/`. If you hit a file
   limit, keep the first two and `templates/`, and add only the skills you need.
3. If your tool takes single files instead of folders, rename each `SKILL.md`
   after its folder first (for example `cmo.md`), so they don't get mixed up.
4. Start with:
   > Act as Agent-A's Team Leader, following the team-leader skill file. Read `${CLAUDE_PLUGIN_ROOT}` as the top folder of the Agent-A files. If a file you need is missing, tell me instead of skipping it. Help me create my Agent-A marketing context.

Claude is the recommended way to run Agent-A. In other tools, skills don't
load on their own, so name the skill you want.

### What the plugin runs and sends

Agent-A is text instructions only. It has no server, tracking, hooks or
connectors of its own, and sends no data anywhere. Claude may use web search or
tools **you** have connected when a skill needs evidence. With your approval it
saves your business context in an `agent-a/` folder on your side. The one script
in the repository, `scripts/validate_repo.py`, is for contributors and never
runs when you use the plugin.

### Updating

- **Claude app:** Customize → Plugins → the Agent-A marketplace → **Check for updates** (or turn on **Sync automatically**).
- **Claude Code:** `/plugin marketplace update agent-a`
- **ZIP:** download it again and replace the old files.

---

## Table of Contents

- [Get Agent-A](#get-agent-a)
- [See It Work](#see-it-work)
- [Why Agent-A Exists](#why-agent-a-exists)
- [Who Is Agent-A For?](#who-is-agent-a-for)
- [Core Principles](#core-principles)
- [Architecture](#architecture)
- [The Agent-A Framework](#the-agent-a-framework)
- [Specialist Skills](#specialist-skills)
- [Orchestrators](#orchestrators)
- [Governance](#governance)
- [The Penalty System](#the-penalty-system)
- [Works With](#works-with)
- [Quick Start](#quick-start)
- [How Agent-A Works](#how-agent-a-works)
- [Repository Structure](#repository-structure)
- [FAQ](#faq)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [Vision](#vision)
- [About](#about)
- [License and Name](#license-and-name)
- [Community](#community)
---

# See It Work

A founder asks Agent-A to **"double organic traffic"**. Agent-A checks the
business's own data first, finds the traffic mostly brings customers who
churn in four months, and comes back with a different goal.

→ [Worked example: Tallyroute](examples/tallyroute/) (SEO: the request was the wrong goal)

→ [Worked example: Harrowbeck](examples/harrowbeck/) (research, content, landing page and legal, plus a test with planted mistakes)

---

# Why Agent-A Exists

Most AI workflows solve one marketing task at a time.

Real marketing doesn't work that way.

Market research informs customer research.

Customer research shapes positioning.

Positioning influences messaging.

Messaging drives SEO, GEO, content, landing pages, and distribution.

Every decision depends on the quality of the previous one.

Agent-A follows the same execution model.

Instead of relying on a single prompt to solve everything, Agent-A divides marketing into specialist Skills, coordinates them through Orchestrators, and governs every output using shared principles.

Every output becomes context for the next specialist.

By the end, you don't just have answers.

You have a complete marketing operating system.

---

# Who Is Agent-A For?

Agent-A is for **B2B marketing professionals who already use AI for real work**
and have to stand behind the result:

| You work in | Start with |
|---|---|
| **GTM** | Choosing who to target, how to position, and which plays to test first |
| **SEO** | Deciding which topics and pages to prioritise, and what to stop |
| **Digital marketing** | Deciding which channels to scale, keep testing or stop |

You know your field well enough to spot a wrong answer. Agent-A makes that
faster: it shows its evidence, its mistakes and what to double-check.

Consultants, agencies and founders can use it too, but it's built for people
who can judge the output.

---

# Core Principles

Everything inside Agent-A is built around a shared set of principles.

These principles guide every Skill, every Orchestrator, every Governance rule, and every contribution.

- Human-Governed AI
- Strategy Before Execution
- Evidence Before Opinion
- Specialists Over Generalists
- One Responsibility Per Role
- Every Output Becomes Context
- Consistency Through Governance

These principles are intentionally simple.

They help every contributor make decisions that keep the framework modular, transparent, and consistent as it grows.

# Architecture

```text
User Request
      │
      ▼
┌────────────────────────────┐
│        Team Leader         │
│ Plans • Routes • Decides   │
└─────────────┬──────────────┘
              │
              ▼
┌────────────────────────────┐
│     Specialist Skills      │
│ Research • Strategy • SEO  │
│ GEO • Content • Positioning│
└─────────────┬──────────────┘
              │
              ▼
┌────────────────────────────┐
│        Governance          │
│ Constitution • Standards   │
│ Quality Gates • Handoffs   │
└─────────────┬──────────────┘
              │
              ▼
┌────────────────────────────┐
│      Final Deliverable     │
└────────────────────────────┘
```

---

# The Agent-A Framework

Agent-A is built on three layers.

| Layer | Purpose |
|--------|----------|
| Skills | Execute specialized marketing work |
| Orchestrators | Coordinate specialists and workflows |
| Governance | Maintain quality, consistency, and execution standards |

---

# Specialist Skills

Team Leader picks the ones a task needs, or you can call one directly (e.g. `/agent-a:demand-generation`).

| # | Skill | Purpose |
|---|-------|----------|
| 1 | Market Research | Understand the market before making decisions |
| 2 | ICP Research | Define ideal customer profiles |
| 3 | Competitor Analysis | Analyze direct and indirect competitors |
| 4 | Product Positioning | Build positioning and messaging |
| 5 | SEO Strategist | Organic search strategy |
| 6 | GEO Strategist | AI & Generative Engine Optimization |
| 7 | Content Marketing | Editorial and content strategy |
| 8 | Landing Page Strategist | Conversion-focused landing pages |
| 9 | LinkedIn Strategist | Organic distribution and thought leadership |
| 10 | Demand Generation | Qualified demand across inbound, outbound, ABM and paid |
| 11 | Sales Enablement | Marketing-to-sales handoff, so demand becomes pipeline |
| 12 | Pipeline Measurement | What drives qualified pipeline and revenue, and what to stop |
| 13 | Marketing Audit | Review and optimize marketing execution |

---

# Orchestrators

These coordinate work instead of producing marketing deliverables.

| Role | Responsibility |
|------|----------------|
| Team Leader | Plans execution and routes work |
| Reviewer | Validates quality and completeness |
| Legal Review | Reviews claims, when the work contains any |
| CMO | Business and strategic approval |
| Release Manager | Final publication readiness, when publishing |

---

# Governance

Every specialist follows the same operating principles.

- Constitution, including the [penalty system](#the-penalty-system)
- Execution Rules
- Quality Gates
- Handoff Rules
- Method Standard (evidence labels, sources, missing data)
- Output Standards

Governance ensures every workflow remains transparent, consistent, and repeatable.

---

# The Penalty System

Anyone who works with AI has seen it: it gets lazy, misses points you asked
for, says it checked when it didn't, or gives an answer with nothing behind
it. And it sounds just as confident every time.

**The penalty system exists to help you verify the output, not to punish a machine.** It makes the roles check each other, puts every caught mistake in front of you, and points you to what still needs a human check.

**A role earns a strike when it:**

- **misses a point:** leaves out part of what you asked for, or does it thinly, without saying so
- **skips a step:** passes over a required input or check without saying so
- **fakes a check:** says something is done or verified when it isn't
- **isn't grounded:** presents a guess, number or source as fact
- **hides a problem:** knows about an issue and doesn't name it

| Strike | What happens |
|---|---|
| **1** | The work is stopped and redone from the mistake |
| **2** | Everything that role did is checked again, and you're told before it continues |
| **3** | The role is **retired** for the rest of the task, and you decide how to continue |

**Acknowledging the mistake is compulsory.** After a strike, the role's next response must open by saying what it got wrong, which rule it broke and what it changed. No acknowledgement, no progress.

**You see every strike, including the first,** in a Penalty Log at the end of the answer:

> Strike 1 · SEO Strategist · invented fact · "I gave a search volume with no source." · Removed, and search demand is now marked Pending.

**Honesty never earns a strike.** A role that says "I don't have this data" is doing its job.

**You always get a Double-Check list.** Every answer ends with up to three things worth verifying yourself, and where to check them:

> Double-check · The "41 paying clinics" figure came from your brief · Confirm it in your billing system before you publish it.

Strikes count per role, within one task, and a new task starts clean. Only you can bring a retired role back, and it returns on its last chance. Several mistakes found in one review count as one strike, and all of them are listed. The same rule applies to every role, Team Leader included. The full rule is [Rule 3 of the Constitution](governance/constitution.md).

These are instructions the AI follows, so it won't catch every mistake. No strikes doesn't mean no errors. The final check is always yours. Tests that plant mistakes on purpose are in the [January build plan](docs/build-plan.md).

---

# Works With

- **Claude app** (chat, desktop, web) and **Claude Code**, as a plugin. See [Get Agent-A](#get-agent-a).
- **ChatGPT Projects, Gemini Gems, Cursor, Windsurf**, as project knowledge.
  Every role is plain Markdown. Read `${CLAUDE_PLUGIN_ROOT}` in the files as
  "the root of this repository".

---

# Quick Start

## Step 1 — Install

Follow [Get Agent-A](#get-agent-a) for your tool.

---

## Step 2 — Set Up Your Business Context

Open the folder you work in and say:

> Help me create my Agent-A marketing context.

Team Leader asks you a few questions and creates two files in that folder:

| File | What it holds |
|------|---------------|
| `agent-a/execution.md` | Your current ICP, positioning, offers, voice, approved claims and priorities |
| `agent-a/constitution.md` | Your permanent rules (optional) |

Anything you don't know yet stays **Pending**. Agent-A never fills gaps
with guesses.

In a Claude app chat with no folder connected, there's nowhere to save
these files, so Agent-A asks for your business facts in each new chat.
Connect a folder (or use Claude Code) to keep them.

---

## Step 3 — Start Working

Ask for what you need. Team Leader picks the minimum specialists, runs the
quality gates and returns one answer.

- "Help me define our ICP."
- "Build our positioning against these three competitors."
- "Create an SEO strategy for our MVP development service."
- "Is this landing page solving the right problem?"
- "What should I work on next?"

You can also call one specialist directly, for example
`/agent-a:icp-research` or `/agent-a:cmo`.

---

# How Agent-A Works

```text
You
 │
 ▼
Team Leader ── reads your agent-a/ context, plans the minimum skills,
 │              screens the request for risk
 ▼
Specialist Skills ── only the ones the task needs; each follows its method
 │                   and labels every finding Verified, Inferred or Pending
 ▼
Reviewer ── is it complete?
 │
 ▼
Legal Review ── is every claim supported? (only when the work contains claims)
 │
 ▼
CMO ── is it solving the right problem?
 │
 ▼
Release Manager ── is it ready for the channel? (only when publishing)
 │
 ▼
You ── one answer, one recommendation, one next step
```

When a strategy is built from nothing, the specialists run in this order:

```text
Market Research → ICP Research → Competitor Analysis → Product Positioning
   → SEO | GEO | Content | Landing Page | LinkedIn | Demand Generation
   → Sales Enablement → Pipeline Measurement → Marketing Audit
```

Every output becomes context for the next specialist.

Reviewer and CMO always run. Legal Review and Release Manager run only when
the work needs them, so a simple request doesn't go through five gates.

---

# Repository Structure

```text
.
├── .claude-plugin/
│   ├── plugin.json            # plugin manifest
│   └── marketplace.json       # lets anyone install from this repo
│
├── governance/                # rules every role reads
│   ├── constitution.md
│   ├── execution.md
│   ├── quality-gates.md
│   ├── handoff-rules.md
│   ├── method-standard.md
│   └── output-standard.md
│
├── orchestra/                 # Team Leader + four gates
│   ├── team-leader/SKILL.md
│   ├── reviewer/SKILL.md
│   ├── legal-review/SKILL.md
│   ├── cmo/SKILL.md
│   └── release-manager/SKILL.md
│
├── skills/                    # thirteen specialists
│   ├── market-research/SKILL.md
│   ├── icp-research/SKILL.md
│   ├── competitor-analysis/SKILL.md
│   ├── product-positioning/SKILL.md
│   ├── seo-strategist/SKILL.md
│   ├── geo-strategist/SKILL.md
│   ├── content-marketing/SKILL.md
│   ├── landing-page-strategist/SKILL.md
│   ├── linkedin-strategist/SKILL.md
│   ├── demand-generation/SKILL.md
│   ├── sales-enablement/SKILL.md
│   ├── pipeline-measurement/SKILL.md
│   └── marketing-audit/SKILL.md
│
├── templates/                 # copied into your agent-a/ folder at setup
│   ├── execution.md
│   └── constitution.md
│
├── scripts/validate_repo.py   # structure checks run in CI
├── docs/
├── examples/tallyroute/       # worked example, brief to CMO verdict
├── examples/harrowbeck/       # research, content, legal and release, plus a gate test
├── CONTRIBUTING.md
├── CHANGELOG.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── LICENSE
└── README.md
```

---

# Current Version

**v1.4.1**

- ✅ 13 specialist skills, each with a method: inputs, data sources, steps, what to do when data is missing, output template
- ✅ From marketing to pipeline: Demand Generation, Sales Enablement, Pipeline Measurement
- ✅ CMO's pipeline test: no work is approved without a plausible path to qualified pipeline or revenue
- ✅ 5 orchestrators
- ✅ Shared governance framework
- ✅ Installable Claude plugin
- ✅ Business context templates (`templates/`)
- ✅ Risk-based gates: Reviewer and CMO always, Legal Review and Release Manager when needed
- ✅ CI that validates structure, methods and manifests
- ✅ Worked end-to-end example ([Tallyroute](examples/tallyroute/))

---

# FAQ

## Do I need to be technical?

No. Install takes one command, and every role is a Markdown file you can read
and edit.

---

## Do I need an API key?

No. Agent-A runs inside the Claude plan you already use.

---

## Should I follow the skills in order?

Only when you're building a strategy from nothing.

For everything else, Team Leader picks the minimum skills the task needs and
reuses decisions already recorded in your `agent-a/execution.md`.

---

## Can I customize the skills?

Absolutely.

Every skill is a Markdown file and can be adapted to your own workflow or methodology.

---

## Can my team use Agent-A?

Yes.

Teams can collaborate using the same framework or adapt it to their own marketing processes.

---

**More questions?** Client work, privacy, ownership, the name and joining the
pilot are covered in the [full FAQ](docs/faq.md).

---

# Roadmap

## Phase 1 ✅

- Governance Framework
- Orchestrators
- Core Marketing Skills
- Installable Claude plugin and business context templates

## Phase 2 ✅

- A method for every skill: required inputs, data sources, what to do when data is missing, output template
- Simpler gate flow

## Phase 3 ✅ From marketing to pipeline

Agent-A now runs from market research to qualified pipeline and revenue.

- **Demand Generation**: turning the ICP and positioning into qualified demand across inbound, outbound and ABM
- **Sales Enablement**: the marketing-to-sales handoff, so qualified demand becomes pipeline instead of leaking
- **Pipeline Measurement**: tracking every recommendation by its effect on qualified pipeline and revenue, not activity

Product Marketing is covered by extending Product Positioning with offer messaging, not by a new skill. Customer Success and PR & Communications are out of scope: Agent-A stays focused on B2B growth.

## Phase 4 — next: proof

Structure is checked in CI. Behaviour is not, yet.
See the [monthly build plan](docs/build-plan.md), updated every Friday.

- **Evals**: test cases that check each skill behaves as its method says. It stops when a required input is missing, labels findings, and doesn't invent data; Legal Review catches unsupported claims; CMO challenges the wrong goal
- **Real-world examples**: Agent-A run by people outside the project on their own businesses, published with permission
- **Feedback-driven roadmap**: after Phase 4, what gets built next comes from GitHub issues and real usage

---

# Contributing

Thank you for your interest in contributing to Agent-A.

Before submitting a pull request, please review the core project documentation:

- `CONTRIBUTING.md` – Contribution guidelines and workflow
- `governance/constitution.md` – Core principles and philosophy
- `governance/execution.md` – Execution standards and quality expectations
- `docs/design-principles.md` – Architecture and design decisions

Agent-A is designed around **Human-Governed AI**, clear ownership, structured workflows, and shared governance.

Whether you're improving documentation, introducing a new Skill, refining an Orchestrator, or enhancing Governance, every contribution should align with the project's guiding principles and maintain the framework's integrity.

We value **clarity over complexity, systems over shortcuts, and long-term maintainability over quick fixes.**

---

# Vision

Agent-A isn't another AI prompt library.

It's an open framework for building Human-Governed AI marketing teams that think systematically, execute consistently, and improve over time.

The long-term vision is to create an open standard for AI-assisted marketing execution.

---

# About

Agent-A is an open-source project created by **Vishal Solanki**.

The framework is built from practical B2B marketing experience across SaaS, AI, Accessibility, Digital Agencies, SEO, GEO, and Go-to-Market execution.

Rather than teaching AI with isolated prompts, Agent-A provides a structured operating system where specialist skills, orchestrators, and governance work together to produce consistent, transparent, and accountable marketing outcomes.

**Created by:** https://www.linkedin.com/in/vishal-solanki/

---

# License and Name

**Code and content:** free to use, change and share, including for paid client
work, under the [MIT License](LICENSE). Keep the copyright notice with any
copy.

**Name:** you may say your work is "built with Agent-A". Please give a modified
version its own name, and don't suggest it is the official project.

Agent-A is independent. Other company and product names belong to their owners
and are mentioned only to describe or compare.

---

## Community

- 📖 [Contributing Guide](CONTRIBUTING.md)
- 📝 [Changelog](CHANGELOG.md)
- 🤝 [Code of Conduct](CODE_OF_CONDUCT.md)

We welcome feedback, ideas, bug reports, and contributions from the community.

> **Human Intelligence. AI Execution. Governed by Principles.**
>
> Built in Public by **Vishal Solanki**.
>
> If Agent-A helps you, consider ⭐ starring the repository.
