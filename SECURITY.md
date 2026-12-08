# Security Policy

## What this covers

Agent-A is a set of Markdown instructions plus a small validation script.
It runs no servers and handles no credentials, but its instructions shape
what an AI assistant does in your workspace. Report anything that could
make Agent-A:

- cause an assistant to run unexpected commands or touch files outside
  the user's `agent-a/` folder
- leak business context from `agent-a/` into public output
- be used for prompt injection when it reads third-party content

## Supported versions

Only the latest release on `main` receives fixes.

## Reporting a vulnerability

Please don't open a public issue. Use GitHub's
[private vulnerability reporting](https://github.com/vishal-growth-marketing/Agent-A/security/advisories/new)
for this repository. Include the file and section, what an assistant did,
and how to reproduce it.

You'll get an acknowledgement within 7 days. If the report is accepted, the
fix ships in the next release and you'll be credited unless you ask not
to be.
