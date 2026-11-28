---
name: diagram-design-md
description: Package a diagram drawn by the diagram-design skill (cathrynlavery/diagram-design) so it lives in one Markdown file - the polished SVG embedded as a data URI, an optional Mermaid fallback that GitHub draws in the same place, and a hidden, reproducible drawing spec so the figure stays editable - or as a standalone .svg carrying the same spec in its metadata. Use when the user asks to draw, add or update a diagram for a .md document with diagram-design, wants a polished diagram embedded in Markdown, says diagram-design-md, or asks to change a figure that a previous run of this skill embedded (a "<!-- diagram-design-md:" comment is in the file).
---

# diagram-design-md

Draws nothing itself. **diagram-design draws; this skill packages the result.** `${CLAUDE_SKILL_DIR}`
below is the folder of this file; the helper is `${CLAUDE_SKILL_DIR}/scripts/ddmd.py` (Python 3.9+,
standard library only).

## Prerequisite: diagram-design

This skill needs the diagram-design skill. If it is missing (no `~/.claude/skills/diagram-design/`
and no diagram-design plugin), do not fetch it ad hoc: tell the user and offer to run
`python ${CLAUDE_SKILL_DIR}/scripts/dd_vendor.py install --deps-only`, which installs the reviewed commit from
`diagram-design.lock` after an audit (see `INSTALL.md`). Never update diagram-design in place;
`dd_vendor.py check` audits upstream changes and `dd_vendor.py apply <commit>` updates only after
the user approved the report.

On the first use in a session, run `python ${CLAUDE_SKILL_DIR}/scripts/dd_vendor.py sync --dry-run`.
Exit code 10 means this tool installed diagram-design and the lock now names a newer reviewed
commit: tell the user in one line and ask; on yes run `dd_vendor.py sync`. Any other result needs
no action - `sync` never touches a plugin or a copy this tool did not install, and never
downgrades a newer commit.

## Rules that always hold

1. **Do not interfere with diagram-design.** Hand the user's request to diagram-design as it is
   and follow its own workflow: its style gate, its "confirm before drawing" step, its type
   choice, its layout, its self-checks. Do not change its settings or the user's CLAUDE.md /
   AGENTS.md to skip any of its steps. This skill starts only after diagram-design has produced
   its HTML.
2. **Result first.** Show the finished diagram before asking anything of this skill's own.
3. **One-letter options.** Ask the output mode with the letters below, once, after the first result.
4. **The mode is sticky.** On later requests for the same figure, keep its recorded mode until the
   user names another one.
5. **The spec is the editable source.** Every packaged figure carries a drawing spec (below), written
   by this skill after drawing, from what diagram-design actually produced.

## Output modes

Ask after the first result, in the user's language, one line per option:

| Letter | Output | What GitHub shows |
|---|---|---|
| a | standalone `.svg` only, spec inside `<metadata>` | the SVG |
| b | `.md` with the SVG embedded, no Mermaid | alt text only |
| c | `.md` with the SVG embedded and a hidden Mermaid fallback | the Mermaid diagram |
| d | `.md` with Mermaid only (no polished SVG) | the Mermaid diagram |

Recommend **c** when Mermaid can express the figure (flowchart, sequence, state, ER, class, Gantt,
timeline, git graph, quadrant, Sankey, user journey, kanban, simple architecture), and **b** when it
cannot (Wardley, axonometric, Venn, treemap, heatmap, waterfall, radar, service blueprint,
fishbone and the like). If the user picks c for a figure Mermaid cannot express, say so and use b.

For b, c and d, ask where the figure goes (file and position) only if the conversation does not
make it clear.

## First request: "draw ..."

1. Run diagram-design on the request, untouched (rule 1). Show its result.
2. Ask the mode (a/b/c/d) with your recommendation first.
3. Export a standalone SVG with diagram-design's own exporter, **with system fonts**
   (`export_svg.py <html> <out.svg> --system-fonts`, or `/diagram-design:export-diagram ... --svg-only`
   plus its system-font option). An SVG shown through `<img>` cannot load web fonts, scripts or
   external files.
4. Check it: `python ${CLAUDE_SKILL_DIR}/scripts/ddmd.py check <out.svg>`. Fix or re-export on any error.
5. Write the spec (below) to a temporary text file.
6. For c and d, write the Mermaid to a temporary `.mmd` file (plain Mermaid, no fences).
7. Package:
   - a: `ddmd.py svg-meta <out.svg> --spec <spec.txt> -o <final.svg>`
   - b/c/d: `ddmd.py embed <doc.md> --id <fig-id> --mode <b|c|d> --svg <out.svg> --spec <spec.txt>
     [--mermaid <fig.mmd>] [--alt "<text>"] [--after-line N | --after-heading "<text>"]`
8. Report in one or two lines: the file written, the mode, and that the spec is embedded.

`<fig-id>` is short kebab-case starting with `fig-` (`fig-arch`). For mode b the alt text must say
what the figure shows ("Figure 2: Wardley map of the payment stack"); GitHub shows only that text.

## Later requests: "make it more ..."

1. Read the figure back: `ddmd.py extract <doc.md> --id <fig-id> --out-dir <tmp>` (writes the SVG,
   the spec and the Mermaid). For mode a, read the spec from the SVG `<metadata>`.
2. Hand the user's new instruction to diagram-design together with the spec and the previous
   result, and let diagram-design decide how to redraw (rule 1). Show the result.
3. Update the spec: apply the change to the matching fields, add the instruction to `changes`
   in refined form, and raise `revision` by 1. Update the Mermaid too when the structure changed
   (nodes, edges, labels).
4. Package again with the **same mode** (rule 4). `embed` replaces the figure in place.

## The drawing spec

Plain text, one `key: value` per line, lists indented with `- `. Written so that handing it to
diagram-design reproduces the figure closely (not perfectly: diagram-design lays out by model).
Take every decision from what diagram-design produced - its stated type, pattern, size preset,
variant and profile, the HTML `<title>`/`<desc>`, the labels in the SVG `<text>` - and refine the
user's words; never paste the user's raw wording alone.

```text
spec: diagram-design-md/1
id: fig-arch
mode: c
revision: 1
generator: diagram-design <version or commit if known>
type: architecture
pattern: <semantic pattern, if diagram-design named one>
variant: minimal-light
size: doc-inline
profile: <style profile name, or default>
title: Request path from client to database
intent: Show that every request passes the API, which alone talks to the cache and the database.
nodes:
- client: Client (external)
- api: API Server (backend, accent)
- cache: Redis Cache (backend)
- db: PostgreSQL (backend)
edges:
- client -> api: HTTPS request
- api -> cache: read-through
- api -> db: SQL
layout: left to right; backend nodes inside one container
emphasis: accent on API Server only
cuts: <what diagram-design dropped to stay in budget, if any>
changes:
- r2: add Redis Cache between API and database
```

Hard limits, enforced by `ddmd.py`: no `--` anywhere in the spec (it lives in an HTML comment;
write arrows as `->`), ASCII or any Unicode text is fine otherwise.

## What `embed` writes into the Markdown

At the figure position (mode c shown; b has no `div` and a non-empty alt; d has only the Mermaid
fence):

````markdown
![][fig-arch]

<div style="display:none">

```mermaid
flowchart LR
  ...
```

</div>
````

At the end of the file, one tail per figure:

```markdown
<!-- diagram-design-md:fig-arch
spec: diagram-design-md/1
...
-->
[fig-arch]: data:image/svg+xml;base64,...
```

How viewers show mode c (tested; see `README.md`): GitHub shows the Mermaid only; GR Simple
Markdown shows the SVG only; Obsidian shows the SVG and the Mermaid below it (it cannot hide the
Mermaid from Markdown alone). Others are untested.

## Helper reference

```text
python ddmd.py check <file.svg>
python ddmd.py svg-meta <in.svg> --spec <spec.txt> -o <out.svg>
python ddmd.py embed <doc.md> --id <fig-id> --mode b|c|d [--svg <file.svg>] --spec <spec.txt>
                     [--mermaid <file.mmd>] [--alt <text>]
                     [--after-line N | --after-heading <text>]
python ddmd.py extract <doc.md> --id <fig-id> --out-dir <dir>
python ddmd.py list <doc.md>
```

`embed` updates a figure in place when the id already exists (position kept); otherwise it inserts
the body block at the given position, or at the end of the body when none is given.
