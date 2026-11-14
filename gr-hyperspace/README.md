# gr-hyperspace

Travel through a space of up to 12 dimensions in one HTML file.
Hold an axis key, move the mouse or trackball, and the matching axis turns.

Open `index.html` in a browser. Nothing is installed and nothing leaves the page.

## Keys

The twelve keys on the left of the keyboard stand for twelve axes:

```
Q W E R    axes 1-4
 A S D F   axes 5-8
  Z X C V  axes 9-12
```

| Input | What turns |
|---|---|
| Drag (no key) | The first three screen axes, as in an ordinary 3D viewer |
| Hold one key and move | That axis swings toward the pointer; a hidden axis comes into view this way |
| Hold two keys and move | The plane of those two axes turns |
| Space | Travel mode (pointer lock): every move turns the space; Esc leaves |
| Scroll, right-drag, Shift+drag, arrow keys | Move the view |
| Ctrl+wheel, trackpad pinch, + and - | Zoom at the pointer (up to 400x) |
| Double-click or double-tap a point | Fly to it; the view then turns around it |
| H | Hide or show the panel |
| Touch | One finger turns, two fingers move and zoom; tap a key on screen to lock it |

With a key held, no mouse button is needed, so a trackball works as it is.

## What is on the screen

- Screen right, screen up and depth are the first three view axes.
- Colour shows the fourth view axis: blue below zero, grey at zero, orange above.
- The compass at the bottom left shows each data axis as seen on the screen; a short arrow means the axis points into the hidden directions.

## Built-in spaces

| Group | Space | What to look for |
|---|---|---|
| Complex functions | Complex quadratic (4D) | The phantom parabola crosses zero at the complex roots |
| Complex functions | Elliptic curve y^2 = x^3 + ax + b (4D) | With x and y complex the curve is a torus; the familiar real curve is one slice |
| Physics | Calabi-Yau slice z1^n + z2^n = 1 (4D) | The string-theory picture (A. J. Hanson's construction), n^2 coloured patches |
| Physics | Spacetime and the Lorentz boost (4D) | Hold R (t) with Q or W to boost: clocks tilt, "now" tilts, the light cone stays |
| Physics | Qubit states and the Hopf fibration (4D) | Each circle is one state up to global phase; any two circles are linked (stereographic projection) |
| 4D regular polytopes | 5-, 8-, 16-, 24-, 120-, 600-cell | All six; the 24-cell exists only in 4D |
| Surfaces in 4D | Klein bottle | Each 3D shadow squashes one tube circle; in 4D the tube is round everywhere |
| Surfaces in 4D | Clifford torus | A flat torus on the 3-sphere; turn the pole with R to turn it inside out |
| Higher dimensions | n-cube, n-simplex, n-orthoplex | A slider sets n, up to 10 or 12 |
| Higher dimensions | E8 (8D) | 240 roots; on the Coxeter plane they fall on 8 rings of 30 |

**Complex quadratic f(z) = z^2 + bz + c (4D).**
The input z = x + iy and the output f(z) = u + iv are both complex, so the graph is a surface in (Re z, Im z, Re f, Im f).

- Yellow: the real parabola (real input, real output).
- Pink: the phantom parabola. On the line Re z = -b/2 the output stays real: f(-b/2 + iy) = c - b^2/4 - y^2. This downward parabola crosses zero at the complex roots.
- White dots: the roots.

With b = 0 and c = 1 the real parabola never touches zero, and the phantom parabola crosses zero at z = +i and z = -i.
The view buttons put the two parabolas, the input plane and the output plane face on.

**Tesseract (4D cube).**

## Your own points

Load a JSON file:

```json
{
  "title": "glossary",
  "axes": ["axis 1", "axis 2", "axis 3", "axis 4"],
  "points": [
    { "label": "term A", "v": [0.1, 0.4, -0.2, 0.9] },
    { "label": "term B", "v": [0.3, -0.1, 0.5, 0.2] }
  ],
  "edges": [[0, 1]]
}
```

- `v` may be longer than 12 (for example word embeddings of 768 or 3,072 numbers); the page reduces it to 12 with PCA and names the axes `PC1 12.3%`, ... by their share of the variance.
- `group` is optional; points of one group share a colour and the legend counts them.
- `edges` is optional; each pair joins two points by their index.
- The page centres the points and scales them to fit.
- Point at a point: it and its linked points light up. Find lights up every label that contains the text.
- Nearby lists the 10 closest points by distance in every original dimension; tap one to fly there.
- Tap a group in the legend to hide or show it.
- A JSON named `gr-scheduler-glossary.json` published next to the page opens first (the page cannot fetch it when opened as a local file).

## A glossary as points

`scripts/glossary_points.py` turns a Markdown glossary table into such a JSON (Python 3 and numpy).

```
python scripts/glossary_points.py --glossary tbl-glossary.md --relations terms.tsv \
    --spec-dir docs/spec --out samples/glossary.json --title "my glossary" \
    --ja-words --ja-stopwords scripts/ja-stopwords.txt
```

- Every glossary row is a point. A name that a definition uses in backticks but the glossary does not define becomes a point too (group `used in definitions`).
- With `--ja-words`, the Japanese compound nouns of the definitions become points too (group `Japanese word in definitions`). This needs [Janome](https://github.com/mocobeta/janome) (`pip install janome`). A word is kept when at least 2 definitions use it (`--ja-min-rows`) or the specification has it at least 3 times (`--ja-min-lines`). `scripts/ja-stopwords.txt` lists words to leave out (`--ja-stopwords`).
- Links: typed relations from the optional TSV (`id, table, en, ja, parent_id, relation, ...`), and "the definition of A uses B".
- Vector of a point: its graph neighbourhood (one and two steps) joined with its co-occurrence (PPMI) with the other points over the lines of the specification; PCA reduces it to 12.
- `samples/gr-scheduler-glossary.json` is the glossary of [gr-scheduler](https://github.com/GoodRelax/gr-scheduler) made this way.
