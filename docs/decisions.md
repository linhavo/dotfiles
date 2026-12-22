# Decisions

## Plain symlinks, not chezmoi

Decided 2026-11-08.
chezmoi templates would cover per-machine values, but at two costs:

- Its source tree encodes names (`dot_zshrc`, `private_dot_config/`), so the repo is hard to read and edit.
- Templated files cannot be symlinks, so the files that differ per machine lose in-place editing.

Instead, profiles layer per-machine values on top of the shared config (see the README).
Revisit chezmoi if secrets must go into config files.

## Profiles cover only files that can include another file

Git (`[include]`) and zsh (`source`) load a profile file.
JSON configs (`claude/settings.json`, ccstatusline) have no include, so they stay shared.
The only per-machine difference in `claude/settings.json` is the `linear` plugin, so it stays enabled everywhere.

If a JSON config must differ later, choose one of these:

- Swap the whole file per profile; it stays a symlink but duplicates content.
- Merge base and profile with `jq` at install time; the result is a copy, so edits do not reach the repo.

Generate `claude/settings.json` with `jq` if Claude Code keeps writing into the symlinked file.

## Containers take the host's git identity

VS Code copies the host `~/.gitconfig` into a devcontainer, and it overrides the profile.
So the `container` profile sets no identity, and a work laptop's containers commit with the work email.
Profile choice for a container lives on the host, in a VS Code profile's settings, never in the project's repo.

## VS Code settings stay out of this repo

`settings.json` has no include, VS Code rewrites it, it is JSONC, and Settings Sync already manages it.
One per-machine setting does not justify tracking it.

## Second Claude Code account per repo path

Decided 2026-12-04.
Claude Code keeps one login per config dir, so a second account needs a second `CLAUDE_CONFIG_DIR`.
A zsh `chpwd` hook sets it from a path list in the profile, because zsh already sources the profile and direnv would add a tool and an untracked `.envrc` per repo.
The same paths get the personal git identity through `includeIf` in the profile's `gitconfig`.
The untracked `~/.gitconfig` must not set `user.email`, or it overrides `includeIf`.

## Profile instructions for Claude Code through an `@` import

Decided 2026-12-16.
The shared `CLAUDE.md` imports the profile's, reusing the profile link instead of a per-profile copy.
Private values go in an untracked `~/.claude/*.local.md`, because this repo is public.
`~/.claude-personal` loads the work file too, but has no work connectors or doc link.

## Work-account worker is a script inside its skill

Decided 2026-12-22.
Subagents share their session's login, so work on the other account needs a separate `claude` process.
The script lives in `claude/skills/claude-work/`, because only the skill calls it and the installer already links skills.
`home/.local/bin` would put it on `PATH`, but on a machine without `~/.local` the installer would link that whole folder into this repo.

## Deferred

- tmux joins profiles through `source-file -q` once it needs per-machine values.
