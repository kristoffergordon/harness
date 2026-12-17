---
name: power-of-ten
description: Audit a Python codebase against Holzmann's Power of Ten safety rules, rank the failures that matter, then fix the ones you pick or file them as Backlog.md tasks.
argument-hint: "[path or area]"
disable-model-invocation: true
---

# Power of Ten

Make a Python codebase safer, using the intent of [Holzmann's ten rules](https://spinroot.com/gerard/pdf/P10.pdf) rather than their C wording. Read [`RULES.md`](RULES.md) before scanning: it holds the Python translation and the Ruff codes.

The unit of work is a **failure scenario**: a concrete input or state, and the bad outcome it leads to. A rule deviation without one is noise.

Two phases, with the user's choice between them. The audit leaves the repo untouched.

## Phase 1: Audit

### 1. Scope

Tools cover the whole repo. Deep reading covers the **critical paths**.

If the user named an area, that is the critical path. Otherwise list the entry points (API routes, jobs, CLIs, scripts, consumers) and select those that write or delete data, call external services, handle auth or money, or run unattended. Follow each one down to its side effects.

State the selected paths and what you left out, then continue.

### 2. Scan

1. Run the repo's own linter, type checker and tests as configured. Record the results and what CI enforces. Skip a test run that would reach live services or real data, and say so.
2. Run the Ruff command in `RULES.md` over the whole repo.
3. Read the critical paths in full against every rule. Follow errors and return values across function boundaries: what does the caller do with the fallback value?

### 3. Triage

Open every candidate in context. Keep it only if you can write its failure scenario, and look for an existing guard (caller, framework, library default) before keeping it. Check library defaults in the installed version.

Where a probe is cheap, reproduce the failure with a throwaway script outside the repo, using fakes for network and storage. Label each finding **reproduced** or **from reading**.

Merge candidates that share a root cause. Leave general bugs, style and security review to other tools; mention a serious one in a single line after the findings.

### 4. Report

In chat, in this order:

1. **Scope:** paths read, paths left out, tools run and their results.
2. **Findings:** at most 10, ranked by consequence × likelihood, lower effort first on a tie. Each has:
   - title, rule number, `path:line`, reproduced or from reading
   - failure scenario
   - fix, and the behaviour it chooses: **fail loudly**, **retry** or **degrade visibly**
   - effort: S, M or L
3. **Scorecard:** one row per rule: `pass`, `findings`, `N/A` or `not checked`, with a short reason. `pass` covers only the scope you read.
4. **Plan:** for the top 3, the change, the test that proves it, and the lint rule that keeps it fixed (or "none exists").

If more than 10 survive, give the count of the rest. If none survive, say so and give the scorecard.

End by asking which findings to fix now and which to file as tasks for another agent. Phase 2 starts when the user has chosen.

## Phase 2: Fix or file

To file findings as tasks, follow [`TASKS.md`](TASKS.md). To fix them now, take the chosen findings one at a time, in ranked order:

1. **Red:** write a test that fails because of the failure scenario. Where the path has no tests, add only what this behaviour needs.
2. **Green:** make the smallest fix, with the behaviour stated in the finding. If the code forces a different choice, ask.
3. **Check:** run the full test suite, linter and type checker.
4. **Lock in:** enable the matching Ruff rule in the repo's config. If it exposes unrelated violations, limit it to the fixed area and report the rest.

Leave the changes uncommitted.

Close with a line per finding: the fix, the test that went red then green, the lint rule, and the remaining risk. Claim safety only for the failures that now have a test.
