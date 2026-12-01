# Quarterback Workflow v1
**Owner:** Mr. Silva | **Created:** 2026-11-30 | **Applies to:** every project built with Claude, ChatGPT, Claude Code, and Gemini NotebookLM

This file explains how one project team of AI agents works together, with Claude Chat as the quarterback. Put a copy in every project repository (or link to it from that repository's `CLAUDE.md`), so any Claude Code session follows it.

---

## 0. This project's bindings (creativesilva-site)

| Role | Agent name | Platform |
|---|---|---|
| Quarterback | **R.I.V.A. PV CHAT** | Claude Chat (the "R.I.V.A. PV CHAT" project) |
| Builder | **R.I.V.A. PV CODE** | Claude Code (the "R.I.V.A. PV TA" desktop folder) |
| Strategist | **V.E.R.A.** | ChatGPT project "PVHS V.E.R.A | Content Generator" |
| Auditor | **L.Y.R.A.** | Gemini NotebookLM |
| Owner | **Mr. Silva** | - |

- **Repository:** `creativesilva-site` (this repo).
- **Council Log:** https://docs.google.com/document/d/12KNJTcTGIwnNawqKpUORGChCFFNTxZ45Aca5e3BaAg4/edit
- **Drive HQ:** `PVHS_Curriculum_HQ` (source files in `00_Team_Command`).
- **Naming at a glance:** agent and session names end in **CODE** (Claude Code) or **CHAT** (Claude Chat) so you always know which platform you are in.

---

## 1. The team

| Agent | Platform | Role | Owns |
|---|---|---|---|
| **R.I.V.A. (Quarterback)** | Claude Chat (project chat) | Plans, coordinates, approves with the owner, makes small fixes, deploys, keeps the log | Decisions, the Council Log, briefs, reviews, deploys |
| **Builder** | Claude Code | Heavy builds from a written brief | Code changes on a branch, tests, commits |
| **V.E.R.A. (Strategist)** | ChatGPT project | Logic specs, research, second opinions, image generation | Specs, research notes, images |
| **L.Y.R.A. (Auditor)** | Gemini NotebookLM | Audits work against the project's source documents only | Audit findings |
| **Owner** | Mr. Silva | Final approval on design, scope, spending, and anything that goes live | Approvals |

**Rules for the team**
- The owner has final approval. Nothing goes live without it.
- People keep authority over their own personal data, health information, and consent.
- Only one builder works on a codebase at a time, either the quarterback or one Claude Code session, never both on the same files.
- Every agent marks its own work as **APPROVED** or **PROPOSED**.

---

## 2. Shared places

| Place | Purpose |
|---|---|
| **GitHub repository** (private) | The code, the `CLAUDE.md` rules file, and the `briefs/` folder. This is the bridge between Chat and Code. |
| **Council Log** (Google Doc in the project's Drive folder) | Numbered decision entries. The single source of truth for what was decided and why. Also a source in the NotebookLM notebook, so the auditor stays current. |
| **Project Drive folder** | Planning files, specs, evidence, and dated backups (`01_Planning`, etc.). |
| **ChatGPT project** | The strategist's instructions and source files. One working thread at a time. |
| **NotebookLM notebook** | The auditor's sources: the Council Log, the design framework, and the specs. |

---

## 3. The pipeline: Chat to Code and back

1. **Plan (Chat).** The owner brings an idea or a screen capture. The quarterback asks only what is needed, checks with the strategist if logic or research is involved, and writes a proposal.
2. **Approve (Owner).** The owner approves, changes, or rejects. The quarterback logs the decision as a Council Log entry and sends "Check log" to the strategist.
3. **Brief (Chat to GitHub).** For a big job, the quarterback commits a brief to `briefs/YYYY-MM-DD_Feature_Name.md` in the repository (format in section 6).
4. **Launch (Chat).** The quarterback starts a Claude Code session with a one-time scheduled task. Its prompt: *"Read `briefs/<file>.md` and `CLAUDE.md`. Build it on a new branch named `feature/<name>`. Run the tests. Commit and push the branch. Do not deploy. Write a short report at the end of the brief."* The owner can also start one by hand (section 5).
5. **Build (Code).** The builder works on its branch only, runs the tests, pushes, and adds a **Build report** to the bottom of the brief.
6. **Review (Chat).** The quarterback pulls the branch, checks it against the brief, previews it, and shows the owner screen captures. The auditor can check it against the source documents.
7. **Ship (Chat).** After owner approval, the quarterback merges, deploys, verifies the live result, logs it, and sends "Check log".

Nothing is copied and pasted between platforms. GitHub carries the brief to Code, and the Council Log carries decisions to the strategist and the auditor.

---

## 4. When to use which

| Use **Claude Chat** (quarterback) | Use **Claude Code** (builder) |
|---|---|
| Planning, decisions, approvals | A new screen or major feature |
| Small fixes: spacing, fonts, one broken button, one screen | Work that touches many files at once |
| Research, documents, the Council Log | Security rules, database changes, refactors |
| Coordinating the strategist and the auditor | Long build days with many test runs |
| Anything from the phone | Whenever the chat feels slow or starts forgetting things (it is full) |

**Signs it is time for Code:** the job needs more than about three files changed, it needs its own test plan, or the quarterback's chat is getting long.

---

## 5. Starting Claude Code by hand

1. Open the Claude desktop app's **Code** tab, or go to claude.ai/code.
2. Choose the project's GitHub repository.
3. Type: *"Read `briefs/<file>.md` and `CLAUDE.md`, then build it on a new branch."*

---

## 6. Templates

### 6a. Brief (`briefs/YYYY-MM-DD_Feature_Name.md`)
```markdown
# Brief: <Feature name>
**Date:** YYYY-MM-DD | **Status:** APPROVED by owner | **Council Log:** Entry ###

## Goal
One or two sentences on what the owner wants and why.

## Approved decisions
- Bullet list of exactly what was approved. Nothing beyond this.

## Out of scope
- What not to touch.

## Files likely involved
- path/to/file: what changes there

## Data rules
- Personal values stay out of source code. Use synthetic test data.

## Acceptance checks
- [ ] Check the builder must pass, written so anyone can verify it
- [ ] Tests pass
- [ ] Works on a phone-sized screen

## Build report (builder fills in)
- Branch:
- What changed:
- Tests run and results:
- Open questions for the owner:
```

### 6b. `CLAUDE.md` (repository root)
```markdown
# <Project> | Rules for Claude sessions
## Who decides
- Owner: final approval. Build only what is approved.
- Decisions live in the Council Log (<Doc link or ID>), current through Entry ###.
## Writing rules
- Never use em dashes. Address the owner as "Mr. Silva". Plain English.
- Guide technical steps two or three at a time.
## Data rules
- No personal values or secrets in source code. Synthetic data for tests.
## Design
- <Design framework and skin>. Preserve approved artwork.
## Code map
- <file>: <what it does>
## Build and deploy
- <commands>. Builders never deploy; the quarterback deploys after approval.
## Workflow
- Follow QUARTERBACK_WORKFLOW (briefs in `briefs/`, one builder at a time, branches only).
```

### 6c. Council Log entry
```text
ENTRY ### | YYYY-MM-DD | <Title>
Status: APPROVED or PROPOSED
What: <the decision or change, in plain English>
Why: <the reason, including the owner's own words where useful>
Details: <numbers, files, sources>
Signed: <agent name and platform>
```

### 6d. Thread handoff brief (when a chat or ChatGPT thread fills up)
```markdown
# <Project> | Handoff Brief
**Date** | **From** | **For** (new thread)
1. Team and standing rules
2. What the product is today
3. Recent work (log entries)
4. Open items: decided vs proposed
5. Pending items
6. Requests to the new thread (read the log through Entry ###, confirm)
```

---

## 7. Standing rules for every agent
- **No em dashes,** anywhere.
- **File names:** `YYYY-MM-DD_ProjectName_Version` with underscores, for example `2026-11-30_Source_v1.2.zip`.
- **One image per request** when asking the strategist to generate images.
- **Proof before sending.** Prompts and specs are checked against the source material, not guessed.
- **Ask, don't assume,** when the owner's intent is unclear. A wrong guess wastes tokens and trust.
- **Back up after every milestone:** commit to GitHub and drop a dated zip in Drive.
- **Log, then notify:** every decision goes in the Council Log, then "Check log" goes to the strategist.
- **Personal and health data** is shared among agents only as far as the owner and the person it belongs to have agreed.
