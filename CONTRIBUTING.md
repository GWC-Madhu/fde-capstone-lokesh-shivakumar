# Contributing Guide

## Branch Rules

- **Direct pushes to `main` are blocked.**
- All work must go through a Pull Request (PR).
- At least **1 peer approval** is required before merging.
- Stale approvals are dismissed when new commits are pushed.
- All PR conversations must be resolved before merging.

---

## Workflow

### 1. Create a branch for your work
```bash
git checkout -b topic/1.1-python
```
Name your branch after the topic you are working on.

### 2. Do your work, commit and push
```bash
git add .
git commit -m "Add Python basics — topic 1.1"
git push origin topic/1.1-python
```

### 3. Open a Pull Request
- Go to your repo on GitHub
- Click **Compare & pull request**
- Add a clear title and description of what you completed
- Request a review from a peer

### 4. Peer Review
- Any **one** team member must review and approve the PR
- Reviewer should check: code quality, README updated, tasks ticked off
- Leave comments if changes are needed

### 5. Merge
- Once approved and all conversations resolved, click **Merge pull request**
- Delete the branch after merging

---

## Branch Naming Convention

| Type | Pattern | Example |
|------|---------|---------|
| Topic work | `topic/<number>-<name>` | `topic/1.1-python` |
| Bug fix | `fix/<description>` | `fix/broken-import` |
| Capstone | `capstone/<name>` | `capstone/omniguard` |

---

## Commit Message Format

```
<action>: <what you did>
```

Examples:
- `Add: Python CSV cleaner with error handling`
- `Fix: async task not awaited`
- `Update: README for topic 2.1`

---

## Rules Summary

| Rule | Setting |
|------|---------|
| Direct push to `main` | ? Blocked |
| PR required | ? Yes |
| Approvals needed | ? 1 peer |
| Stale review dismissed | ? Yes |
| Conversations resolved | ? Required |
| Force push | ? Blocked |
| Branch deletion | ? Blocked |
