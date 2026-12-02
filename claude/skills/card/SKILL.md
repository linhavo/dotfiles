---
name: card
description: Implement a YouTrack card end-to-end, from approach to PR.
argument-hint: <card-id, e.g. DG-796>
disable-model-invocation: true
---

Start work on $ARGUMENTS.

1. Read the card from YouTrack. Done when you can state its done-criteria in one line.
2. Explore the code it touches (explorer subagent for wide areas). Done when every file the change needs is named with `file:line`.
3. List 2–3 approaches by **footprint**, each with the `file:line` of the existing mechanism it builds on. Take the smallest footprint. When footprints differ (shared hooks, app-wide defaults, new props, BE + FE), show them one line each and let the user pick. Done when the approach is chosen, by the user whenever footprints differ.
4. Build it. A few files: build it yourself. Otherwise write a spec (Files, Behavior, Constraints incl. the chosen approach, Done when, Verify) for an implementer subagent that reads and follows `~/.claude/plugins/cache/claude-plugins-official/mattpocock-skills/*/skills/**/implement/SKILL.md`, and reports any smaller footprint it finds, with its `file:line`. Done when you have reviewed the `git diff` against the spec and the Verify command passes.
5. Land each round in the main checkout as normal commits: fast-forward or apply onto its branch, keeping the user's uncommitted edits (patch backup first). Done when `git status` there shows the change.
6. Check the result in code against its real target: the layout a skeleton mirrors, cursor and hit area, glossary `UI:` words in copy. Done when every target is named and matches.
7. Ask the user, then push and open the PR per the repo's PR conventions, titled `<type>(<scope>): … ($ARGUMENTS)`. Done when the PR URL exists.
8. Comment on the card with the PR link and a summary; set `State: In Review`. Done when the card shows both.
