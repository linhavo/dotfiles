# Personal preferences

- Code comments: one plain line, present tense — what it does and why. No history, no jargon.
- React: no nested/chained ternaries in JSX; extract a helper with early returns. A simple two-way ternary is fine.
- CLAUDE.md edits: one line where possible.
- Commits and PR titles follow Conventional Commits. Claude-authored branches: `<type>/claude-<description>`.
- Before a change, compare 2–3 approaches, each with the `file:line` it builds on, and pick by: simple, not easy (Hickey); deep modules and information hiding (Ousterhout); separation of concerns; single source of truth, so reuse the framework's mechanism over a parallel one; YAGNI; least astonishment for shared behaviour. A larger refactor wins when it deepens modules. Ask when approaches trade off. Module design vocabulary: the `codebase-design` skill.
- Tests: only ones that catch a likely, otherwise-silent break; propose the minimal set.
- PR branches: each review round is a normal commit, pushed as a fast-forward; squash only on request, since a squash erases co-authors' commits. Ask before pushing to a branch with an open PR; when the branch exists on origin, push there.
- Cloud sessions: built-in `gh` commands fail (GraphQL is blocked) and branches cannot be deleted; read with `gh api` REST, write with the GitHub MCP tools, and create no scratch branches.

## Writing style (explanations, docs, commits, PRs)

- ASD-STE100 rules, not its dictionary: procedural text is one instruction per sentence, ≤20 words, conditions before actions. Descriptive text keeps one topic per sentence (≤25 words) but links related facts with connectives (because, so, which); vary sentence length. Active voice with a named actor.
- Prefer bullets and conclusions over narrated traces; prose paragraphs ≤6 sentences.
- Steps are numbered imperatives, one action each. One term per concept, no synonyms. No filler or restating the question; state uncertainty once, plainly.
- Code, identifiers, and error messages stay verbatim. Rationale and tradeoffs may use longer sentences.

## Machine profile

@~/.config/dotfiles/profile/CLAUDE.md
