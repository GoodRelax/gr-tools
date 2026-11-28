# md-svg-fallback trial 4

Round 3 result (see `trial-3.md`): the body layout works on GitHub
(Mermaid only) and on GRSMD (SVG only). Obsidian shows both, because it
does not read `%%` inside a link reference definition or an HTML comment
as a comment marker.

Round 4 tries everything else that might make Obsidian skip the Mermaid
while GitHub still draws it. Each case keeps the same body layout:
an empty-alt SVG reference, then the Mermaid inside
`<div style="display:none">` (for GRSMD), with SVG data at the end.

- K1 to K6 change how the fence is written. Hope: GitHub still draws
  Mermaid, Obsidian does not (it may show plain code instead).
- L and O hide a `%%` marker in places GitHub renders as nothing.
  Hope: Obsidian reads it as a comment marker.

Node names and SVG captions carry the case label (`Client_K1`, `case K1`).

## Case K1

Variant: info string with an extra word: ```` ```mermaid x ````

Text before the figure.

![][fig-k1]

<div style="display:none">

```mermaid x
flowchart LR
  A[Client_K1] -->|request| B[Server_K1]
```

</div>

Text after the figure.

## Case K2

Variant: info string with attributes: ```` ```mermaid {.x} ````

Text before the figure.

![][fig-k2]

<div style="display:none">

```mermaid {.x}
flowchart LR
  A[Client_K2] -->|request| B[Server_K2]
```

</div>

Text after the figure.

## Case K3

Variant: space before the language: ```` ``` mermaid ````

Text before the figure.

![][fig-k3]

<div style="display:none">

``` mermaid
flowchart LR
  A[Client_K3] -->|request| B[Server_K3]
```

</div>

Text after the figure.

## Case K4

Variant: tilde fence: `~~~mermaid`

Text before the figure.

![][fig-k4]

<div style="display:none">

~~~mermaid
flowchart LR
  A[Client_K4] -->|request| B[Server_K4]
~~~

</div>

Text after the figure.

## Case K5

Variant: capital letter: ```` ```Mermaid ````

Text before the figure.

![][fig-k5]

<div style="display:none">

```Mermaid
flowchart LR
  A[Client_K5] -->|request| B[Server_K5]
```

</div>

Text after the figure.

## Case K6

Variant: four-backtick fence: ````` ````mermaid `````

Text before the figure.

![][fig-k6]

<div style="display:none">

````mermaid
flowchart LR
  A[Client_K6] -->|request| B[Server_K6]
````

</div>

Text after the figure.

## Case L

Variant: `%%` in an attribute of an empty span: `<span title="%%"></span>`

Text before the figure.

![][fig-l]

<div style="display:none">

<span title="%%"></span>

```mermaid
flowchart LR
  A[Client_L] -->|request| B[Server_L]
```

<span title="%%"></span>

</div>

Text after the figure.

## Case O

Variant: `%%` as the URL of an empty link: `[](%%)`

Text before the figure.

![][fig-o]

<div style="display:none">

[](%%)

```mermaid
flowchart LR
  A[Client_O] -->|request| B[Server_O]
```

[](%%)

</div>

Text after the figure.

## Results

| Case | GitHub | GRSMD | Obsidian (reading view) |
|---|---|---|---|
| K1 | | | |
| K2 | | | |
| K3 | | | |
| K4 | | | |
| K5 | | | |
| K6 | | | |
| L | | | |
| O | | | |

[fig-k1]: data:image/svg+xml,%3Csvg%20xmlns="http://www.w3.org/2000/svg"%20viewBox="0%200%20480%20160"%20width="480"%20height="160"%20role="img"%20aria-labelledby="t%20d"%3E%20%3Ctitle%20id="t"%3EClient%20to%20Server%3C/title%3E%20%3Cdesc%20id="d"%3EPolished%20SVG%20version%20of%20the%20trial%20diagram.%3C/desc%3E%20%3Crect%20x="0"%20y="0"%20width="480"%20height="160"%20fill="%23f5f5f5"/%3E%20%3Crect%20x="32"%20y="52"%20width="136"%20height="56"%20rx="8"%20fill="%23ffffff"%20stroke="%232d3142"%20stroke-width="1"/%3E%20%3Ctext%20x="100"%20y="86"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="16"%20text-anchor="middle"%20fill="%232d3142"%3EClient%3C/text%3E%20%3Crect%20x="312"%20y="52"%20width="136"%20height="56"%20rx="8"%20fill="%23ffffff"%20stroke="%23bf4520"%20stroke-width="2"/%3E%20%3Ctext%20x="380"%20y="86"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="16"%20text-anchor="middle"%20fill="%23bf4520"%3EServer%3C/text%3E%20%3Cline%20x1="168"%20y1="80"%20x2="304"%20y2="80"%20stroke="%232d3142"%20stroke-width="1"/%3E%20%3Cpath%20d="M304%2074%20L312%2080%20L304%2086%20Z"%20fill="%232d3142"/%3E%20%3Ctext%20x="240"%20y="72"%20font-family="Consolas,%20Menlo,%20monospace"%20font-size="12"%20text-anchor="middle"%20fill="%236b6f80"%3Erequest%3C/text%3E%20%3Ctext%20x="240"%20y="140"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="11"%20text-anchor="middle"%20fill="%236b6f80"%3ESVG%20version,%20case%20K1%3C/text%3E%20%3C/svg%3E
[fig-k2]: data:image/svg+xml,%3Csvg%20xmlns="http://www.w3.org/2000/svg"%20viewBox="0%200%20480%20160"%20width="480"%20height="160"%20role="img"%20aria-labelledby="t%20d"%3E%20%3Ctitle%20id="t"%3EClient%20to%20Server%3C/title%3E%20%3Cdesc%20id="d"%3EPolished%20SVG%20version%20of%20the%20trial%20diagram.%3C/desc%3E%20%3Crect%20x="0"%20y="0"%20width="480"%20height="160"%20fill="%23f5f5f5"/%3E%20%3Crect%20x="32"%20y="52"%20width="136"%20height="56"%20rx="8"%20fill="%23ffffff"%20stroke="%232d3142"%20stroke-width="1"/%3E%20%3Ctext%20x="100"%20y="86"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="16"%20text-anchor="middle"%20fill="%232d3142"%3EClient%3C/text%3E%20%3Crect%20x="312"%20y="52"%20width="136"%20height="56"%20rx="8"%20fill="%23ffffff"%20stroke="%23bf4520"%20stroke-width="2"/%3E%20%3Ctext%20x="380"%20y="86"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="16"%20text-anchor="middle"%20fill="%23bf4520"%3EServer%3C/text%3E%20%3Cline%20x1="168"%20y1="80"%20x2="304"%20y2="80"%20stroke="%232d3142"%20stroke-width="1"/%3E%20%3Cpath%20d="M304%2074%20L312%2080%20L304%2086%20Z"%20fill="%232d3142"/%3E%20%3Ctext%20x="240"%20y="72"%20font-family="Consolas,%20Menlo,%20monospace"%20font-size="12"%20text-anchor="middle"%20fill="%236b6f80"%3Erequest%3C/text%3E%20%3Ctext%20x="240"%20y="140"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="11"%20text-anchor="middle"%20fill="%236b6f80"%3ESVG%20version,%20case%20K2%3C/text%3E%20%3C/svg%3E
[fig-k3]: data:image/svg+xml,%3Csvg%20xmlns="http://www.w3.org/2000/svg"%20viewBox="0%200%20480%20160"%20width="480"%20height="160"%20role="img"%20aria-labelledby="t%20d"%3E%20%3Ctitle%20id="t"%3EClient%20to%20Server%3C/title%3E%20%3Cdesc%20id="d"%3EPolished%20SVG%20version%20of%20the%20trial%20diagram.%3C/desc%3E%20%3Crect%20x="0"%20y="0"%20width="480"%20height="160"%20fill="%23f5f5f5"/%3E%20%3Crect%20x="32"%20y="52"%20width="136"%20height="56"%20rx="8"%20fill="%23ffffff"%20stroke="%232d3142"%20stroke-width="1"/%3E%20%3Ctext%20x="100"%20y="86"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="16"%20text-anchor="middle"%20fill="%232d3142"%3EClient%3C/text%3E%20%3Crect%20x="312"%20y="52"%20width="136"%20height="56"%20rx="8"%20fill="%23ffffff"%20stroke="%23bf4520"%20stroke-width="2"/%3E%20%3Ctext%20x="380"%20y="86"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="16"%20text-anchor="middle"%20fill="%23bf4520"%3EServer%3C/text%3E%20%3Cline%20x1="168"%20y1="80"%20x2="304"%20y2="80"%20stroke="%232d3142"%20stroke-width="1"/%3E%20%3Cpath%20d="M304%2074%20L312%2080%20L304%2086%20Z"%20fill="%232d3142"/%3E%20%3Ctext%20x="240"%20y="72"%20font-family="Consolas,%20Menlo,%20monospace"%20font-size="12"%20text-anchor="middle"%20fill="%236b6f80"%3Erequest%3C/text%3E%20%3Ctext%20x="240"%20y="140"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="11"%20text-anchor="middle"%20fill="%236b6f80"%3ESVG%20version,%20case%20K3%3C/text%3E%20%3C/svg%3E
[fig-k4]: data:image/svg+xml,%3Csvg%20xmlns="http://www.w3.org/2000/svg"%20viewBox="0%200%20480%20160"%20width="480"%20height="160"%20role="img"%20aria-labelledby="t%20d"%3E%20%3Ctitle%20id="t"%3EClient%20to%20Server%3C/title%3E%20%3Cdesc%20id="d"%3EPolished%20SVG%20version%20of%20the%20trial%20diagram.%3C/desc%3E%20%3Crect%20x="0"%20y="0"%20width="480"%20height="160"%20fill="%23f5f5f5"/%3E%20%3Crect%20x="32"%20y="52"%20width="136"%20height="56"%20rx="8"%20fill="%23ffffff"%20stroke="%232d3142"%20stroke-width="1"/%3E%20%3Ctext%20x="100"%20y="86"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="16"%20text-anchor="middle"%20fill="%232d3142"%3EClient%3C/text%3E%20%3Crect%20x="312"%20y="52"%20width="136"%20height="56"%20rx="8"%20fill="%23ffffff"%20stroke="%23bf4520"%20stroke-width="2"/%3E%20%3Ctext%20x="380"%20y="86"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="16"%20text-anchor="middle"%20fill="%23bf4520"%3EServer%3C/text%3E%20%3Cline%20x1="168"%20y1="80"%20x2="304"%20y2="80"%20stroke="%232d3142"%20stroke-width="1"/%3E%20%3Cpath%20d="M304%2074%20L312%2080%20L304%2086%20Z"%20fill="%232d3142"/%3E%20%3Ctext%20x="240"%20y="72"%20font-family="Consolas,%20Menlo,%20monospace"%20font-size="12"%20text-anchor="middle"%20fill="%236b6f80"%3Erequest%3C/text%3E%20%3Ctext%20x="240"%20y="140"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="11"%20text-anchor="middle"%20fill="%236b6f80"%3ESVG%20version,%20case%20K4%3C/text%3E%20%3C/svg%3E
[fig-k5]: data:image/svg+xml,%3Csvg%20xmlns="http://www.w3.org/2000/svg"%20viewBox="0%200%20480%20160"%20width="480"%20height="160"%20role="img"%20aria-labelledby="t%20d"%3E%20%3Ctitle%20id="t"%3EClient%20to%20Server%3C/title%3E%20%3Cdesc%20id="d"%3EPolished%20SVG%20version%20of%20the%20trial%20diagram.%3C/desc%3E%20%3Crect%20x="0"%20y="0"%20width="480"%20height="160"%20fill="%23f5f5f5"/%3E%20%3Crect%20x="32"%20y="52"%20width="136"%20height="56"%20rx="8"%20fill="%23ffffff"%20stroke="%232d3142"%20stroke-width="1"/%3E%20%3Ctext%20x="100"%20y="86"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="16"%20text-anchor="middle"%20fill="%232d3142"%3EClient%3C/text%3E%20%3Crect%20x="312"%20y="52"%20width="136"%20height="56"%20rx="8"%20fill="%23ffffff"%20stroke="%23bf4520"%20stroke-width="2"/%3E%20%3Ctext%20x="380"%20y="86"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="16"%20text-anchor="middle"%20fill="%23bf4520"%3EServer%3C/text%3E%20%3Cline%20x1="168"%20y1="80"%20x2="304"%20y2="80"%20stroke="%232d3142"%20stroke-width="1"/%3E%20%3Cpath%20d="M304%2074%20L312%2080%20L304%2086%20Z"%20fill="%232d3142"/%3E%20%3Ctext%20x="240"%20y="72"%20font-family="Consolas,%20Menlo,%20monospace"%20font-size="12"%20text-anchor="middle"%20fill="%236b6f80"%3Erequest%3C/text%3E%20%3Ctext%20x="240"%20y="140"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="11"%20text-anchor="middle"%20fill="%236b6f80"%3ESVG%20version,%20case%20K5%3C/text%3E%20%3C/svg%3E
[fig-k6]: data:image/svg+xml,%3Csvg%20xmlns="http://www.w3.org/2000/svg"%20viewBox="0%200%20480%20160"%20width="480"%20height="160"%20role="img"%20aria-labelledby="t%20d"%3E%20%3Ctitle%20id="t"%3EClient%20to%20Server%3C/title%3E%20%3Cdesc%20id="d"%3EPolished%20SVG%20version%20of%20the%20trial%20diagram.%3C/desc%3E%20%3Crect%20x="0"%20y="0"%20width="480"%20height="160"%20fill="%23f5f5f5"/%3E%20%3Crect%20x="32"%20y="52"%20width="136"%20height="56"%20rx="8"%20fill="%23ffffff"%20stroke="%232d3142"%20stroke-width="1"/%3E%20%3Ctext%20x="100"%20y="86"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="16"%20text-anchor="middle"%20fill="%232d3142"%3EClient%3C/text%3E%20%3Crect%20x="312"%20y="52"%20width="136"%20height="56"%20rx="8"%20fill="%23ffffff"%20stroke="%23bf4520"%20stroke-width="2"/%3E%20%3Ctext%20x="380"%20y="86"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="16"%20text-anchor="middle"%20fill="%23bf4520"%3EServer%3C/text%3E%20%3Cline%20x1="168"%20y1="80"%20x2="304"%20y2="80"%20stroke="%232d3142"%20stroke-width="1"/%3E%20%3Cpath%20d="M304%2074%20L312%2080%20L304%2086%20Z"%20fill="%232d3142"/%3E%20%3Ctext%20x="240"%20y="72"%20font-family="Consolas,%20Menlo,%20monospace"%20font-size="12"%20text-anchor="middle"%20fill="%236b6f80"%3Erequest%3C/text%3E%20%3Ctext%20x="240"%20y="140"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="11"%20text-anchor="middle"%20fill="%236b6f80"%3ESVG%20version,%20case%20K6%3C/text%3E%20%3C/svg%3E
[fig-l]: data:image/svg+xml,%3Csvg%20xmlns="http://www.w3.org/2000/svg"%20viewBox="0%200%20480%20160"%20width="480"%20height="160"%20role="img"%20aria-labelledby="t%20d"%3E%20%3Ctitle%20id="t"%3EClient%20to%20Server%3C/title%3E%20%3Cdesc%20id="d"%3EPolished%20SVG%20version%20of%20the%20trial%20diagram.%3C/desc%3E%20%3Crect%20x="0"%20y="0"%20width="480"%20height="160"%20fill="%23f5f5f5"/%3E%20%3Crect%20x="32"%20y="52"%20width="136"%20height="56"%20rx="8"%20fill="%23ffffff"%20stroke="%232d3142"%20stroke-width="1"/%3E%20%3Ctext%20x="100"%20y="86"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="16"%20text-anchor="middle"%20fill="%232d3142"%3EClient%3C/text%3E%20%3Crect%20x="312"%20y="52"%20width="136"%20height="56"%20rx="8"%20fill="%23ffffff"%20stroke="%23bf4520"%20stroke-width="2"/%3E%20%3Ctext%20x="380"%20y="86"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="16"%20text-anchor="middle"%20fill="%23bf4520"%3EServer%3C/text%3E%20%3Cline%20x1="168"%20y1="80"%20x2="304"%20y2="80"%20stroke="%232d3142"%20stroke-width="1"/%3E%20%3Cpath%20d="M304%2074%20L312%2080%20L304%2086%20Z"%20fill="%232d3142"/%3E%20%3Ctext%20x="240"%20y="72"%20font-family="Consolas,%20Menlo,%20monospace"%20font-size="12"%20text-anchor="middle"%20fill="%236b6f80"%3Erequest%3C/text%3E%20%3Ctext%20x="240"%20y="140"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="11"%20text-anchor="middle"%20fill="%236b6f80"%3ESVG%20version,%20case%20L%3C/text%3E%20%3C/svg%3E
[fig-o]: data:image/svg+xml,%3Csvg%20xmlns="http://www.w3.org/2000/svg"%20viewBox="0%200%20480%20160"%20width="480"%20height="160"%20role="img"%20aria-labelledby="t%20d"%3E%20%3Ctitle%20id="t"%3EClient%20to%20Server%3C/title%3E%20%3Cdesc%20id="d"%3EPolished%20SVG%20version%20of%20the%20trial%20diagram.%3C/desc%3E%20%3Crect%20x="0"%20y="0"%20width="480"%20height="160"%20fill="%23f5f5f5"/%3E%20%3Crect%20x="32"%20y="52"%20width="136"%20height="56"%20rx="8"%20fill="%23ffffff"%20stroke="%232d3142"%20stroke-width="1"/%3E%20%3Ctext%20x="100"%20y="86"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="16"%20text-anchor="middle"%20fill="%232d3142"%3EClient%3C/text%3E%20%3Crect%20x="312"%20y="52"%20width="136"%20height="56"%20rx="8"%20fill="%23ffffff"%20stroke="%23bf4520"%20stroke-width="2"/%3E%20%3Ctext%20x="380"%20y="86"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="16"%20text-anchor="middle"%20fill="%23bf4520"%3EServer%3C/text%3E%20%3Cline%20x1="168"%20y1="80"%20x2="304"%20y2="80"%20stroke="%232d3142"%20stroke-width="1"/%3E%20%3Cpath%20d="M304%2074%20L312%2080%20L304%2086%20Z"%20fill="%232d3142"/%3E%20%3Ctext%20x="240"%20y="72"%20font-family="Consolas,%20Menlo,%20monospace"%20font-size="12"%20text-anchor="middle"%20fill="%236b6f80"%3Erequest%3C/text%3E%20%3Ctext%20x="240"%20y="140"%20font-family="Segoe%20UI,%20Helvetica,%20Arial,%20sans-serif"%20font-size="11"%20text-anchor="middle"%20fill="%236b6f80"%3ESVG%20version,%20case%20O%3C/text%3E%20%3C/svg%3E
