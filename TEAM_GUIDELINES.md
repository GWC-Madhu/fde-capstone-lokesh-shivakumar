# GWC FDE Capstone — Team Guidelines

> This document covers repository structure, access rules, branch protection, pull request standards and commit conventions for all members of the GWC Forward Deployed Engineering Projects team.

---

## 1. Repository Structure

Each member has their own repository named `fde-capstone-<firstname-lastname>` under the [GWC-Madhu](https://github.com/GWC-Madhu) organisation.

All repositories follow the same folder structure based on the FDE Curriculum:

```
fde-capstone-<name>/
├── level-1-data-foundations/
│   ├── module-1-python-and-linux/
│   ├── module-2-modern-apis/
│   ├── module-3-cloud-and-networking/
│   └── module-5-llm-fundamentals/
├── level-2-data-analysis/
│   ├── module-4-containers-and-cicd/
│   ├── module-6-vector-search-and-rag/
│   ├── module-7-knowledge-graphs/
│   ├── module-8-multimodal-and-vision-ai/
│   ├── module-9-agents-and-langgraph/
│   └── module-11-legacy-integrations/
├── level-3-data-visualization/
│   ├── module-10-agent-orchestration/
│   ├── module-12-identity-and-access/
│   ├── module-13-ai-security/
│   └── module-14-observability/
├── level-4-mini-capstone/
│   ├── capstone-1-omniguard/
│   └── capstone-2-auditmesh/
├── CONTRIBUTING.md
└── TEAM_GUIDELINES.md
```

---

## 2. Access Control

| Rule | Detail |
|------|--------|
| Each member has **write access** only to their own repo | Cannot push to any other member's repo |
| Org owner has **full access** to all repos | For review, support and admin |
| All repos are **public** | Anyone with the link can view without a GitHub account |

---

## 3. Branch Protection Rules

The `main` branch is protected on every repository. The following rules apply:

| Rule | Setting |
|------|---------|
| Direct push to `main` | ❌ Blocked |
| Pull Request required | ✅ Mandatory |
| Peer approvals required | ✅ Minimum 1 |
| Stale review dismissal | ✅ Auto-dismissed on new commits |
| Conversations resolved | ✅ Required before merge |
| Force push | ❌ Blocked |
| Branch deletion | ❌ Blocked |

---

## 4. Branch Naming Convention

Always create a new branch before starting any work. Never work directly on `main`.

| Type | Pattern | Example |
|------|---------|---------|
| Topic work | `topic/<number>-<name>` | `topic/1.1-python` |
| Bug fix | `fix/<description>` | `fix/broken-import` |
| Capstone | `capstone/<name>` | `capstone/omniguard` |
| Update | `update/<description>` | `update/readme-level-2` |

```bash
# Create and switch to a new branch
git checkout -b topic/1.1-python
```

---

## 5. Commit Message Rules

Every commit message must follow this format:

```
<Action>: <What you did — be specific>
```

### Allowed Actions

| Action | When to use |
|--------|-------------|
| `Add` | New file, new code, new section |
| `Update` | Changes to existing work |
| `Fix` | Correcting a bug or mistake |
| `Remove` | Deleting unused files or code |
| `Refactor` | Restructuring without changing behaviour |
| `Docs` | README or documentation only |

### Good Examples
```
Add: Python CSV cleaner with input validation and error logging
Update: README for topic 2.1 with FastAPI endpoint examples
Fix: async task not awaited in concurrent API caller
Docs: Add notes and references for topic 6.2 vector databases
```

### Bad Examples
```
done                        ✗  too vague
fixed stuff                 ✗  not specific
wip                         ✗  do not commit work in progress to a PR
update readme               ✗  missing action prefix
```

---

## 6. Pull Request Rules

### PR Title Format

```
[Level X — Topic Y.Z] <What you completed>
```

**Examples:**
```
[Level 1 — Topic 1.1] Python CSV cleaner with class-based design
[Level 2 — Topic 6.3] Vanilla RAG pipeline with hybrid search
[Level 4 — Capstone C1.2] OmniGuard technical build complete
```

### PR Description Template

Every PR must include the following sections:

```
## What I built
<!-- One to three sentences describing what you built for this topic -->

## How to run
<!-- Steps to run or test your submission -->
1. 
2. 

## Checklist
- [ ] Code runs without errors
- [ ] README updated with notes and references
- [ ] All tasks in the topic README ticked off
- [ ] No hardcoded secrets or API keys
- [ ] Peer review requested

## Notes for reviewer
<!-- Anything specific you want the reviewer to check or any known issues -->
```

---

## 7. Review Guidelines

When reviewing a peer's PR:

- **Check the code runs** — clone the branch and test if possible
- **Check the README** — is it updated with notes, what was learned, references?
- **Check tasks** — are the checkboxes in the topic README ticked off?
- **Leave specific comments** — point to the exact line if something needs changing
- **Approve only when satisfied** — do not rubber-stamp approvals

**Response time:** Try to review within **24 hours** of being requested.

---

## 8. Workflow — Step by Step

```bash
# Step 1: Make sure your main is up to date
git checkout main
git pull origin main

# Step 2: Create a branch for the topic
git checkout -b topic/1.1-python

# Step 3: Do your work, then stage and commit
git add .
git commit -m "Add: Python CSV cleaner with input validation and error logging"

# Step 4: Push your branch
git push origin topic/1.1-python
```

Then on GitHub:
1. Click **Compare & pull request**
2. Fill in the PR title and description using the format above
3. Request a review from a peer
4. Address any review comments
5. Once approved and all conversations resolved → **Merge pull request**
6. Delete the branch after merging

---

## 9. Team Repositories

| Member | Repository |
|--------|-----------|
| Deep Nikhil Raj | [fde-capstone-deep-nikhil-raj](https://github.com/GWC-Madhu/fde-capstone-deep-nikhil-raj) |
| Eswar Suriya Pradhan | [fde-capstone-eswar-suriya-pradhan](https://github.com/GWC-Madhu/fde-capstone-eswar-suriya-pradhan) |
| Lokesh Shivakumar | [fde-capstone-lokesh-shivakumar](https://github.com/GWC-Madhu/fde-capstone-lokesh-shivakumar) |
| Sheik Ismail | [fde-capstone-sheik-ismail](https://github.com/GWC-Madhu/fde-capstone-sheik-ismail) |
| Aakash Raj | [fde-capstone-aakash-raj](https://github.com/GWC-Madhu/fde-capstone-aakash-raj) |
| Abu Bakkar | [fde-capstone-abu-bakkar](https://github.com/GWC-Madhu/fde-capstone-abu-bakkar) |
| Khirthika Dhandapani | [fde-capstone-khirthika-dhandapani](https://github.com/GWC-Madhu/fde-capstone-khirthika-dhandapani) |
| Lavanya Kannan | [fde-capstone-lavanya-kannan](https://github.com/GWC-Madhu/fde-capstone-lavanya-kannan) |

---

## 10. Quick Reference Card

```
Branch:   topic/<number>-<name>
Commit:   Add/Update/Fix/Remove/Refactor/Docs: <specific description>
PR Title: [Level X — Topic Y.Z] <What you completed>
Merge:    Only after 1 approval + all conversations resolved
Push to main: ❌ Never directly
```

---

*GWC DATA.AI · FDE Curriculum · Levels 1–4*
