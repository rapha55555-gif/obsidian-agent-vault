# Obsidian Agent Vault

![Python](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white) ![Obsidian](https://img.shields.io/badge/Obsidian-vault-7C3AED?logo=obsidian&logoColor=white) ![Dependencies](https://img.shields.io/badge/dependencies-none-success) ![License](https://img.shields.io/badge/license-MIT-blue)

An **Obsidian vault template** that serves as the shared memory of a project, maintained by **five specialised LLM agents** under human control. I built it to run the strategy, decisions and execution of a B2B AI startup, then reused it as the agent memory of other projects.

The core idea: **a decision is not a proof.** The vault keeps "what we chose" apart from "what we have shown to work". Agents may *propose* changes, but only a human can approve a structural one.

> This repository holds the **template**: structure, agent roles, governance rules, note templates and the audit tool, plus a few **fictitious example notes** (one decision, one hypothesis, one action, one contradiction, one Canvas). The original startup's strategy notes are private and not included.

## How it works

```mermaid
flowchart TD
    A["New discussion<br/>00 - Inbox/"] --> B["Coding agent reads AGENTS.md<br/>(Codex, or Claude Code via CLAUDE.md)"]
    B --> C1["01 Extractor"]
    B --> C2["02 Status arbiter"]
    B --> C3["03 Critic"]
    B --> C4["04 Planner"]
    B --> C5["05 Archivist"]
    C1 & C2 & C3 & C4 & C5 --> D["Proposal report<br/>09 - Revues/REV-*.md"]
    D --> E{"Human review"}
    E -- approved --> F["Registers updated"]
    E -- rejected --> G["No change"]
    F --> H["vaultctl audit<br/>structure + governance rules"]
```

| Agent | Job |
|---|---|
| **01 Extractor** | Pulls new ideas, claims, requests and explicit decisions out of a discussion |
| **02 Status arbiter** | Sorts each item into decision, hypothesis, proposal or evidence, and compares it with the registers |
| **03 Critic** | Flags contradictions, reversals, omissions and risks |
| **04 Planner** | Turns approved items into actions with dependencies, priority and a definition of done |
| **05 Archivist** | Keeps names, links and summaries clean, removes duplicates, empties the inbox |

The agents are **working roles** described in Markdown (`08 - Agents/`). A coding agent runs them as sub-agents when it can, or one after another when it cannot. Nothing runs without a human starting it, and nothing outside the vault is collected silently.

## Governance model

Every structured note has YAML frontmatter with `id`, `type`, `statut`, `date`, `source` and `preuve` (evidence). Each type has a fixed set of statuses:

| Type | Allowed statuses |
|---|---|
| `decision` | `retenue` (adopted), `a_confirmer`, `remplacee`, `abandonnee` |
| `hypothese` | `a_tester`, `en_test`, `confirmee`, `refutee`, `suspendue` |
| `action` | `a_faire`, `en_cours`, `bloquee`, `faite`, `annulee` |
| `idee` | `discutee`, `a_explorer`, `abandonnee`, `integree` |

History is never erased: a reversed decision is marked `remplacee` and the conflict is recorded in a contradictions note.

## `vaultctl`: the audit tool

A standard-library Python CLI (no dependencies) that checks the vault's **structure**:

- required metadata on every note, duplicate IDs and duplicate titles
- statuses that are not allowed for the note's type
- **governance rules**: no confirmed hypothesis without evidence, no adopted decision without a source, no finished action without a trace
- broken wiki-links (Unicode-safe: macOS NFD file names match NFC links)
- Obsidian **Canvas** files: invalid JSON, missing target notes, broken edges

```bash
python3 tools/vaultctl.py audit                 # print the report; exits 1 if any ERROR
python3 tools/vaultctl.py audit --write-report  # also writes 09 - Revues/Rapport audit automatique.md
python3 tools/test_vaultctl.py                  # unit tests: clean template + every rule fires on a broken vault
```

The audit checks structure, **not meaning**: it cannot spot two notes that contradict each other. That is the Critic agent's job, with a human checking the result.

## Vault layout

```
ACCUEIL.md          Home page: current state and quick links
00 - Inbox/         New discussions waiting to be processed
01 - Cartes/        Canvas map (example)
06 - Gouvernance/   Rules, decision and hypothesis registers, contradictions, notes
07 - Execution/     Actions and the 3-priority roadmap
08 - Agents/        The five agent roles + orchestration prompt
09 - Revues/        Agent proposal reports and audit output
10 - Templates/     Decision, hypothesis, action, idea, discussion, review
99 - Archives/      Reversible archive (nothing is deleted)
AGENTS.md           Protocol read by the coding agent (CLAUDE.md imports it)
tools/              vaultctl.py + tests
```

## Getting started

1. Clone the repo, then in Obsidian choose **Open folder as vault**.
2. Read `ACCUEIL.md`, then `08 - Agents/Mode d'emploi - Agents.md`.
3. Drop a dated discussion summary into `00 - Inbox/`.
4. Open the folder in Codex or Claude Code and paste `08 - Agents/PROMPT - Traiter une discussion.md`.
5. Review the proposal in `09 - Revues/`, approve what you agree with, then run the audit.

*Note: the vault content and statuses are in French. A French getting-started note is in `Guide de demarrage.md`.*

## Tech stack

Obsidian (Markdown, Canvas, wiki-links) · LLM coding agents (Codex, Claude Code) · AGENTS.md protocol · Python 3 standard library
