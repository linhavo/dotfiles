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
`claude/CLAUDE.md` ends with `@~/.config/dotfiles/profile/CLAUDE.md`, so a profile adds Claude Code instructions like it adds git and zsh settings.
User-level imports load without an approval dialog.
Private values, such as a document link, go in an untracked `~/.claude/*.local.md` that the profile file imports, because this repo is public.
The second config dir (`~/.claude-personal`) loads the same shared file, so personal repos on a work laptop also see the work instructions.
Its claude.ai account has no work connectors, and the untracked file lives only in `~/.claude`, so the doc stays unreachable there.

## Deferred

- tmux joins profiles through `source-file -q` once it needs per-machine values.
