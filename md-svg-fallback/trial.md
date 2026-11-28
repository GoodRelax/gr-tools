# md-svg-fallback trial

Goal: one `.md` file, no viewer of our own.
A viewer that can show embedded SVG shows the polished SVG;
a viewer that cannot shows the Mermaid source diagram instead.

Trick under test:

- The SVG lives at the bottom of the file as a reference-style image
  definition with a `data:` URI, and is cited in the body with `![...][id]`.
- The Mermaid source also lives at the bottom, inside
  `<div style="display:none">`. Viewers that keep inline `style` hide it;
  viewers that strip `style` (GitHub, expected) show it.

Record what you see per viewer in the table at the end.

## Case A: base64 data URI + hidden Mermaid (main candidate)

![Case A: Client to Server][fig-a]

Expected: SVG here on SVG-capable viewers; on GitHub the image is dropped
and the Mermaid diagram shows in the appendix.

## Case B: percent-encoded data URI + hidden Mermaid

![Case B: Client to Server][fig-b]

Same as Case A, but the SVG stays half readable in the source.

## Case C: Mermaid folded in details (safe fallback)

![Case C: Client to Server][fig-a]

<details>
<summary>Diagram source (Mermaid)</summary>

```mermaid
flowchart LR
  A[Client] -->|request| B[Server]
```

</details>

Expected: folded everywhere; opening it renders Mermaid where supported.

## Case D: raw inline svg in the body (reference only)

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 160" width="480" height="160" role="img" aria-labelledby="t d"> <title id="t">Client to Server</title> <desc id="d">Polished SVG version of the trial diagram.</desc> <rect x="0" y="0" width="480" height="160" fill="#f5f5f5"/> <rect x="32" y="52" width="136" height="56" rx="8" fill="#ffffff" stroke="#2d3142" stroke-width="1"/> <text x="100" y="86" font-family="Segoe UI, Helvetica, Arial, sans-serif" font-size="16" text-anchor="middle" fill="#2d3142">Client</text> <rect x="312" y="52" width="136" height="56" rx="8" fill="#ffffff" stroke="#bf4520" stroke-width="2"/> <text x="380" y="86" font-family="Segoe UI, Helvetica, Arial, sans-serif" font-size="16" text-anchor="middle" fill="#bf4520">Server</text> <line x1="168" y1="80" x2="304" y2="80" stroke="#2d3142" stroke-width="1"/> <path d="M304 74 L312 80 L304 86 Z" fill="#2d3142"/> <text x="240" y="72" font-family="Consolas, Menlo, monospace" font-size="12" text-anchor="middle" fill="#6b6f80">request</text> <text x="240" y="140" font-family="Segoe UI, Helvetica, Arial, sans-serif" font-size="11" text-anchor="middle" fill="#6b6f80">SVG version (if you see this, the viewer shows data-URI SVG)</text> </svg>

Expected: shown on viewers that pass raw HTML; stripped on GitHub.

## Results

| Viewer | Case A | Case B | Case C | Case D |
|---|---|---|---|---|
| GitHub (repo view) | | | | |
| VS Code preview | | | | |
| Obsidian | | | | |
| Typora | | | | |
| pandoc to HTML | | | | |

## Appendix: diagram data

<div style="display:none">

```mermaid
flowchart LR
  A[Client] -->|request| B[Server]
```

</div>

[fig-a]: data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA0ODAgMTYwIiB3aWR0aD0iNDgwIiBoZWlnaHQ9IjE2MCIgcm9sZT0iaW1nIiBhcmlhLWxhYmVsbGVkYnk9InQgZCI+IDx0aXRsZSBpZD0idCI+Q2xpZW50IHRvIFNlcnZlcjwvdGl0bGU+IDxkZXNjIGlkPSJkIj5Qb2xpc2hlZCBTVkcgdmVyc2lvbiBvZiB0aGUgdHJpYWwgZGlhZ3JhbS48L2Rlc2M+IDxyZWN0IHg9IjAiIHk9IjAiIHdpZHRoPSI0ODAiIGhlaWdodD0iMTYwIiBmaWxsPSIjZjVmNWY1Ii8+IDxyZWN0IHg9IjMyIiB5PSI1MiIgd2lkdGg9IjEzNiIgaGVpZ2h0PSI1NiIgcng9IjgiIGZpbGw9IiNmZmZmZmYiIHN0cm9rZT0iIzJkMzE0MiIgc3Ryb2tlLXdpZHRoPSIxIi8+IDx0ZXh0IHg9IjEwMCIgeT0iODYiIGZvbnQtZmFtaWx5PSJTZWdvZSBVSSwgSGVsdmV0aWNhLCBBcmlhbCwgc2Fucy1zZXJpZiIgZm9udC1zaXplPSIxNiIgdGV4dC1hbmNob3I9Im1pZGRsZSIgZmlsbD0iIzJkMzE0MiI+Q2xpZW50PC90ZXh0PiA8cmVjdCB4PSIzMTIiIHk9IjUyIiB3aWR0aD0iMTM2IiBoZWlnaHQ9IjU2IiByeD0iOCIgZmlsbD0iI2ZmZmZmZiIgc3Ryb2tlPSIjYmY0NTIwIiBzdHJva2Utd2lkdGg9IjIiLz4gPHRleHQgeD0iMzgwIiB5PSI4NiIgZm9udC1mYW1pbHk9IlNlZ29lIFVJLCBIZWx2ZXRpY2EsIEFyaWFsLCBzYW5zLXNlcmlmIiBmb250LXNpemU9IjE2IiB0ZXh0LWFuY2hvcj0ibWlkZGxlIiBmaWxsPSIjYmY0NTIwIj5TZXJ2ZXI8L3RleHQ+IDxsaW5lIHgxPSIxNjgiIHkxPSI4MCIgeDI9IjMwNCIgeTI9IjgwIiBzdHJva2U9IiMyZDMxNDIiIHN0cm9rZS13aWR0aD0iMSIvPiA8cGF0aCBkPSJNMzA0IDc0IEwzMTIgODAgTDMwNCA4NiBaIiBmaWxsPSIjMmQzMTQyIi8+IDx0ZXh0IHg9IjI0MCIgeT0iNzIiIGZvbnQtZmFtaWx5PSJDb25zb2xhcywgTWVubG8sIG1vbm9zcGFjZSIgZm9udC1zaXplPSIxMiIgdGV4dC1hbmNob3I9Im1pZGRsZSIgZmlsbD0iIzZiNmY4MCI+cmVxdWVzdDwvdGV4dD4gPHRleHQgeD0iMjQwIiB5PSIxNDAiIGZvbnQtZmFtaWx5PSJTZWdvZSBVSSwgSGVsdmV0aWNhLCBBcmlhbCwgc2Fucy1zZXJpZiIgZm9udC1zaXplPSIxMSIgdGV4dC1hbmNob3I9Im1pZGRsZSIgZmlsbD0iIzZiNmY4MCI+U1ZHIHZlcnNpb24gKGlmIHlvdSBzZWUgdGhpcywgdGhlIHZpZXdlciBzaG93cyBkYXRhLVVSSSBTVkcpPC90ZXh0PiA8L3N2Zz4=
[fig-b]: data:image/svg+xml,%3Csvg%20xmlns="http://www.w3.org/2000/svg"%20viewBox="0%200%20480%20160"%20width="480"%20height="160"%20role="img"%20aria-labelledby="t%20d"%3E%20%3Ctitle%20id="t"%3EClient%20to%20Server%3C/title%3E%20%3Cdesc%20id="d"%3EPolished%20SVG%20version%20of%20the%20trial%20diagram.%3C/desc%3E%20%3Crect%20x="0"%20y="0"%20width="480"%20height="160"%20fill="%23f5f5f5"/%3E%20%3Crect%20x="32"%20y="52"%20width="136"%20height="56"%20rx="8"%20fill="%23ffffff"%20stroke="%232d3142"%20stroke-width="1"/%3E%20%3Ctext%20x="100"%20y="86"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="16"%20text-anchor="middle"%20fill="%232d3142"%3EClient%3C/text%3E%20%3Crect%20x="312"%20y="52"%20width="136"%20height="56"%20rx="8"%20fill="%23ffffff"%20stroke="%23bf4520"%20stroke-width="2"/%3E%20%3Ctext%20x="380"%20y="86"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="16"%20text-anchor="middle"%20fill="%23bf4520"%3EServer%3C/text%3E%20%3Cline%20x1="168"%20y1="80"%20x2="304"%20y2="80"%20stroke="%232d3142"%20stroke-width="1"/%3E%20%3Cpath%20d="M304%2074%20L312%2080%20L304%2086%20Z"%20fill="%232d3142"/%3E%20%3Ctext%20x="240"%20y="72"%20font-family="Consolas,%20Menlo,%20monospace"%20font-size="12"%20text-anchor="middle"%20fill="%236b6f80"%3Erequest%3C/text%3E%20%3Ctext%20x="240"%20y="140"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="11"%20text-anchor="middle"%20fill="%236b6f80"%3ESVG%20version%20%28if%20you%20see%20this,%20the%20viewer%20shows%20data-URI%20SVG%29%3C/text%3E%20%3C/svg%3E
