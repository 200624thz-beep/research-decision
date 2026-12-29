#!/usr/bin/env bash
# Compatible with the Bash 3.2 bundled with macOS.
set -eu

usage() {
    printf '%s\n' 'bash install.sh <codex|claude|antigravity|workbuddy|all> [--update]' \
                  'bash install.sh --dir "/path/to/skills" [--update]'
}
fail() { printf 'Error: %s\n' "$*" >&2; exit 1; }

case "$#" in 0) usage; exit 2 ;; esac
case "$1" in
    -h|--help) usage; exit 0 ;;
    --dir)
        [ "$#" -ge 2 ] && [ -n "$2" ] || fail 'Missing skills directory'
        case "$2" in /*) dirs=("$2") ;; *) dirs=("$PWD/$2") ;; esac
        shift 2 ;;
    *)
        [ -n "$HOME" ] && [ "$HOME" != / ] || fail 'Invalid HOME'
        case "$1" in
            codex) dirs=("$HOME/.agents/skills") ;;
            claude|claude-code) dirs=("$HOME/.claude/skills") ;;
            antigravity) dirs=("$HOME/.gemini/config/skills") ;;
            workbuddy) dirs=("$HOME/.workbuddy/skills") ;;
            all) dirs=("$HOME/.agents/skills" "$HOME/.claude/skills"
                       "$HOME/.gemini/config/skills" "$HOME/.workbuddy/skills") ;;
            *) usage >&2; exit 2 ;;
        esac
        shift ;;
esac
update=no
if [ "$#" -eq 1 ] && [ "$1" = --update ]; then update=yes; shift; fi
[ "$#" -eq 0 ] || fail 'Invalid arguments. Run bash install.sh --help'

name=research-decision
root=$(CDPATH= cd -P -- "$(dirname "$0")" && pwd)
source_dir="$root/skills/$name"
files=(SKILL.md agents/openai.yaml assets/decision-record.md
       references/dispute-search.md references/evidence.md references/methods.md
       references/synthesis.md scripts/audit_units.py)
for file in "${files[@]}"; do
    [ -s "$source_dir/$file" ] || fail "Incomplete package: $file"
done

# Stage a complete copy before replacing an older installation.
install_one() (
    dest="$1/$name"
    if [ -L "$dest" ]; then fail "Refusing symbolic link: $dest"; fi
    if [ -e "$dest" ]; then
        [ -d "$dest" ] && [ -f "$dest/SKILL.md" ] &&
            grep -Eq '^name: research-decision[[:space:]]*$' "$dest/SKILL.md" ||
            fail "Unrecognized existing path: $dest"
        if [ "$update" = no ]; then
            printf 'Skipped existing %s (use --update to back up and replace)\n' "$dest"
            exit 0
        fi
        [ ! "$dest" -ef "$source_dir" ] || fail 'Source and destination are identical'
    fi
    mkdir -p "$1"
    stage=$(mktemp -d "$1/.rd-install.XXXXXXXX")
    trap 'rm -rf "$stage"' EXIT
    mkdir -p "$stage/agents" "$stage/assets" "$stage/references" "$stage/scripts"
    for file in "${files[@]}"; do cp "$source_dir/$file" "$stage/$file"; done
    backup=''
    if [ -e "$dest" ]; then
        [ "$update" = yes ] || fail "Destination changed: $dest"
        # Keep backups outside the skill discovery directory.
        parent=$(CDPATH= cd -P -- "$1/.." && pwd)
        backup=$(mktemp -d "$parent/.research-decision-backup.XXXXXXXX")
        mv "$dest" "$backup/$name"
        printf 'Previous version: %s\n' "$backup/$name"
    fi
    if ! mv "$stage" "$dest"; then
        if [ -n "$backup" ] && [ ! -e "$dest" ]; then mv "$backup/$name" "$dest"; fi
        fail "Install failed: $dest"
    fi
    trap - EXIT
    printf 'Installed %s\n' "$dest"
)
for dir in "${dirs[@]}"; do install_one "$dir"; done
