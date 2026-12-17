# Decisions

Newest last. Record what was refused and why, so it is not re-proposed. Skip routine steps.

### 1 · Claude Code only
Not Pi, Codex, or a shared harness-neutral layer. Revisit if a second harness is used regularly.

### 2 · Per-entry symlinks, not a linked `skills/` directory
`install.sh` links each skill individually into `~/.claude/skills/`. On client machines other skills may already exist there, and linking the whole directory would replace them.

### 3 · `local/` for anything client- or employer-specific
The repo is public. `local/` is gitignored but still linked by `install.sh`, so internal skills deploy without being published.

### 4 · Not adopted from Simon's coding-harness (for now)
Pi extensions, probes suite, sandbox and read-routing layers, `stay-awake`. They solve problems of a multi-harness setup. Revisit individual pieces only when a concrete problem shows up.

### 5 · Inherited skills stay until used
The Pocock-derived skills remain as a baseline. Keep, rewrite, or delete each based on whether it gets invoked.

### 6 · Removed `grill-with-docs`; no `domain-modeling` skill
`grill-with-docs` was a one-line wrapper around a `/domain-modeling` skill this repo never had. Client repos may not want `CONTEXT.md`/ADR files, so the docs-writing step was dropped from `improve-codebase-architecture` as well. Reading `CONTEXT.md`/ADRs when they exist is kept. Revisit if domain docs become a regular deliverable.

### 7 · Removed `/codebase-design` references
`improve-codebase-architecture`, `tdd` and the HTML report pointed at a skill this repo never had. The seven-term vocabulary (module, interface, depth, seam, adapter, leverage, locality) now lives inline in `improve-codebase-architecture`; the terms are no longer defined, only named. The "deletion test" and related principles were dropped. Revisit if the architecture skill's output uses these terms inconsistently.

### 8 · First skill batch from Simon and Pocock
Added: `to-questionnaire`, `explain-code`, `diagnose-failure`, `primary-source-research`, `technical-writing`, `over-engineering-audit`, `handoff`, `humanize-writing`, `wizard`, `writing-for-agents`. Chosen for consulting, strategy and devops work (discovery, entering unfamiliar client repos, handovers, deployment walkthroughs).
Left out on purpose: anything tied to Backlog.md or GitHub-issue workflows (`to-spec`, `to-tickets`, `wayfinder`, `triage`), TypeScript-only skills, and Pi-specific tooling. Subagent delegation (`bulk-read`, `test-log-analyst`, `present`) was removed from the copied skills rather than ported.
Review after about two weeks of use. Delete what was not invoked.

### 9 · Own hooks instead of copying Simon's or Pocock's
Simon's bash guard is 512 lines and his verifier needs a Python fingerprinter; Pocock's guard regex-matches the raw command, so a commit message that mentions `reset --hard` is blocked. `guard_bash.py` parses commands into arguments instead. Plain `git push` is deliberately not blocked (Pocock blocks it): Claude should be able to push when asked, and the normal permission prompt covers the rest. Revisit if an unwanted push slips through.

### 10 · Verifier is opt-in per project and content-trusted
`.agent/verify.sh` is repo-controlled code run by a hook with no prompt, which is a code-execution path on client repos. It runs only after `verify-trust.sh` approves its exact hash, so Claude editing the verifier to make it pass also revokes trust. Taskfile discovery from Simon's version was dropped; add it if a project needs it.

### 11 · Hooks registered by merging into settings.json, not by linking it
Linking `settings.json` (Simon's approach) would overwrite client-specific permissions and settings. `scripts/merge_settings.py` adds only missing hook entries and backs the file up. Alternative not taken: shipping hooks as a Claude Code plugin, which avoids editing settings but may be restricted on client machines and cannot carry `CLAUDE.md`. Revisit if the merge proves fragile.

### 12 · Claude app skills are built from the repo, not authored there
Sources: claude.ai uploads are manual per-skill zips and do not sync with Claude Code in either direction, apart from Claude Code downloading app skills. So `app-skills.txt` selects the skills that need no repo or shell (`grill-me`, `to-questionnaire`, `humanize-writing`, `technical-writing`) and `scripts/package_app_skills.py` builds the zips. Code-centric skills (`tdd`, `diagnose-failure`, `explain-code`, `wizard` and so on) are not ported: they have nothing to work on in chat. Better app skills are probably new, consulting-native ones (proposals, workshop design, decision memos) rather than ports.
Renamed `grilling` to `grill-me` because the app requires the folder name to equal the `name` field.
Open: the app's description limit is documented as 1,024 characters in one place and 200 in another; two skills exceed 200. Upload `humanize-writing` first to find out.
Revisit: shipping everything as a plugin would put skills and hooks on one account-synced path, but plugin sync needs a claude.ai sign-in, which may not hold on client machines.

### 13 · Three consulting-native skills, written here rather than ported
`decision-memo`, `workshop-design` and `meeting-to-actions` are original, built for consulting and strategy work and for both the app and Claude Code. Each has a "challenge the brief" step because the stated preference is a sparring partner, not a formatter: the memo skill must consider "do nothing" and the cheapest alternative, the workshop skill must ask whether a workshop is the right format, and the meeting skill refuses to invent owners or dates. Descriptions are under 200 characters on purpose.
Not yet exercised on real tasks. Review after two weeks of use, like the rest.

### 14 · Removed own `workshop-design`; fixes from the first review
The Implement account already syncs a much fuller `workshop-design` (Design Star, before-during-after, SessionLab export). A same-named local skill wins by name, so it shadowed the better one in Claude Code and would have competed with it in the app. Deleted it and dropped it from `app-skills.txt`; `decision-memo` and `meeting-to-actions` stay because the account has no equivalent. Decision 13's workshop part is superseded.
`verify-turn.sh` now resolves the project dir with `pwd -P`, matching `verify-trust.sh`; before, trust never matched through a symlinked path (macOS `/var` vs `/private/var`), so the verifier silently never ran.
Not done: the Pocock plugin also provides `tdd`, `wizard`, `grill-me` and `writing-for-agents` under its own namespace. Redundant, not conflicting. Decide whether to uninstall the plugin or delete the local copies.

### 15 · Repo renamed `skills` to `harness`
The repo already carries `CLAUDE.md`, hooks and an installer, and is meant to grow beyond skills. Renamed on GitHub while there is one clone. The local folder keeps its old name on purpose: every symlink in `~/.claude` points at it, and the folder name affects nothing. The `skills/` subfolder stays. Still Claude Code only (#1); the name does not claim otherwise.

### 16 · Self-verifier and secret-path deny rules, from the second look at Simon's harness
This repo now has `.agent/verify.sh` (runs `hooks/test/run.sh`), so the verify-turn hook checks edits to the harness itself. Simon's pre-commit hook was not copied: the Stop hook already runs the same checks.
Secret paths are blocked with Claude Code's own `permissions.deny`, merged by `merge_settings.py` from `scripts/settings.fragment.json` (renamed from `hooks.fragment.json`), instead of a custom sandbox like his. Only Read rules, so Bash `cat` is not covered. `.env.example` and similar stay readable on purpose; only `.env`, `.env.local`, `.env.*.local` and `.env.production` are denied. Revisit if a secret file shows up under another name.
Not adopted: his read-routing to a cheaper model (no measured saving, and it sends client files to a second call) and per-area `decisions/` files (this file is too small to need them).

### 17 · `research` replaces `primary-source-research`
Pocock's `research` (background agent, findings written to a Markdown file) and Simon's `primary-source-research` (inline) had overlapping model-invoked triggers, so either could fire. Kept `research`.

### 17 · `obsidian-projects` skill points at the vault's `CLAUDE.md` instead of copying it
The vault's `CLAUDE.md` owns the layout, frontmatter keys and status values. The skill only finds the vault (Obsidian's own `obsidian.json`, picking the vault that contains `Projects.base`), loads that file, and lists clients and projects with `projects.py`. That keeps the conventions in one place and keeps the vault path, client names and employer out of this public repo. Model-invoked because sessions started outside the vault have to reach it on their own. macOS only, because of where Obsidian keeps `obsidian.json`.

### 18 · `power-of-ten` applies the rules' intent, and fixes what the user picks
Literal rules were rejected: on four local Python repos, "two assertions per function" alone meant about 212 violations across 106 functions. A finding needs a concrete failure scenario instead. Python only; no C compliance mode. No custom scanner, because Ruff covers the mechanical part. Unlike `over-engineering-audit` it goes on to fix, after the user has chosen, because a report alone makes nothing safer. Revisit if the top findings are not worth fixing in practice.

### 19 · `power-of-ten` files findings as Backlog.md tasks, inside the same skill
Not a separate `to-backlog` skill: the findings live in the audit's conversation, and nothing else needs it yet. Extract it if a second audit skill wants the same output. `to-issues` was not reused because it expects an issue tracker, slices features and leaves out file paths. Partly reverses #8, which left out Backlog.md workflows: it is now in use in a local project. `ralph/` still reads `issues/*.md` and does not pick these tasks up.
