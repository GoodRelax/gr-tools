# Installing diagram-design-md

For a person, and for an AI agent (Claude Code) asked to install this skill. An agent shows
each command to the user before running it.

## What you get

One skill: `SKILL.md`, three Python scripts (`scripts/ddmd.py`, `scripts/dd_audit.py`,
`scripts/dd_vendor.py`, standard library only), this file, a README, a lock file and a sample.
No hooks, no MCP servers, no agents. Everything is readable in this folder before you install.

It needs the third-party [diagram-design](https://github.com/cathrynlavery/diagram-design) skill.
If that is missing, `scripts/dd_vendor.py install` adds it as a plain skill copy pinned to the
reviewed commit in [`diagram-design.lock`](diagram-design.lock), only after a pattern-based audit
finds no BLOCK item (see "Keeping diagram-design up to date"). If diagram-design is already
installed (as a plugin or a skill you put there), it is left alone.

Requirements: Python 3.10+ (diagram-design's own scripts need 3.10), git on PATH.

## Route A: plugin (updates come through Claude Code)

In Claude Code:

```text
/plugin marketplace add GoodRelax/gr-tools
/plugin install diagram-design-md@gr-tools
```

From a shell, the same as:

```text
claude plugin marketplace add GoodRelax/gr-tools
claude plugin install diagram-design-md@gr-tools
```

Updates arrive only when the plugin `version` in the marketplace changes, and only when you
update or turn on auto-update for this marketplace in `/plugin`.

Then add diagram-design if it is missing (the skill also offers this on first use):

```text
python <plugin folder>/scripts/dd_vendor.py install --deps-only
```

## Route B: plain copy (fixed at the version you copy)

Tell Claude Code, for example, "install https://github.com/GoodRelax/gr-tools/tree/main/diagram-design-md".
These forms all name the same thing; read the repository, the branch (default branch when
absent) and the folder from them:

| Form | Repository | Branch | Folder |
|---|---|---|---|
| `https://github.com/GoodRelax/gr-tools/tree/<branch>/diagram-design-md` | GoodRelax/gr-tools | `<branch>` | diagram-design-md |
| `GoodRelax/gr-tools/diagram-design-md` | GoodRelax/gr-tools | default | diagram-design-md |
| `https://github.com/GoodRelax/gr-tools` plus the folder name in words | GoodRelax/gr-tools | default | diagram-design-md |
| `https://goodrelax.github.io/gr-tools/diagram-design-md/` (GitHub Pages) | GoodRelax/gr-tools | default | diagram-design-md |

Steps:

1. Clone into a temporary folder (add `--branch <branch>` when the URL names one):

   ```text
   git clone --depth 1 [--branch <branch>] https://github.com/GoodRelax/gr-tools.git <tmp>/gr-tools
   ```

2. Run the installer and show its output to the user:

   ```text
   python <tmp>/gr-tools/diagram-design-md/scripts/dd_vendor.py install
   ```

   It copies this skill to `~/.claude/skills/diagram-design-md/`, then installs diagram-design
   if it is missing, printing the audit result and the report path. If it stops with BLOCK
   findings, nothing from diagram-design was installed; show the report to the user.

3. Delete `<tmp>/gr-tools`. Start a new Claude Code session so the skills load.

## Where things go

| Path | What |
|---|---|
| `~/.claude/skills/diagram-design-md/` | this skill (route B only; route A keeps it in the plugin cache) |
| `~/.claude/skills/diagram-design/` | diagram-design skill folder at the reviewed commit (if this tool installed it) |
| `~/.claude/vendor/diagram-design/` | git clone of diagram-design, used to audit updates |
| `~/.claude/vendor/diagram-design-reports/` | audit reports |

## Keeping diagram-design up to date

Never update it in place. Run the check weekly (for example as a scheduled task):

```text
python <skill folder>/scripts/dd_vendor.py check
```

It audits what changed upstream since the installed commit and writes a report; it changes
nothing. After a person has read the report and agreed, apply the candidate commit:

```text
python <skill folder>/scripts/dd_vendor.py apply <commit>
```

`status` shows the installed, locked and upstream commits.

### Following the author's reviews (`sync`)

The author of this skill runs the weekly check, reviews each update, and then moves
`diagram-design.lock` to the reviewed commit (and raises the plugin version). When that new lock
reaches you (plugin update, or a fresh copy), the skill notices on first use and asks; on yes:

```text
python <skill folder>/scripts/dd_vendor.py sync
```

`sync` audits the difference and moves a copy that this tool installed up to the lock. It never
touches diagram-design installed as a plugin or copied by you, and never moves a newer commit
back. `sync --dry-run` only reports (exit code 10 when an update is available).

| Your diagram-design | What `sync` does |
|---|---|
| plugin, or a copy you made | nothing |
| installed by this tool, older than the lock | updates to the lock after an audit |
| installed by this tool, newer than the lock (you applied a later commit) | nothing |
| installed by this tool, on a different line than the lock | nothing; reported |

## Uninstall

- Route A: `/plugin uninstall diagram-design-md@gr-tools` (and remove the marketplace if you like).
- Route B: delete `~/.claude/skills/diagram-design-md/`.
- diagram-design, if this tool installed it (its folder contains `.ddmd-vendor.json`): delete
  `~/.claude/skills/diagram-design/` and `~/.claude/vendor/diagram-design*`.
