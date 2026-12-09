# Agent-A — Instructions for Claude Code in this repository

This repository is both the source of Agent-A and an installable Claude
plugin. This file applies when someone opens the repo itself in Claude
Code — to contribute to it, or to run Agent-A without installing it.

## Running Agent-A from a clone (without installing the plugin)

Act as Team Leader: open `orchestra/team-leader/SKILL.md` and follow it.
Wherever a skill says `${CLAUDE_PLUGIN_ROOT}`, read it as the repository
root. Business context goes in `agent-a/execution.md` in the working
folder, created from `templates/execution.md` (Team Leader setup explains
how). Never commit a real company's `agent-a/` folder to this repo.

## Repository layout

```
.claude-plugin/   plugin.json + marketplace.json (install manifests)
governance/       framework rules every role reads (constitution, gates, handoffs, method, output)
orchestra/<role>/SKILL.md   Team Leader + the four gates
skills/<skill>/SKILL.md     the thirteen specialist skills
templates/        files copied into a user's agent-a/ folder during setup
docs/             explanation for humans
scripts/          repository checks run in CI
```

## Contributing rules

- One role per folder, one `SKILL.md` per role. The folder name must equal
  the `name:` in its frontmatter.
- Every `description:` says what the skill does **and** when to use it —
  that sentence decides when Claude loads the skill.
- Every specialist skill has a METHOD (Inputs, Where the data comes from,
  Steps, If data is missing, Done when) and an OUTPUT template, following
  `governance/method-standard.md`. The validator enforces this.
- Gates follow `governance/quality-gates.md`: Reviewer and CMO always run;
  Legal Review and Release Manager only when triggered.
- Reference shared files as `${CLAUDE_PLUGIN_ROOT}/<path>`, never with
  relative paths like `../governance/`.
- Business-specific facts never go in this repo. They belong in the user's
  `agent-a/` folder.
- Before opening a PR, run:

  ```bash
  python3 scripts/validate_repo.py
  claude plugin validate .
  ```

- AI-authored PRs name the assistant in the PR description (see
  `CONTRIBUTING.md`).
