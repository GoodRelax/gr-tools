# md-svg-fallback trial 3

Layout under test (one `.md`, no viewer of our own):

- At the figure position in the body: an SVG image reference with an
  empty alt text (`![][fig-x]`), followed by the Mermaid source.
- At the end of the file: only the SVG data, as reference-style image
  definitions with `data:` URIs.

Goal per viewer, at the same body position:

| Viewer | Shows | Hides |
|---|---|---|
| GitHub | Mermaid | SVG (data URI dropped; empty alt leaves no box) |
| GRSMD | SVG | Mermaid (via `<div style="display:none">`) |
| Obsidian | SVG | Mermaid (via `%%` comment markers) |

GitHub prints `%%` lines as text, so each case writes the `%%` marker in
a form GitHub hides for sure. The question is whether Obsidian still
reads it as a comment marker. Node names carry the case letter
(`Client_H` and so on); the SVG caption says `case H` and so on.

| Case | Marker line before and after the Mermaid | GitHub hides it because |
|---|---|---|
| H | `[//]: # (%%)` | link reference definition |
| I | `[%%]: #` | link reference definition |
| J | `<!-- %% -->` | HTML comment |

## Case H

Text before the figure.

![][fig-h]

<div style="display:none">

[//]: # (%%)

```mermaid
flowchart LR
  A[Client_H] -->|request| B[Server_H]
```

[//]: # (%%)

</div>

Text after the figure.

## Case I

Text before the figure.

![][fig-i]

<div style="display:none">

[%%]: #

```mermaid
flowchart LR
  A[Client_I] -->|request| B[Server_I]
```

[%%]: #

</div>

Text after the figure.

## Case J

Text before the figure.

![][fig-j]

<div style="display:none">

<!-- %% -->

```mermaid
flowchart LR
  A[Client_J] -->|request| B[Server_J]
```

<!-- %% -->

</div>

Text after the figure.

## Results

| Viewer | Case H | Case I | Case J |
|---|---|---|---|
| GitHub (repo view) | | | |
| GRSMD | | | |
| Obsidian (reading view) | | | |
| Obsidian (live preview) | | | |

[fig-h]: data:image/svg+xml,%3Csvg%20xmlns="http://www.w3.org/2000/svg"%20viewBox="0%200%20480%20160"%20width="480"%20height="160"%20role="img"%20aria-labelledby="t%20d"%3E%20%3Ctitle%20id="t"%3EClient%20to%20Server%3C/title%3E%20%3Cdesc%20id="d"%3EPolished%20SVG%20version%20of%20the%20trial%20diagram.%3C/desc%3E%20%3Crect%20x="0"%20y="0"%20width="480"%20height="160"%20fill="%23f5f5f5"/%3E%20%3Crect%20x="32"%20y="52"%20width="136"%20height="56"%20rx="8"%20fill="%23ffffff"%20stroke="%232d3142"%20stroke-width="1"/%3E%20%3Ctext%20x="100"%20y="86"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="16"%20text-anchor="middle"%20fill="%232d3142"%3EClient%3C/text%3E%20%3Crect%20x="312"%20y="52"%20width="136"%20height="56"%20rx="8"%20fill="%23ffffff"%20stroke="%23bf4520"%20stroke-width="2"/%3E%20%3Ctext%20x="380"%20y="86"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="16"%20text-anchor="middle"%20fill="%23bf4520"%3EServer%3C/text%3E%20%3Cline%20x1="168"%20y1="80"%20x2="304"%20y2="80"%20stroke="%232d3142"%20stroke-width="1"/%3E%20%3Cpath%20d="M304%2074%20L312%2080%20L304%2086%20Z"%20fill="%232d3142"/%3E%20%3Ctext%20x="240"%20y="72"%20font-family="Consolas,%20Menlo,%20monospace"%20font-size="12"%20text-anchor="middle"%20fill="%236b6f80"%3Erequest%3C/text%3E%20%3Ctext%20x="240"%20y="140"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="11"%20text-anchor="middle"%20fill="%236b6f80"%3ESVG%20version,%20case%20H%3C/text%3E%20%3C/svg%3E
[fig-i]: data:image/svg+xml,%3Csvg%20xmlns="http://www.w3.org/2000/svg"%20viewBox="0%200%20480%20160"%20width="480"%20height="160"%20role="img"%20aria-labelledby="t%20d"%3E%20%3Ctitle%20id="t"%3EClient%20to%20Server%3C/title%3E%20%3Cdesc%20id="d"%3EPolished%20SVG%20version%20of%20the%20trial%20diagram.%3C/desc%3E%20%3Crect%20x="0"%20y="0"%20width="480"%20height="160"%20fill="%23f5f5f5"/%3E%20%3Crect%20x="32"%20y="52"%20width="136"%20height="56"%20rx="8"%20fill="%23ffffff"%20stroke="%232d3142"%20stroke-width="1"/%3E%20%3Ctext%20x="100"%20y="86"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="16"%20text-anchor="middle"%20fill="%232d3142"%3EClient%3C/text%3E%20%3Crect%20x="312"%20y="52"%20width="136"%20height="56"%20rx="8"%20fill="%23ffffff"%20stroke="%23bf4520"%20stroke-width="2"/%3E%20%3Ctext%20x="380"%20y="86"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="16"%20text-anchor="middle"%20fill="%23bf4520"%3EServer%3C/text%3E%20%3Cline%20x1="168"%20y1="80"%20x2="304"%20y2="80"%20stroke="%232d3142"%20stroke-width="1"/%3E%20%3Cpath%20d="M304%2074%20L312%2080%20L304%2086%20Z"%20fill="%232d3142"/%3E%20%3Ctext%20x="240"%20y="72"%20font-family="Consolas,%20Menlo,%20monospace"%20font-size="12"%20text-anchor="middle"%20fill="%236b6f80"%3Erequest%3C/text%3E%20%3Ctext%20x="240"%20y="140"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="11"%20text-anchor="middle"%20fill="%236b6f80"%3ESVG%20version,%20case%20I%3C/text%3E%20%3C/svg%3E
[fig-j]: data:image/svg+xml,%3Csvg%20xmlns="http://www.w3.org/2000/svg"%20viewBox="0%200%20480%20160"%20width="480"%20height="160"%20role="img"%20aria-labelledby="t%20d"%3E%20%3Ctitle%20id="t"%3EClient%20to%20Server%3C/title%3E%20%3Cdesc%20id="d"%3EPolished%20SVG%20version%20of%20the%20trial%20diagram.%3C/desc%3E%20%3Crect%20x="0"%20y="0"%20width="480"%20height="160"%20fill="%23f5f5f5"/%3E%20%3Crect%20x="32"%20y="52"%20width="136"%20height="56"%20rx="8"%20fill="%23ffffff"%20stroke="%232d3142"%20stroke-width="1"/%3E%20%3Ctext%20x="100"%20y="86"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="16"%20text-anchor="middle"%20fill="%232d3142"%3EClient%3C/text%3E%20%3Crect%20x="312"%20y="52"%20width="136"%20height="56"%20rx="8"%20fill="%23ffffff"%20stroke="%23bf4520"%20stroke-width="2"/%3E%20%3Ctext%20x="380"%20y="86"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="16"%20text-anchor="middle"%20fill="%23bf4520"%3EServer%3C/text%3E%20%3Cline%20x1="168"%20y1="80"%20x2="304"%20y2="80"%20stroke="%232d3142"%20stroke-width="1"/%3E%20%3Cpath%20d="M304%2074%20L312%2080%20L304%2086%20Z"%20fill="%232d3142"/%3E%20%3Ctext%20x="240"%20y="72"%20font-family="Consolas,%20Menlo,%20monospace"%20font-size="12"%20text-anchor="middle"%20fill="%236b6f80"%3Erequest%3C/text%3E%20%3Ctext%20x="240"%20y="140"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="11"%20text-anchor="middle"%20fill="%236b6f80"%3ESVG%20version,%20case%20J%3C/text%3E%20%3C/svg%3E
