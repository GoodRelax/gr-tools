#!/usr/bin/env python3
"""ddmd.py - package diagram-design output into Markdown or a standalone SVG.

Subcommands:
  check     Check that an SVG is safe and portable when shown through <img>.
  svg-meta  Write the drawing spec into the SVG <metadata> (output mode a).
  embed     Insert or update a figure in a Markdown file (output modes b, c, d).
  extract   Read a figure back out of a Markdown file (SVG, spec, Mermaid).
  list      List the figures this tool embedded in a Markdown file.

Standard library only. Python 3.9+.
"""

import argparse
import base64
import os
import re
import sys
import xml.etree.ElementTree as ET

TAG = "diagram-design-md"
SPEC_HEADER = "spec: diagram-design-md/1"
ID_RE = re.compile(r"^fig-[a-z0-9]+(?:-[a-z0-9]+)*$")
META_ID = "diagram-design-md"


def marker(fig_id):
    """Mermaid comment line that tags the fence of a figure."""
    return "%% " + TAG + ":" + fig_id


class DdmdError(Exception):
    """A user-facing error; printed without a traceback."""


# ---------------------------------------------------------------- helpers


def read_text(path):
    with open(path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8-sig")
    newline = "\r\n" if "\r\n" in text else "\n"
    return text.replace("\r\n", "\n"), newline


def write_text(path, text, newline="\n"):
    if newline != "\n":
        text = text.replace("\n", newline)
    with open(path, "wb") as f:
        f.write(text.encode("utf-8"))


def check_id(fig_id):
    if not ID_RE.match(fig_id):
        raise DdmdError(
            "bad --id '%s': use kebab-case starting with 'fig-' (e.g. fig-arch)" % fig_id)


def load_spec(path, fig_id=None, mode=None):
    spec, _ = read_text(path)
    spec = spec.strip("\n")
    if not spec.strip():
        raise DdmdError("spec file is empty: %s" % path)
    if "--" in spec:
        raise DdmdError("spec contains '--' (not allowed inside an HTML comment); "
                        "write arrows as '->'")
    if "]]>" in spec:
        raise DdmdError("spec contains ']]>' (not allowed inside CDATA)")
    fields = spec_fields(spec)
    if not spec.startswith(SPEC_HEADER):
        raise DdmdError("spec must start with the line '%s'" % SPEC_HEADER)
    if fig_id is not None and fields.get("id") not in (None, fig_id):
        raise DdmdError("spec id '%s' does not match --id '%s'" % (fields.get("id"), fig_id))
    if mode is not None and fields.get("mode") not in (None, mode):
        raise DdmdError("spec mode '%s' does not match --mode '%s'" % (fields.get("mode"), mode))
    return spec


def spec_fields(spec):
    fields = {}
    for line in spec.split("\n"):
        m = re.match(r"^([a-z][a-z0-9_-]*):\s*(.*)$", line)
        if m and m.group(1) not in fields:
            fields[m.group(1)] = m.group(2).strip()
    return fields


def load_mermaid(path):
    text, _ = read_text(path)
    lines = text.strip("\n").split("\n")
    if lines and re.match(r"^\s*(`{3,}|~{3,})", lines[0]):
        lines = lines[1:]
        if lines and re.match(r"^\s*(`{3,}|~{3,})\s*$", lines[-1]):
            lines = lines[:-1]
    lines = [l for l in lines if not l.startswith(marker(""))]
    for l in lines:
        if re.match(r"^\s*(`{3,}|~{3,})", l):
            raise DdmdError("Mermaid must not contain code fences: %s" % path)
    if not any(l.strip() for l in lines):
        raise DdmdError("Mermaid file is empty: %s" % path)
    return lines


# ---------------------------------------------------------------- check


def svg_problems(data):
    """Return (errors, warnings) for SVG bytes."""
    errors, warnings = [], []
    try:
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError:
        return ["not UTF-8 text"], warnings
    try:
        root = ET.fromstring(data)
    except ET.ParseError as e:
        return ["not well-formed XML: %s" % e], warnings
    if not root.tag.endswith("svg"):
        errors.append("root element is <%s>, not <svg>" % root.tag)
    tags = [el.tag.split("}")[-1] for el in root.iter()]
    if "foreignObject" in tags:
        errors.append("uses <foreignObject> (text is lost in Word, PDF converters and some viewers)")
    if "script" in tags:
        errors.append("contains <script> (does not run inside <img>; remove it)")
    for el in root.iter():
        for name, value in el.attrib.items():
            local = name.split("}")[-1]
            if local.lower().startswith("on"):
                errors.append("event attribute '%s' on <%s>" % (local, el.tag.split("}")[-1]))
            if local == "href" and re.match(r"^\s*(https?:|//)", value):
                errors.append("external link '%s' (not loaded inside <img>)" % value)
    if re.search(r"@import", text):
        errors.append("CSS @import (web fonts are not loaded inside <img>; export with system fonts)")
    if re.search(r"url\(\s*['\"]?\s*(https?:|//)", text):
        errors.append("external url(...) reference (not loaded inside <img>)")
    if "text" not in tags:
        warnings.append("no <text> element (labels may be paths: not searchable)")
    if root.get("viewBox") is None:
        warnings.append("no viewBox on the root <svg> (may not scale)")
    return errors, warnings


def cmd_check(args):
    with open(args.svg, "rb") as f:
        data = f.read()
    errors, warnings = svg_problems(data)
    for w in warnings:
        print("WARN  %s" % w)
    for e in errors:
        print("ERROR %s" % e)
    print("%s: %d bytes, %d error(s), %d warning(s)"
          % (args.svg, len(data), len(errors), len(warnings)))
    return 1 if errors else 0


# ---------------------------------------------------------------- svg-meta


def cmd_svg_meta(args):
    with open(args.svg, "rb") as f:
        data = f.read()
    errors, _ = svg_problems(data)
    if errors:
        raise DdmdError("SVG fails check (run 'ddmd.py check'): %s" % errors[0])
    spec = load_spec(args.spec, mode="a")
    text = data.decode("utf-8-sig")
    meta_re = re.compile(r'\s*<metadata id="%s">.*?</metadata>' % META_ID, re.S)
    text = meta_re.sub("", text)
    m = re.search(r"<svg\b[^>]*>", text)
    if not m:
        raise DdmdError("no <svg> start tag found")
    block = '\n<metadata id="%s"><![CDATA[\n%s\n]]></metadata>' % (META_ID, spec)
    text = text[:m.end()] + block + text[m.end():]
    ET.fromstring(text.encode("utf-8"))
    write_text(args.output, text)
    print("wrote %s (spec in <metadata id=\"%s\">)" % (args.output, META_ID))
    return 0


# ---------------------------------------------------------------- markdown model


def find_figure(lines, fig_id):
    """Locate the body block and the tail of a figure.

    Returns (body, tail): each is (start, end) inclusive line indexes or None.
    """
    img_re = re.compile(r"^!\[[^\]]*\]\[%s\]\s*$" % re.escape(fig_id))
    mk = marker(fig_id)
    img_idx = next((i for i, l in enumerate(lines) if img_re.match(l)), None)
    marker_idx = next((i for i, l in enumerate(lines) if l.strip() == mk), None)

    parts = []
    if img_idx is not None:
        parts.append((img_idx, img_idx))
    if marker_idx is not None:
        fs = marker_idx - 1
        m = re.match(r"^(`{3,}|~{3,})mermaid\s*$", lines[fs]) if fs >= 0 else None
        if not m:
            raise DdmdError("marker for %s is not the first line of a mermaid fence" % fig_id)
        fence = m.group(1)
        fe = next((i for i in range(marker_idx + 1, len(lines))
                   if re.match(r"^%s%s*\s*$" % (re.escape(fence), re.escape(fence[0])), lines[i])),
                  None)
        if fe is None:
            raise DdmdError("unclosed mermaid fence for %s" % fig_id)
        start, end = fs, fe
        b = prev_nonblank(lines, fs)
        a = next_nonblank(lines, fe)
        if (b is not None and lines[b].strip() == '<div style="display:none">'
                and a is not None and lines[a].strip() == "</div>"):
            start, end = b, a
        parts.append((start, end))
    body = None
    if parts:
        parts.sort()
        start, end = parts[0][0], parts[-1][1]
        for (s1, e1), (s2, e2) in zip(parts, parts[1:]):
            if any(lines[i].strip() for i in range(e1 + 1, s2)):
                raise DdmdError("the image and the Mermaid of %s are not adjacent; "
                                "fix the file by hand" % fig_id)
        body = (start, end)

    tail = None
    head = "<!-- %s:%s" % (TAG, fig_id)
    t0 = next((i for i, l in enumerate(lines) if l.strip() == head), None)
    if t0 is not None:
        t1 = next((i for i in range(t0, len(lines)) if lines[i].strip() == "-->"), None)
        if t1 is None:
            raise DdmdError("unclosed spec comment for %s" % fig_id)
        end = t1
        if t1 + 1 < len(lines) and lines[t1 + 1].startswith("[%s]:" % fig_id):
            end = t1 + 1
        tail = (t0, end)
    else:
        d = next((i for i, l in enumerate(lines) if l.startswith("[%s]:" % fig_id)), None)
        if d is not None:
            tail = (d, d)
    return body, tail


def prev_nonblank(lines, i):
    i -= 1
    while i >= 0 and not lines[i].strip():
        i -= 1
    return i if i >= 0 else None


def next_nonblank(lines, i):
    i += 1
    while i < len(lines) and not lines[i].strip():
        i += 1
    return i if i < len(lines) else None


def first_tail_index(lines):
    head = "<!-- %s:" % TAG
    return next((i for i, l in enumerate(lines) if l.startswith(head)), None)


def body_block(fig_id, mode, mermaid_lines, alt):
    fence = ["```mermaid", marker(fig_id)] + mermaid_lines + ["```"]
    if mode == "b":
        return ["![%s][%s]" % (alt, fig_id)]
    if mode == "c":
        return ["![][%s]" % fig_id, "", '<div style="display:none">', ""] + fence + ["", "</div>"]
    return fence


def tail_block(fig_id, spec, svg_data):
    out = ["<!-- %s:%s" % (TAG, fig_id)] + spec.split("\n") + ["-->"]
    if svg_data is not None:
        out.append("[%s]: data:image/svg+xml;base64,%s"
                   % (fig_id, base64.b64encode(svg_data).decode("ascii")))
    return out


def splice(lines, start, end, block):
    """Replace lines[start:end+1] (end may be start-1 for a pure insert) with block,
    keeping exactly one blank line on each side."""
    before = lines[:start]
    after = lines[end + 1:]
    while before and not before[-1].strip():
        before.pop()
    while after and not after[0].strip():
        after.pop(0)
    out = before + ([""] if before else []) + block
    if after:
        out += [""] + after
    return out


# ---------------------------------------------------------------- embed


def cmd_embed(args):
    check_id(args.id)
    mode = args.mode
    spec = load_spec(args.spec, fig_id=args.id, mode=mode)

    svg_data = None
    if mode in ("b", "c"):
        if not args.svg:
            raise DdmdError("mode %s needs --svg" % mode)
        with open(args.svg, "rb") as f:
            svg_data = f.read()
        errors, warnings = svg_problems(svg_data)
        if errors:
            raise DdmdError("SVG fails check (run 'ddmd.py check'): %s" % errors[0])
        for w in warnings:
            print("WARN  %s" % w)
    elif args.svg:
        raise DdmdError("mode d embeds no SVG; drop --svg")

    mermaid = []
    if mode in ("c", "d"):
        if not args.mermaid:
            raise DdmdError("mode %s needs --mermaid" % mode)
        mermaid = load_mermaid(args.mermaid)
    elif args.mermaid:
        raise DdmdError("mode b embeds no Mermaid; drop --mermaid or use mode c")

    alt = (args.alt or "").strip()
    if mode == "b" and not alt:
        raise DdmdError("mode b needs --alt describing the figure (GitHub shows only that text)")
    if "]" in alt or "\n" in alt:
        raise DdmdError("--alt must be one line without ']'")

    if os.path.exists(args.md):
        text, newline = read_text(args.md)
    else:
        text, newline = "", "\n"
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()

    body, tail = find_figure(lines, args.id)
    new_body = body_block(args.id, mode, mermaid, alt)
    new_tail = tail_block(args.id, spec, svg_data)

    if body is not None:
        if args.after_line or args.after_heading:
            print("NOTE  %s exists; updated in place (position options ignored)" % args.id)
        body_span = body
        action = "updated"
    else:
        pos = insert_position(lines, args)
        body_span = (pos, pos - 1)
        action = "inserted"

    # Splice the lower span first so the indexes of the upper one stay valid.
    if tail is not None:
        edits = sorted([(body_span, new_body), (tail, new_tail)], key=lambda e: -e[0][0])
        for (s, e), block in edits:
            lines = splice(lines, s, e, block)
    else:
        lines = splice(lines, body_span[0], body_span[1], new_body)
        while lines and not lines[-1].strip():
            lines.pop()
        lines += [""] + new_tail
    write_text(args.md, "\n".join(lines) + "\n", newline)
    size = len(svg_data) if svg_data is not None else 0
    print("%s %s in %s (mode %s, svg %d bytes, mermaid %d lines)"
          % (action, args.id, args.md, mode, size, len(mermaid)))
    return 0


def insert_position(lines, args):
    if args.after_line is not None:
        n = args.after_line
        if n < 0 or n > len(lines):
            raise DdmdError("--after-line %d is outside the file (1..%d)" % (n, len(lines)))
        return n
    if args.after_heading:
        want = args.after_heading.strip()
        for i, l in enumerate(lines):
            m = re.match(r"^#{1,6}\s+(.*?)\s*#*\s*$", l)
            if m and m.group(1) == want:
                return i + 1
        raise DdmdError("heading not found: %s" % want)
    t = first_tail_index(lines)
    return t if t is not None else len(lines)


# ---------------------------------------------------------------- extract / list


def cmd_extract(args):
    check_id(args.id)
    text, _ = read_text(args.md)
    lines = text.split("\n")
    body, tail = find_figure(lines, args.id)
    if body is None and tail is None:
        raise DdmdError("%s not found in %s" % (args.id, args.md))
    os.makedirs(args.out_dir, exist_ok=True)
    written = []
    if tail is not None:
        seg = lines[tail[0]:tail[1] + 1]
        if seg[0].startswith("<!--"):
            close = seg.index("-->")
            spec = "\n".join(seg[1:close])
            p = os.path.join(args.out_dir, args.id + ".spec.txt")
            write_text(p, spec + "\n")
            written.append(p)
        for l in seg:
            m = re.match(r"^\[%s\]:\s*data:image/svg\+xml;base64,(\S+)\s*$" % re.escape(args.id), l)
            if m:
                p = os.path.join(args.out_dir, args.id + ".svg")
                with open(p, "wb") as f:
                    f.write(base64.b64decode(m.group(1)))
                written.append(p)
    if body is not None:
        seg = lines[body[0]:body[1] + 1]
        mk = marker(args.id)
        if mk in [l.strip() for l in seg]:
            k = [l.strip() for l in seg].index(mk)
            mm = []
            for l in seg[k + 1:]:
                if re.match(r"^(`{3,}|~{3,})\s*$", l):
                    break
                mm.append(l)
            p = os.path.join(args.out_dir, args.id + ".mmd")
            write_text(p, "\n".join(mm) + "\n")
            written.append(p)
    for p in written:
        print("wrote %s" % p)
    return 0


def cmd_list(args):
    text, _ = read_text(args.md)
    lines = text.split("\n")
    ids = []
    for l in lines:
        m = re.match(r"^<!-- %s:(fig-[a-z0-9-]+)\s*$" % TAG, l.strip())
        if m:
            ids.append(m.group(1))
    if not ids:
        print("no %s figures in %s" % (TAG, args.md))
        return 0
    for fig_id in ids:
        body, tail = find_figure(lines, fig_id)
        seg = lines[tail[0]:tail[1] + 1]
        close = seg.index("-->")
        f = spec_fields("\n".join(seg[1:close]))
        has_svg = any(l.startswith("[%s]: data:" % fig_id) for l in seg)
        has_mmd = body is not None and any(
            l.strip() == marker(fig_id) for l in lines[body[0]:body[1] + 1])
        print("%-20s mode=%s rev=%s svg=%s mermaid=%s line=%s type=%s"
              % (fig_id, f.get("mode", "?"), f.get("revision", "?"),
                 "yes" if has_svg else "no", "yes" if has_mmd else "no",
                 body[0] + 1 if body else "-", f.get("type", "?")))
    return 0


# ---------------------------------------------------------------- main


def main(argv=None):
    p = argparse.ArgumentParser(prog="ddmd.py", description=__doc__.split("\n")[0])
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("check", help="check an SVG for <img> use")
    s.add_argument("svg")
    s.set_defaults(func=cmd_check)

    s = sub.add_parser("svg-meta", help="write the spec into SVG <metadata> (mode a)")
    s.add_argument("svg")
    s.add_argument("--spec", required=True)
    s.add_argument("-o", "--output", required=True)
    s.set_defaults(func=cmd_svg_meta)

    s = sub.add_parser("embed", help="insert or update a figure in Markdown (modes b, c, d)")
    s.add_argument("md")
    s.add_argument("--id", required=True)
    s.add_argument("--mode", required=True, choices=["b", "c", "d"])
    s.add_argument("--svg")
    s.add_argument("--spec", required=True)
    s.add_argument("--mermaid")
    s.add_argument("--alt")
    g = s.add_mutually_exclusive_group()
    g.add_argument("--after-line", type=int)
    g.add_argument("--after-heading")
    s.set_defaults(func=cmd_embed)

    s = sub.add_parser("extract", help="read a figure back out of Markdown")
    s.add_argument("md")
    s.add_argument("--id", required=True)
    s.add_argument("--out-dir", required=True)
    s.set_defaults(func=cmd_extract)

    s = sub.add_parser("list", help="list embedded figures")
    s.add_argument("md")
    s.set_defaults(func=cmd_list)

    args = p.parse_args(argv)
    try:
        return args.func(args)
    except DdmdError as e:
        print("ERROR %s" % e, file=sys.stderr)
        return 2
    except OSError as e:
        print("ERROR %s" % e, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
