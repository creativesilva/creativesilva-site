# 4-Agent Council Blueprint (reusable)

A repeatable way to stand up a hands-off team of AI agents for ANY project. Mr. Silva nudges; the agents coordinate through a shared log and briefs; the Builder (Claude Code) facilitates and keeps everything in sync. Clone this for a new project, swap the names, and go.

First proven on: PVHS Photography and Digital Arts curriculum (the "R.I.V.A." council), November 2026.

---

## 1. The team (roles never change, names do)

| Role | Platform | Does |
|---|---|---|
| **Quarterback** | Claude Chat (a project) | Plans, decides with the owner, delegates, keeps the log. The owner talks to this one. |
| **Builder** | Claude Code | Heavy builds, the repo, the live site, operates tools, facilitates and syncs the others. |
| **Specialist** | ChatGPT (a project) | The creative or production engine (images, drafts, research). Named per project. |
| **Auditor** | Gemini NotebookLM | Checks work against the sources, with citations. |
| **Owner** | You | Final approval on anything that goes live or costs money. |

---

## 2. The shared spine (every council needs these four)

1. **GitHub repo** with a `briefs/` folder and a `CLAUDE.md`. This is the bridge from Quarterback to Builder.
2. **Council Log** (one Google Doc). The single source of truth for decisions, as numbered entries. Every agent can be told `check log` to sync to it.
3. **Drive HQ** folder. Shared files and canon.
4. **Agent instructions plus context/source files.** Short instructions in each agent; detail in its source files.

---

## 3. The locked rules that work (carry these to every project)

- **check log**: on that trigger, any agent reads the latest Council Log before acting.
- **HANDOFF**: when an agent's thread fills, it posts a complete handoff brief so a fresh thread continues with zero loss.
- **Glanceable and sectioned** communication with the owner. One section at a time for big things. **Commands are given as one-click copy-paste blocks.**
- **Owner approval gate.** Nothing ships without the owner's yes. One builder at a time on a set of files. Branches only; the Quarterback deploys.
- **No student or personal data** in any AI context. No secrets in source code.
- **For image or media projects:** references are attached live by the Builder (never stored in sources); the prompt carries a numbered reference list in attachment order; every image is generated fresh, never edited (FRESH-001); block if a required reference is missing (REF-001).
- **Lock in what works:** after any decision that sticks, write it in the Council Log, update the memory, and update the docs. Same session.

---

## 4. Setup for a new project (who does what)

**The Builder (Claude Code) does, hands-off:**
- Create the repo scaffold: `QUARTERBACK_WORKFLOW.md`, `briefs/`, `CLAUDE.md` pointer, this blueprint.
- Create the Council Log (Google Doc) and the Drive HQ.
- Set up the ChatGPT Specialist and the Gemini Auditor through the browser (paste instructions, add sources).
- Keep all four in sync from then on.

**The owner does once (the only manual step):**
- Create the Claude Chat project and paste its Quarterback instructions. This is the one piece the Builder cannot reach from a tool, because it is the native Claude app. After that, just nudge.

---

## 5. The operating loop (hands-off)

1. **You nudge** the Quarterback with an idea or a screen capture.
2. It **plans and delegates**: a brief to the Builder for a build, a job to the Specialist for images or drafts, an audit to the Auditor. It **logs** the decision.
3. **You say `check log`** to sync any agent to the latest.
4. The **Builder builds** on a branch, shows you, you **approve**, it **ships** and logs it.

You are the thinker and the approver. The agents do the rest.

---

## 6. To clone this for a new project

1. Copy this blueprint and the `QUARTERBACK_WORKFLOW.md` into the new project's repo.
2. Pick the names (a new Quarterback, Specialist, and Auditor identity).
3. Tell the Builder (me) the project and its goal. I stand up the repo scaffold, the Council Log, the Drive HQ, and the ChatGPT and Gemini agents.
4. You create the Claude Chat project once and paste its instructions.
5. Nudge, and the council runs.

Everything that worked here carries over. Everything new that works gets locked in the same way.
