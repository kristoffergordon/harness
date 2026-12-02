---
name: obsidian-projects
description: Read and update the user's Obsidian project vault (clients, projects, status, tasks). Use for project-status questions, adding or archiving a project or client, or filing Todoist items into projects.
---

# Obsidian projects

The user runs project management in one Obsidian **vault**: client folders, one overview note per project carrying frontmatter, and `Projects.base` rendering those notes as cards. The vault's own `CLAUDE.md` is the single source of truth for its layout, frontmatter keys and status values. This skill gets you to it and through it from any session.

## Steps

1. **Locate.** Run `projects.py --where` from this skill's folder. Done when it prints one path. If it exits with an error, pass `--vault` with the path the user gives you.
2. **Load conventions.** Read `<vault>/CLAUDE.md`. Done when you know the allowed status values, where a new project note goes, and the template to start from.
3. **Traverse.** Run `projects.py` for a TSV of every client and project: type, client, name, status, due, parent, path. This is the same data `Projects.base` shows, so answer overview questions from it. Open a project's overview note for its Goal and Tasks. Open working notes in the same folder only when the task needs their content.
4. **Change.** Edit frontmatter and body exactly as `CLAUDE.md` specifies. New notes start from `<vault>/Templates/`. When renaming, update every `client`, `parent` and wikilink that pointed at the old name.
5. **Check.** Re-run `projects.py`. Done when every changed note shows its new values and every project row has a client.

## Live data

- **Every save syncs** at once to the user's other devices through Obsidian Sync. Treat each edit as published. Archive by status instead of deleting, and move anything removed to the macOS Trash.
- **The vault holds client data.** Read only what the task needs. Keep client names and note content out of repos, skills, commits and external services.
- `Projects.base` views render only inside Obsidian. If the user wants a visual check, ask them to open it.
