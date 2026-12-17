# File findings as Backlog.md tasks

Each task goes to an agent that has seen neither this conversation nor this skill. The task text is all it gets, so carry over the evidence and the decisions.

## 1. Prepare

Run `backlog instructions task-creation` and follow it. This file adds only what is specific to audit findings.

If the repo has no Backlog.md project, ask before running `backlog init`: it adds files to the repo. Point `--agent-instructions` at the instruction file the repo already uses (`claude` or `agents`), so the implementing agent learns the workflow. Task text describes unfixed weaknesses, so if the repo is public or belongs to a client, say so and ask where the tasks may live.

Search existing tasks for each finding. Link to a match instead of filing it twice.

## 2. Draft

One finding is one task, sized for one pull request. Split a finding that needs more; merge findings only when one change fixes both.

If the repo cannot run a test yet, the first task is the minimum test and lint setup. Every fix that needs a test depends on it. Add other dependencies only where one fix cannot be verified without another. Where independent tasks edit the same function, say so in both.

Each task has:

- **Title:** the safe behaviour, as an outcome ("Report understaffed roles as partial").
- **Description:** the failure scenario and why it matters; reproduced or from reading, with the smallest steps that show it; the chosen behaviour (fail loudly, retry or degrade visibly) and any limits the user agreed; the audited commit. Probe scripts are temporary, so describe the steps instead of pointing at the file.
- **Acceptance criteria:**
  - the observable behaviour in the failure scenario
  - a test covers that scenario, and was seen failing before the fix
  - the Ruff rule that keeps it fixed is enabled, if one exists
  - existing tests, linter and type checker pass
- **References:** repo-relative file paths. Name the function in the description, since line numbers go stale.
- **Label** `power-of-ten`, **type** `bug` (or `chore` for tooling), and **priority** from the ranking.

Describe the outcome and leave the approach open: the implementing agent plans against the code as it is then.

A finding marked "from reading" gets a first criterion to reproduce it, and to close the task with the evidence if it does not occur.

## 3. Confirm

Show the drafts as a table: title, priority, dependencies, and the decision each one fixes in place. List every choice the user has not made yet, such as a timeout or a size cap, with your recommendation. An agent cannot ask later, so settle these now.

Create the tasks once the user approves.

## 4. Create

Create in dependency order, using the returned IDs for `--dep`. Single-quote arguments that contain backticks.

Then read each task back with `backlog task view <id> --plain` and check it against the list above.

Report the IDs and titles, which tasks can start now, and which wait on what. Leave the files uncommitted, and mention that an agent in another worktree or clone sees them only after a commit.
