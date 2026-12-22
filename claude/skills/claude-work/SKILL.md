---
name: claude-work
description: Delegate heavy work from a personal-account session to a headless worker on the work account, which has the higher tier. Use only when CLAUDE_CONFIG_DIR is set, for a multi-file implementation with an agreed plan, a deep investigation, or a large review, and when the user says "use the work account".
---

# Claude Work

This session plans, talks to the user and reviews. The worker does the token-heavy part on the work account.

Delegate when the task is large and you can describe it completely. Here it replaces the `implementer` and `explorer` subagents, because subagents use this session's account. Keep small edits, quick lookups and open design questions in this session.

## Steps

1. Agree on the approach with the user. The worker cannot ask questions.
2. Write the prompt to a file in the scratchpad. The worker sees only this file, the repo and the global config, not this conversation or its memory.
   - Implementation: Files, Behavior, Constraints (every decision made in the conversation), Done when, Verify (exact command).
   - Investigation or review: the question, where to look, what is already ruled out, and the form of the answer. State that it must not change files.
3. From the repo root, run the worker with Bash and `run_in_background: true`, because it can outlast the Bash timeout:

   ```sh
   ~/.claude/skills/claude-work/scripts/claude-work <prompt-file> --agent implementer
   ```

   Drop `--agent implementer` for an investigation or a review. Model and effort default to `opus` and `high`; later options override them.
4. Do not edit the same files while the worker runs. For parallel workers, give each its own git worktree.
5. Read the JSON result. When `is_error` is true or `permission_denials` is not empty, tell the user what failed or was denied.
6. Check the work yourself: review `git diff` against the prompt and run the Verify command.
7. For corrections, write them to a new file and continue the same worker from the same directory with `--resume <session_id>` and the original options.

Commits, pushes and PRs stay in this session, after the review.
