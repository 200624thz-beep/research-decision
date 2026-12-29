# Research Decision
[![Tests](https://github.com/200624thz-beep/research-decision/actions/workflows/verify.yml/badge.svg)](https://github.com/200624thz-beep/research-decision/actions/workflows/verify.yml)
[![Release](https://img.shields.io/github/v/release/200624thz-beep/research-decision)](https://github.com/200624thz-beep/research-decision/releases)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-blue)
![Agent Skills](https://img.shields.io/badge/Agent-Skills-purple)
![Research](https://img.shields.io/badge/Research-Evidence--Based-success)
[简体中文](README.md) · [Installer source](https://github.com/200624thz-beep/research-decision/archive/refs/heads/main.zip) · [Standalone skill ZIP](https://github.com/200624thz-beep/research-decision/raw/refs/heads/main/downloads/research-decision.zip)

An Agent Skill for researchers who want to check a method, challenge an interpretation or respond to a reviewer. It asks the assistant to evaluate alternatives against the same criteria, look for counterevidence and explain what would change its recommendation.

## Install

For WorkBuddy, download the standalone skill ZIP above. Keep it compressed and use the upload option under Skills. Check that the skill appears in your installed list.

For terminal installation, unzip the installer source above and enter the directory containing `install.sh` and `install.ps1`. If you have Git, you can instead run these two commands.

```bash
git clone https://github.com/200624thz-beep/research-decision.git
cd research-decision
```

Select one command. Installation copies the skill into your personal skills folder without network access or administrator rights.

| Assistant | macOS / Linux / WSL | Windows PowerShell | Invoke in chat |
| --- | --- | --- | --- |
| Codex CLI or IDE | `bash install.sh codex` | `.\install.ps1 codex` | `$research-decision` |
| Claude Code | `bash install.sh claude` | `.\install.ps1 claude` | `/research-decision` |
| Antigravity | `bash install.sh antigravity` | `.\install.ps1 antigravity` | Ask for research-decision |
| WorkBuddy | `bash install.sh workbuddy` | `.\install.ps1 workbuddy` | Select the installed skill |
| All four directories | `bash install.sh all` | `.\install.ps1 all` | Invoke in each assistant |

Start a new session after installation. Windows and WSL have separate home directories. Use the system where the assistant runs. If scripts are blocked, extract the standalone ZIP and copy the entire research-decision folder into your assistant’s skills directory. Verify the final path ends in `research-decision/SKILL.md`.

## Try it

> Use research-decision. My reviewer argues that a significant association in one group and a nonsignificant association in another prove moderation. Evaluate the claim and draft a response. What evidence would change your answer?

An appropriate response distinguishes two within-group tests from a direct comparison and checks for dependence between estimates.

The core skill works independently. For disputed decisions it prioritizes [nature-academic-search](https://github.com/Yuan1z0825/nature-skills) when available in the same assistant. Otherwise it uses authorized research tools or supplied materials and reports limits. Review the sources yourself. Keep unpublished manuscripts and personal data out of external queries.

## Update and verify

Download a fresh copy or run `git pull --ff-only` in a Git clone. For example, use `bash install.sh claude --update` or `.\install.ps1 claude -Update`. An existing recognized installation is backed up outside the skills directory. Check the printed path and merge any custom changes manually.

The optional local CSV audit and development tests use Python 3.9 or later. Use `py -3` in place of `python3` on Windows if needed.

```bash
python3 skills/research-decision/scripts/audit_units.py examples/units.csv
python3 -B -m unittest discover -s tests -v
```

The tests cover installation in disposable directories and the contents of the standalone ZIP. They do not run the assistant applications or assess whether every research recommendation is sound.
