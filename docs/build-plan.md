# Build Plan

What Agent-A builds each month, with one short update every Friday.
This is the working plan for Phase 4 (proof) in the [roadmap](../README.md#roadmap).

**Rule:** release a new version only when something useful changed. A week
with no release is fine. A week with no update is not.

---

## January 2027: tests

Goal: show that Agent-A behaves the way its methods say.

| Week of | Build |
|---|---|
| 4 Jan | Test cases for Team Leader and Reviewer, including the penalty system with planted mistakes |
| 11 Jan | Test cases for Legal Review and CMO |
| 18 Jan | Test cases for ICP Research and Product Positioning |
| 25 Jan | Fix what failed |

**Done when:** in the test cases, Agent-A stops when a required input is
missing, doesn't invent data, and its gates catch the planted problems. Each
planted violation earns a strike and appears in the Penalty Log, and honest
gaps earn none. A third strike retires the role.

## February 2027: real users

Goal: show that Agent-A is useful to people outside the project.

| Week of | Build |
|---|---|
| 1 Feb | Invite marketers to run it on a real brief |
| 8 Feb | Watch where they get stuck |
| 15 Feb | Fix the top problems |
| 22 Feb | Publish one real example, with permission |

**Done when:** someone outside the project finishes a real brief without help.

**Stop rule:** if nobody has by the end of February, stop adding features and
find out why.

## March 2027: what users ask for

Goal: build from real feedback, not guesses.

Each week, pick one fix or improvement from GitHub issues and user feedback.

**Done when:** people come back and use Agent-A a second time.

April onwards is planned at the end of March, from what users said.

---

## Weekly updates

Newest first. Three lines each: what changed, what failed, what's next.
Write "nothing" when that is the truth.

_First update: Friday 8 January 2027._
