# diagram-design-md

**Polished diagrams that live inside one Markdown file, and stay editable.**

A Claude Code skill that packages the output of
[diagram-design](https://github.com/cathrynlavery/diagram-design) (by Cathryn Lavery, MIT) into a
single `.md` file, or into a standalone `.svg`. It draws nothing itself: diagram-design draws,
this skill packages. diagram-design is not bundled; install it separately.

For each figure the Markdown file carries:

| Part | Where | Seen by |
|---|---|---|
| the polished SVG, as a `data:` URI | a reference-style image definition at the end of the file | viewers that show `data:` images |
| an optional Mermaid fallback | at the figure position, inside `<div style="display:none">` | GitHub (it strips `style`, so it draws the Mermaid) |
| a hidden drawing spec | an HTML comment at the end of the file | nobody; the AI reads it to redraw the figure |

The drawing spec is a refined, reproducible description of the figure (type, size, nodes, edges,
emphasis, changes so far), written from what diagram-design actually produced. It is what makes
the SVG editable: ask for a change and the skill redraws from the spec, not from your first
rough request.

## Output modes

After showing the first result, the skill asks once:

| Letter | Output | GitHub shows |
|---|---|---|
| a | standalone `.svg`, spec in `<metadata>` | the SVG |
| b | `.md` with the SVG embedded | the alt text |
| c | `.md` with the SVG and a hidden Mermaid fallback | the Mermaid diagram |
| d | `.md` with Mermaid only | the Mermaid diagram |

The mode is kept for later changes to the same figure until you name another one.

## How mode c looks in viewers

Tested in [`../md-svg-fallback/`](../md-svg-fallback/) (four rounds, 17 variants):

| Viewer | Shows at the figure position |
|---|---|
| GitHub | the Mermaid diagram only |
| GR Simple Markdown | the polished SVG only |
| Obsidian (reading view) | the polished SVG, and the Mermaid below it |

Obsidian ignores `style` on HTML blocks and does not read `%%` comments hidden in places GitHub
does not show, so no Markdown-only way was found to hide the Mermaid there. VS Code, Typora and
pandoc were not tested.

This relies on how each viewer sanitizes HTML, not on a standard. For the most standard, stable
and simple result, use plain Mermaid (mode d).

## Samples

- [`samples/sample.md`](samples/sample.md) - two figures in one file: a request path in mode c
  (GitHub draws the Mermaid fallback) and an exploded web stack in mode b (Mermaid cannot draw
  it, so GitHub shows the alt text). Open it on GitHub and in a viewer that shows `data:` images.

The sample diagrams were drawn following diagram-design 2.6.181 and adapted from its
`example-architecture.html` and `example-exploded-ai-stack-full.html`
(Copyright (c) Cathryn Lavery, MIT License).

## Use with Claude Code

1. Install diagram-design (see its README).
2. Copy this folder to `~/.claude/skills/diagram-design-md/`.
3. Ask, for example: "draw the request path of our API for docs/architecture.md".
   Later: "make the cache stand out more".

## Helper script

`scripts/ddmd.py` (Python 3.9+, standard library only) does the packaging:

```text
python scripts/ddmd.py check <file.svg>
python scripts/ddmd.py svg-meta <in.svg> --spec <spec.txt> -o <out.svg>
python scripts/ddmd.py embed <doc.md> --id fig-arch --mode c --svg <file.svg> --spec <spec.txt> --mermaid <fig.mmd>
python scripts/ddmd.py extract <doc.md> --id fig-arch --out-dir <dir>
python scripts/ddmd.py list <doc.md>
```

`check` rejects what does not work inside `<img>`: `<foreignObject>`, scripts, event attributes,
external links, `@import` web fonts. `embed` updates a figure in place when its id already exists
and keeps the file's line endings.

## License

MIT, see [`../LICENSE`](../LICENSE). diagram-design is a separate project under its own MIT license.
