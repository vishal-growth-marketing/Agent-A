# Frequently Asked Questions

## What is Agent-A?

Agent-A is an open-source, Human-Governed AI Marketing Operating System.

It organizes AI into specialist marketing roles coordinated through shared governance and human oversight, enabling structured and repeatable marketing execution.

---

## Is Agent-A connected to Ahrefs?

No. Agent-A is an independent open-source project. It is not connected to
Ahrefs or to its AI marketing agent, which was also called "Agent A".

---

## Can I join the pilot?

Yes, if you work in GTM, SEO or digital marketing and already use Claude. You
run Agent-A on one real job and tell us what it missed. Pilots start on
18 January 2027, with five places.

[DM Vishal Solanki on LinkedIn](https://www.linkedin.com/in/vishal-solanki/) and say which field you work in.

---

## Is Agent-A free? Can I use it for client work?

Yes to both. It is released under the MIT License, so you can use it, change it
and use it in paid work. Keep the copyright notice with any copy of the files.
You need your own plan for the AI tool you run it in.

---

## Can I use the Agent-A name?

You can say your work is "built with Agent-A". The MIT License covers the
files, not the name, and trademark registration for Agent-A is in process. Please
give a modified version its own name, and don't suggest it is the official
project.

---

## Who owns what Agent-A produces for me?

The Agent-A project claims no rights over your output. Your AI provider's terms
and the law where you work still apply. AI can also repeat wording that belongs
to someone else, so check important copy before you publish it.

---

## Where does my business data go?

Agent-A has no server and no tracking. It is a set of text files that your AI
tool reads, so your data is handled under that tool's terms. Your business
context is saved in the `agent-a/` folder on your side. Don't put that folder in
a public repository.

---

## Will Agent-A replace my marketer or guarantee leads?

No. It is built for people who can judge the output. It does not guarantee
leads, rankings or revenue.

---

## Does Agent-A publish or send anything?

It is built to plan, draft and check work, and a human approves it. It has no
publishing tools of its own.

---

## Is Legal Review real legal advice?

No. It is an AI check for risky or unsupported claims. Ask a qualified lawyer
about anything that matters.

---

## What if Agent-A gets something wrong?

Expect that sometimes. Check the Double-Check list in every answer. If a role
missed something or made it up without a strike, [open an
issue](https://github.com/vishal-growth-marketing/Agent-A/issues). Leave out
private business details, because issues are public.

---

## Why was Agent-A created?

Most AI workflows rely on a single prompt or a general-purpose assistant to perform every marketing task.

Agent-A takes a different approach by assigning clear responsibilities to specialist Skills, coordinating them through Orchestrators, and maintaining consistency through Governance.

This results in a more transparent, collaborative, and scalable workflow.

---

## What does "Human-Governed AI" mean?

Human-Governed AI means that humans remain responsible for:

- Defining business objectives
- Approving execution plans
- Reviewing recommendations
- Making strategic decisions
- Publishing final deliverables

AI accelerates execution, but humans remain accountable for outcomes.

---

## Is Agent-A an autonomous AI agent?

No.

Agent-A is not designed to operate autonomously.

It is a collaborative framework where humans guide execution, AI specialists perform defined responsibilities, and governance ensures quality before publication.

---

## How does Agent-A work?

Agent-A follows a structured workflow:

1. A human defines the business objective.
2. The Team Leader plans the execution.
3. Specialist Skills perform their responsibilities.
4. Each Skill validates its own work before handoff.
5. Governance reviews the complete workflow.
6. A human approves the final deliverable.

---

## What is the 10–80–10 model?

Agent-A follows a Human-Governed execution model:

- **10% Human Direction** – Define goals, create the brief, and approve the execution plan.
- **80% AI Specialist Execution** – Skills execute work with continuous self-validation and structured handoffs.
- **10% Human Governance** – Review, approve, and publish the final outcome.

---

## What are Skills?

Skills are specialist AI roles focused on a single marketing responsibility.

Examples include:

- Market Research
- ICP Research
- Competitor Analysis
- Product Positioning
- SEO Strategy
- GEO Strategy
- Content Marketing
- Landing Page Strategy
- LinkedIn Strategy
- Demand Generation
- Sales Enablement
- Pipeline Measurement
- Marketing Audit

Each Skill has a clearly defined scope and responsibility.

---

## What are Orchestrators?

Orchestrators coordinate execution rather than performing specialist work.

Current Orchestrators include:

- Team Leader
- Reviewer
- Legal Review
- CMO
- Release Manager

They ensure work progresses through planning, validation, governance, and final approval.

---

## What is Governance?

Governance defines the shared operating standards used by every Skill and Orchestrator.

It provides:

- Common rules
- Quality standards
- Validation checkpoints
- Handoff requirements
- Documentation standards

Governance creates consistency across the entire workflow.

---

## What happens when a role breaks a rule?

It gets a strike. This exists to help you verify the output, because AI can be
lazy, miss points or make things up. The first strike means the work is redone. The second means
everything that role did is checked again and you are told before it
continues. The third retires the role for the rest of the task, and you
decide how to continue.

After every strike, the role must open its next response by acknowledging the
mistake. You see every strike in the Penalty Log, and
every answer lists what to double-check yourself.

Saying "I don't have this data" is never a strike. Inventing the data is.

---

## Can I use only one Skill?

Yes.

Each Skill is designed to be modular and can be used independently when appropriate.

However, the greatest value comes from combining Skills into a coordinated workflow.

---

## Can I add new Skills?

Yes.

Contributions are welcome.

New Skills should:

- Have a single responsibility
- Avoid overlapping existing responsibilities
- Follow the governance framework
- Integrate through structured handoffs
- Maintain documentation consistency

See `CONTRIBUTING.md` for contribution guidelines.

---

## Can I customize the workflow?

Yes.

Organizations can adapt workflows to their own processes while preserving the core principles of:

- Human governance
- Clear ownership
- Structured handoffs
- Continuous validation

---

## Which AI models are supported?

Claude is the recommended way to run Agent-A, because it installs as a plugin
and the skills load on their own.

The files are plain text, so you can also add them to ChatGPT, Gemini, Cursor
and others from the ZIP. That route is manual and has not been tested yet.

---

## Does Agent-A require coding?

No.

The framework is built entirely with Markdown documentation and structured workflows.

No programming knowledge is required to use or contribute to the framework.

---

## Is Agent-A a prompt library?

No.

Agent-A is an operating framework.

Prompts are only one part of the system.

The framework also includes:

- Governance
- Specialist Skills
- Orchestrators
- Workflows
- Documentation
- Design principles

These components work together to create a consistent marketing operating system.

---

## Who is Agent-A for?

B2B marketing professionals who work in GTM, SEO or digital marketing, already
use AI, and have to stand behind the result. They know enough to spot a wrong
answer, and Agent-A helps them do it faster.

Consultants, agencies and founders can use it too.

---

## Is Agent-A production-ready?

It is ready to use on real work with a human checking the output. It is still
early: the structure is checked automatically, but how the skills behave has
only been tested by hand on small, made-up cases. Wider tests and pilot users
come next, in the [build plan](build-plan.md).

---

## How can I contribute?

You can contribute by:

- Improving documentation
- Refining workflows
- Enhancing governance
- Adding new Skills
- Reporting issues
- Suggesting improvements

Please read `CONTRIBUTING.md` before submitting changes.

---

## Where should I start?

If you're new to Agent-A, follow this order:

1. Read the `README.md`
2. Explore the documentation in `docs/`
3. Review the Governance framework
4. Understand the Orchestrators
5. Explore the Specialist Skills
6. Try building your own workflow

This progression provides the context needed to understand how the framework fits together.
