"""Turn a Markdown glossary into points for gr-hyperspace.

Every glossary row becomes a node. Every name that a definition uses but the
glossary does not define becomes a node too ("used in definitions").
Each node gets a feature vector from two sources:

  1. Graph: typed relations (kind_of, part_of, ...) from an optional TSV, plus
     "definition of A uses B" links. Feature = row of I + S + S^2/2, where S is
     the symmetric-normalised adjacency (one and two steps away).
  2. Co-occurrence: lines of the specification where two nodes appear
     together, weighted by positive pointwise mutual information (PPMI).

The two blocks are row-normalised, joined, and reduced to 12 dimensions with
PCA (SVD of the centred matrix). The output JSON loads into index.html.

Usage:
  python glossary_points.py --glossary tbl-glossary.md --relations terms.tsv \
      --spec-dir docs/spec --out glossary.json [--with-icons]
"""

import argparse
import json
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

DIMS = 12
ROW_RE = re.compile(r"^\|\s*([A-Z]+-\d+[a-z]?)\s*\|(.*)\|\s*$")
TICK_RE = re.compile(r"`([^`]+)`")
BOLD_RE = re.compile(r"\*\*(.+?)\*\*")
SPEC_ID_RE = re.compile(r"^[A-Z][A-Z0-9]*(-[A-Z0-9]+)+[a-z]?$")
NAME_TOKEN_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_. ]{0,40}$")
FULLWIDTH_PARENS_RE = re.compile("\uff08.*?\uff09")
JA_STOP = "\u3002"  # ideographic full stop

GROUPS = {
    "N": "data (N)",
    "P": "property (P)",
    "U": "UI part (U)",
    "K": "setting key (K)",
    "VK": "value word (VK)",
    "X": "translation exception (X)",
    "IC": "icon (IC)",
}
USED_GROUP = "used in definitions"
JA_GROUP = "Japanese word in definitions"
STRUCT_GROUP = "structure"
RELATION_WEIGHT = 2.0
USE_WEIGHT = 1.0


def _j(*codes):
    """Build a Japanese string from code points, so this file stays ASCII."""
    return "".join(chr(c) for c in codes)


# Part-of-speech names that Janome (IPADIC) reports.
POS_NOUN = _j(0x540D, 0x8A5E)
POS_PREFIX = _j(0x63A5, 0x982D, 0x8A5E)
POS_SUFFIX = _j(0x63A5, 0x5C3E)
POS_NOUN_KEEP = {
    _j(0x4E00, 0x822C),                           # general
    _j(0x56FA, 0x6709, 0x540D, 0x8A5E),           # proper noun
    _j(0x30B5, 0x5909, 0x63A5, 0x7D9A),           # verbal noun
    _j(0x5F62, 0x5BB9, 0x52D5, 0x8A5E, 0x8A9E, 0x5E79),  # adjectival noun stem
}
KANA_KANJI_RE = re.compile("[" + chr(0x3040) + "-" + chr(0x30FF) + chr(0x4E00) + "-" + chr(0x9FFF) + "]")
KATAKANA_RE = re.compile("^[" + chr(0x30A1) + "-" + chr(0x30FA) + chr(0x30FC) + "]+$")  # no middle dot
MIDDLE_DOT = chr(0x30FB)


def ja_compounds(tokenizer, text):
    """Compound nouns of a Japanese text: runs of nouns, a leading prefix, trailing suffixes.
    Katakana pieces always join, so a word the dictionary splits stays whole."""
    text = TICK_RE.sub(" ", text).replace("<br>", " ").replace("*", " ")
    words, run = [], []
    for t in tokenizer.tokenize(text):
        pos = t.part_of_speech.split(",")
        katakana = bool(KATAKANA_RE.match(t.surface)) and run and KATAKANA_RE.match(run[-1])
        if katakana or (pos[0] == POS_NOUN and (pos[1] in POS_NOUN_KEEP or (pos[1] == POS_SUFFIX and run))):
            run.append(t.surface)
            continue
        if pos[0] == POS_PREFIX and not run:
            run.append(t.surface)
            continue
        if run:
            words.append("".join(run))
        run = []
    if run:
        words.append("".join(run))
    words = [part for w in words for part in w.split(MIDDLE_DOT)]  # "A-B-C" lists are three words
    return {w for w in words if len(w) >= 2 and KANA_KANJI_RE.search(w)}


def clean(text):
    return BOLD_RE.sub(r"\1", text).strip()


def first_ja_label(cell):
    head = cell.split("<br>")[0].split(JA_STOP)[0]
    head = FULLWIDTH_PARENS_RE.sub("", clean(head))
    return [part.strip() for part in head.split(" / ") if part.strip()]


def is_name_token(token):
    return bool(NAME_TOKEN_RE.match(token)) and not SPEC_ID_RE.match(token) and ".md" not in token


class Node:
    def __init__(self, key, group, names=(), ja=(), label="", definition=""):
        self.key = key
        self.group = group
        self.names = list(names)
        self.ja = list(ja)
        self.label = label
        self.definition = definition


def parse_glossary(path, with_icons):
    nodes = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        m = ROW_RE.match(line.strip())
        if not m:
            continue
        row_id = m.group(1)
        prefix = row_id.split("-")[0]
        if prefix not in GROUPS or (prefix == "IC" and not with_icons):
            continue
        cells = [c.strip() for c in m.group(2).split("|")]
        if prefix in ("N", "P", "U", "X"):
            names, ja = TICK_RE.findall(cells[0]), first_ja_label(cells[1] if len(cells) > 1 else "")
            definition = " ".join(cells[1:])
            label = " / ".join(names) + ("  " + " / ".join(ja) if ja else "")
        elif prefix == "K":
            names, ja = TICK_RE.findall(cells[1] if len(cells) > 1 else ""), []
            definition = " ".join(cells[2:])
            label = " / ".join(names)
        elif prefix == "VK":
            names, ja = [], [clean(cells[0])]
            definition = " ".join(cells[1:])
            label = ja[0]
        else:  # IC: no names of its own; the label is what it opens
            names, ja = [], []
            definition = " ".join(cells)
            label = row_id + " " + clean(cells[2] if len(cells) > 2 else "")[:24]
        nodes.append(Node(row_id, GROUPS[prefix], names, ja, label or row_id, definition))
    return nodes


class Index:
    """Finds nodes in a piece of text: `names`, glossary row ids, Japanese labels."""

    def __init__(self, nodes):
        self.by_name = defaultdict(set)
        self.by_id = {}
        by_ja = defaultdict(set)
        for i, n in enumerate(nodes):
            for name in n.names:
                self.by_name[name].add(i)
            if n.group not in (USED_GROUP, STRUCT_GROUP):
                self.by_id[n.key] = i
            for ja in n.ja:
                if len(ja) >= 2:
                    by_ja[ja].add(i)
        self.by_ja = by_ja
        labels = sorted(by_ja, key=len, reverse=True)
        self.ja_re = re.compile("|".join(map(re.escape, labels))) if labels else None

    def find(self, text, unknown=None):
        found = set()
        for token in TICK_RE.findall(text):
            token = token.strip()
            if token in self.by_id:
                found.add(self.by_id[token])
                continue
            hits = self.by_name.get(token)
            if hits:
                found |= hits
            elif "." in token and self.by_name.get(token.split(".")[0]) is not None:
                found |= self.by_name[token.split(".")[0]]
                if unknown is not None and is_name_token(token):
                    unknown.append(token)
            elif unknown is not None and is_name_token(token):
                unknown.append(token)
        if self.ja_re:
            for m in self.ja_re.finditer(text.replace("`", " ")):
                found |= self.by_ja[m.group(0)]
        return found


def add_edge(edges, a, b, w):
    if a == b:
        return
    key = (min(a, b), max(a, b))
    edges[key] = max(edges.get(key, 0.0), w)


def build(args):
    nodes = parse_glossary(args.glossary, args.with_icons)
    defined = len(nodes)
    edges = {}

    # Relations from the TSV (id, table, en, ja, parent_id, relation, ...).
    dropped = 0
    if args.relations:
        index_of = {n.key: i for i, n in enumerate(nodes)}
        struct_of = {}
        for line in Path(args.relations).read_text(encoding="utf-8").splitlines()[1:]:
            cols = line.split("\t")
            if len(cols) < 6:
                continue
            child, parent, relation = cols[0], cols[4].strip(), cols[5].strip()
            if child not in index_of or not parent or relation in ("root", "none", "relation"):
                dropped += child not in index_of
                continue
            if parent in index_of:
                p = index_of[parent]
            else:
                if parent not in struct_of:
                    struct_of[parent] = len(nodes)
                    nodes.append(Node("S:" + parent, STRUCT_GROUP, label=parent))
                p = struct_of[parent]
            add_edge(edges, index_of[child], p, RELATION_WEIGHT)

    # Names a definition uses. Unknown names become nodes of their own.
    index = Index(nodes)
    used_names = {}
    for i in range(defined):
        unknown = []
        for j in index.find(nodes[i].definition, unknown):
            add_edge(edges, i, j, USE_WEIGHT)
        for token in unknown:
            if token not in used_names:
                used_names[token] = len(nodes)
                nodes.append(Node("D:" + token, USED_GROUP, names=[token], label=token))
            add_edge(edges, i, used_names[token], USE_WEIGHT)

    glossary = Path(args.glossary).resolve()
    files = sorted(Path(args.spec_dir).glob("*.md")) + sorted(Path(args.spec_dir).glob("_assets/*.md"))
    spec_lines = [line for f in files if f.resolve() != glossary
                  for line in f.read_text(encoding="utf-8").splitlines()]

    # Japanese words the definitions use (compound nouns), when asked for.
    ja_stats = {}
    if args.ja_words:
        from janome.tokenizer import Tokenizer  # pip install janome
        tokenizer = Tokenizer()
        stop = set()
        if args.ja_stopwords:
            stop = {w.strip() for w in Path(args.ja_stopwords).read_text(encoding="utf-8").splitlines()
                    if w.strip() and not w.startswith("#")}
        known = {ja for n in nodes for ja in n.ja}
        words_of = {i: ja_compounds(tokenizer, nodes[i].definition) - known - stop for i in range(defined)}
        rows = Counter(w for ws in words_of.values() for w in ws)
        text = "\n".join(spec_lines)
        lines_of = {w: text.count(w) for w in rows}
        keep = sorted(w for w in rows if rows[w] >= args.ja_min_rows or lines_of[w] >= args.ja_min_lines)
        ja_node = {}
        for w in keep:
            ja_node[w] = len(nodes)
            nodes.append(Node("J:" + w, JA_GROUP, ja=[w], label=w))
        for i, ws in words_of.items():
            for w in ws:
                if w in ja_node:
                    add_edge(edges, i, ja_node[w], USE_WEIGHT)
        ja_stats = {"ja_candidates": len(rows), "ja_kept": len(keep), "ja_stopped": len(stop)}

    index = Index(nodes)  # now with the used names

    # Co-occurrence over the specification, one line at a time.
    count = Counter()
    pair = Counter()
    lines_used = 0
    for line in spec_lines:
        hits = sorted(index.find(line))
        if not hits:
            continue
        lines_used += 1
        count.update(hits)
        if len(hits) <= 40:  # very long lines are lists, not context
            for a in range(len(hits)):
                for b in range(a + 1, len(hits)):
                    pair[(hits[a], hits[b])] += 1

    n = len(nodes)
    adj = np.zeros((n, n))
    for (a, b), w in edges.items():
        adj[a, b] = adj[b, a] = w
    deg = adj.sum(axis=1)
    inv = np.where(deg > 0, 1.0 / np.sqrt(np.maximum(deg, 1e-12)), 0.0)
    s = adj * inv[:, None] * inv[None, :]
    graph = np.eye(n) + s + 0.5 * (s @ s)

    ppmi = np.zeros((n, n))
    total = max(lines_used, 1)
    for (a, b), c in pair.items():
        if c < 2:
            continue
        value = math.log(c * total / (count[a] * count[b]))
        if value > 0:
            ppmi[a, b] = ppmi[b, a] = value

    def rownorm(m):
        norms = np.linalg.norm(m, axis=1, keepdims=True)
        return np.divide(m, norms, out=np.zeros_like(m), where=norms > 0)

    features = np.hstack([rownorm(graph), rownorm(ppmi)])
    centred = features - features.mean(axis=0)
    u, sv, _ = np.linalg.svd(centred, full_matrices=False)
    k = min(DIMS, len(sv))
    scores = u[:, :k] * sv[:k]
    share = (sv ** 2) / max((sv ** 2).sum(), 1e-12)

    isolated = int(sum(1 for i in range(n) if deg[i] == 0 and count[i] == 0))
    groups = Counter(node.group for node in nodes)
    return {
        "title": args.title,
        "axes": ["PC%d %.1f%%" % (i + 1, 100 * share[i]) for i in range(k)],
        "points": [
            {"label": node.label, "group": node.group, "id": node.key,
             "v": [round(float(x), 5) for x in scores[i]]}
            for i, node in enumerate(nodes)
        ],
        "edges": sorted([a, b] for (a, b) in edges),
        "meta": {
            "nodes": n,
            "groups": dict(groups),
            "edges": len(edges),
            "relations_dropped": dropped,
            "spec_lines_with_terms": lines_used,
            "cooccurring_pairs_used": int(np.count_nonzero(np.triu(ppmi))),
            "isolated_nodes": isolated,
            "variance_in_12_axes": round(float(share[:k].sum()), 4),
            **ja_stats,
        },
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--glossary", required=True)
    ap.add_argument("--relations", help="TSV: id, table, en, ja, parent_id, relation, ...")
    ap.add_argument("--spec-dir", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--title", default="Glossary")
    ap.add_argument("--with-icons", action="store_true", help="also take the icon rows (IC-)")
    ap.add_argument("--ja-words", action="store_true",
                    help="also take the Japanese compound nouns the definitions use (needs janome)")
    ap.add_argument("--ja-stopwords", help="text file, one word per line, of Japanese words to leave out")
    ap.add_argument("--ja-min-rows", type=int, default=2,
                    help="keep a Japanese word used by at least this many definitions (default 2)")
    ap.add_argument("--ja-min-lines", type=int, default=3,
                    help="or found at least this many times in the specification (default 3)")
    args = ap.parse_args()
    data = build(args)
    Path(args.out).write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    json.dump(data["meta"], sys.stdout, indent=1)
    print()


if __name__ == "__main__":
    main()
