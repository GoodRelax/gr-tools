# md-svg-fallback trial 2

Round 1 result (see `trial.md`): the body SVG via a reference-style `data:` URI
works on GRSMD and Obsidian (reading view), and is dropped on GitHub.
`<div style="display:none">` hides the appendix Mermaid on GRSMD, but
GitHub and Obsidian both ignore it, so Obsidian shows the diagram twice.

Round 2 goal: hide the appendix Mermaid on Obsidian too, while GitHub
still shows it. The body figure is the same in every case; only the
appendix wrapper changes. The Mermaid node names carry the case letter
(`Client_E` and so on) so you can tell which block you are looking at.

Expected per viewer:

| Viewer | Body | Appendix Mermaid |
|---|---|---|
| GitHub | alt-text box only | shown |
| GRSMD | SVG | hidden |
| Obsidian (reading view) | SVG | hidden or folded to one line |

## Case E: display:none div + folded Obsidian callout (main candidate)

![Figure E. The diagram is in the appendix.][fig-e]

Appendix wrapper: `<div style="display:none">` around
`> [!note]- Diagram source (Mermaid)` with the Mermaid inside the callout.

## Case F: folded Obsidian callout only (no div)

![Figure F. The diagram is in the appendix.][fig-f]

Appendix wrapper: only the folded callout. Shows what GRSMD does with a
callout when nothing hides it.

## Case G: display:none div + Obsidian comment

![Figure G. The diagram is in the appendix.][fig-g]

Appendix wrapper: `<div style="display:none">`, with the Mermaid between
`%%` lines (Obsidian comment). On GitHub the `%%` lines may show as text.

## Results

| Viewer | Case E | Case F | Case G |
|---|---|---|---|
| GitHub (repo view) | | | |
| GRSMD | | | |
| Obsidian (reading view) | | | |
| Obsidian (live preview) | | | |

## Appendix: diagram data

### Source E

<div style="display:none">

> [!note]- Diagram source (Mermaid)
> ```mermaid
> flowchart LR
>   A[Client_E] -->|request| B[Server_E]
> ```

</div>

### Source F

> [!note]- Diagram source (Mermaid)
> ```mermaid
> flowchart LR
>   A[Client_F] -->|request| B[Server_F]
> ```

### Source G

<div style="display:none">

%%

```mermaid
flowchart LR
  A[Client_G] -->|request| B[Server_G]
```

%%

</div>

[fig-e]: data:image/svg+xml,%3Csvg%20xmlns="http://www.w3.org/2000/svg"%20viewBox="0%200%20480%20160"%20width="480"%20height="160"%20role="img"%20aria-labelledby="t%20d"%3E%20%3Ctitle%20id="t"%3EClient%20to%20Server%3C/title%3E%20%3Cdesc%20id="d"%3EPolished%20SVG%20version%20of%20the%20trial%20diagram.%3C/desc%3E%20%3Crect%20x="0"%20y="0"%20width="480"%20height="160"%20fill="%23f5f5f5"/%3E%20%3Crect%20x="32"%20y="52"%20width="136"%20height="56"%20rx="8"%20fill="%23ffffff"%20stroke="%232d3142"%20stroke-width="1"/%3E%20%3Ctext%20x="100"%20y="86"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="16"%20text-anchor="middle"%20fill="%232d3142"%3EClient%3C/text%3E%20%3Crect%20x="312"%20y="52"%20width="136"%20height="56"%20rx="8"%20fill="%23ffffff"%20stroke="%23bf4520"%20stroke-width="2"/%3E%20%3Ctext%20x="380"%20y="86"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="16"%20text-anchor="middle"%20fill="%23bf4520"%3EServer%3C/text%3E%20%3Cline%20x1="168"%20y1="80"%20x2="304"%20y2="80"%20stroke="%232d3142"%20stroke-width="1"/%3E%20%3Cpath%20d="M304%2074%20L312%2080%20L304%2086%20Z"%20fill="%232d3142"/%3E%20%3Ctext%20x="240"%20y="72"%20font-family="Consolas,%20Menlo,%20monospace"%20font-size="12"%20text-anchor="middle"%20fill="%236b6f80"%3Erequest%3C/text%3E%20%3Ctext%20x="240"%20y="140"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="11"%20text-anchor="middle"%20fill="%236b6f80"%3ESVG%20version,%20case%20E%3C/text%3E%20%3C/svg%3E
[fig-f]: data:image/svg+xml,%3Csvg%20xmlns="http://www.w3.org/2000/svg"%20viewBox="0%200%20480%20160"%20width="480"%20height="160"%20role="img"%20aria-labelledby="t%20d"%3E%20%3Ctitle%20id="t"%3EClient%20to%20Server%3C/title%3E%20%3Cdesc%20id="d"%3EPolished%20SVG%20version%20of%20the%20trial%20diagram.%3C/desc%3E%20%3Crect%20x="0"%20y="0"%20width="480"%20height="160"%20fill="%23f5f5f5"/%3E%20%3Crect%20x="32"%20y="52"%20width="136"%20height="56"%20rx="8"%20fill="%23ffffff"%20stroke="%232d3142"%20stroke-width="1"/%3E%20%3Ctext%20x="100"%20y="86"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="16"%20text-anchor="middle"%20fill="%232d3142"%3EClient%3C/text%3E%20%3Crect%20x="312"%20y="52"%20width="136"%20height="56"%20rx="8"%20fill="%23ffffff"%20stroke="%23bf4520"%20stroke-width="2"/%3E%20%3Ctext%20x="380"%20y="86"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="16"%20text-anchor="middle"%20fill="%23bf4520"%3EServer%3C/text%3E%20%3Cline%20x1="168"%20y1="80"%20x2="304"%20y2="80"%20stroke="%232d3142"%20stroke-width="1"/%3E%20%3Cpath%20d="M304%2074%20L312%2080%20L304%2086%20Z"%20fill="%232d3142"/%3E%20%3Ctext%20x="240"%20y="72"%20font-family="Consolas,%20Menlo,%20monospace"%20font-size="12"%20text-anchor="middle"%20fill="%236b6f80"%3Erequest%3C/text%3E%20%3Ctext%20x="240"%20y="140"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="11"%20text-anchor="middle"%20fill="%236b6f80"%3ESVG%20version,%20case%20F%3C/text%3E%20%3C/svg%3E
[fig-g]: data:image/svg+xml,%3Csvg%20xmlns="http://www.w3.org/2000/svg"%20viewBox="0%200%20480%20160"%20width="480"%20height="160"%20role="img"%20aria-labelledby="t%20d"%3E%20%3Ctitle%20id="t"%3EClient%20to%20Server%3C/title%3E%20%3Cdesc%20id="d"%3EPolished%20SVG%20version%20of%20the%20trial%20diagram.%3C/desc%3E%20%3Crect%20x="0"%20y="0"%20width="480"%20height="160"%20fill="%23f5f5f5"/%3E%20%3Crect%20x="32"%20y="52"%20width="136"%20height="56"%20rx="8"%20fill="%23ffffff"%20stroke="%232d3142"%20stroke-width="1"/%3E%20%3Ctext%20x="100"%20y="86"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="16"%20text-anchor="middle"%20fill="%232d3142"%3EClient%3C/text%3E%20%3Crect%20x="312"%20y="52"%20width="136"%20height="56"%20rx="8"%20fill="%23ffffff"%20stroke="%23bf4520"%20stroke-width="2"/%3E%20%3Ctext%20x="380"%20y="86"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="16"%20text-anchor="middle"%20fill="%23bf4520"%3EServer%3C/text%3E%20%3Cline%20x1="168"%20y1="80"%20x2="304"%20y2="80"%20stroke="%232d3142"%20stroke-width="1"/%3E%20%3Cpath%20d="M304%2074%20L312%2080%20L304%2086%20Z"%20fill="%232d3142"/%3E%20%3Ctext%20x="240"%20y="72"%20font-family="Consolas,%20Menlo,%20monospace"%20font-size="12"%20text-anchor="middle"%20fill="%236b6f80"%3Erequest%3C/text%3E%20%3Ctext%20x="240"%20y="140"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="11"%20text-anchor="middle"%20fill="%236b6f80"%3ESVG%20version,%20case%20G%3C/text%3E%20%3C/svg%3E
