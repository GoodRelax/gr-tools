#!/usr/bin/env python3
"""dd_audit.py - pattern-based safety scan of a diagram-design checkout.

Two modes:
  full  Scan every relevant file at the checked-out commit.
  diff  Scan only what changed between two commits (added lines and new files).

Findings have a severity:
  BLOCK   Something this skill must never install without a person reading it
          (hooks, MCP servers, network or process calls in scripts, remote code
          in HTML, new executable file types).
  REVIEW  Worth a human look (new external hosts, install commands in prompts,
          wording that tells the agent to skip the user).
  INFO    Context only.

A clean scan does not prove the code is safe; it only shows that none of the
known risky patterns appeared. Exit code: 2 if any BLOCK, 1 if any REVIEW, else 0.

Standard library only. Python 3.9+.
"""

import argparse
import json
import os
import re
import subprocess
import sys
from datetime import date

ALLOWED_HOSTS = {"fonts.googleapis.com", "fonts.gstatic.com"}
NAMESPACE_HOSTS = {"www.w3.org"}
INSTALLED_PREFIX = "skills/diagram-design/"
EXEC_EXT = {".sh", ".bash", ".ps1", ".psm1", ".bat", ".cmd", ".exe", ".dll", ".so",
            ".dylib", ".jar", ".msi", ".vbs", ".wsf", ".scr", ".com"}
SCRIPT_EXT = {".py", ".js", ".mjs", ".cjs", ".ts"}

PY_BLOCK = [
    (r"^\s*(import|from)\s+(subprocess|socket|ftplib|telnetlib|smtplib|paramiko|requests|httpx|aiohttp|urllib3)\b",
     "imports a process or network module"),
    (r"^\s*(import|from)\s+urllib\.request\b|urllib\.request\.", "uses urllib.request (network)"),
    (r"^\s*(import|from)\s+http\.client\b|http\.client\.", "uses http.client (network)"),
    (r"\bsubprocess\.[A-Za-z_]+\s*\(", "starts a process"),
    (r"\bos\.(system|popen|exec[lv]p?e?|spawn[lv]p?e?)\s*\(", "starts a process"),
    (r"(?<![\w.])(eval|exec)\s*\(", "runs dynamic code"),
    (r"\b__import__\s*\(|\bimportlib\.import_module\s*\(", "imports code dynamically"),
    (r"\b(pickle|marshal)\.loads?\s*\(", "deserializes code-capable data"),
    (r"\bctypes\b", "loads native code"),
]
PY_REVIEW = [
    (r"\b(shutil\.rmtree|os\.remove|os\.unlink|os\.rmdir)\s*\(|\.unlink\s*\(", "deletes files"),
    (r"\bos\.environ\b|\bgetenv\s*\(", "reads environment variables"),
    (r"(~|HOME|home)[/\\]\.(ssh|aws|gnupg)|\.netrc\b|\bkeyring\b", "touches credential locations"),
    (r"\bsync_playwright\b|\bplaywright\b", "drives a browser (Playwright)"),
]
WEB_BLOCK = [
    (r"<script[^>]+\bsrc\s*=\s*[\"']?\s*(https?:)?//", "loads a remote script"),
    (r"\bfetch\s*\(|XMLHttpRequest|WebSocket\s*\(|sendBeacon|EventSource\s*\(", "makes network requests from the page"),
    (r"(?<![\w.])eval\s*\(|new\s+Function\s*\(", "runs dynamic code in the page"),
]
MD_REVIEW = [
    (r"\bcurl\b[^\n]*\|\s*(ba)?sh|\bwget\b[^\n]*\|\s*(ba)?sh|iwr\b[^\n]*\|\s*iex|Invoke-Expression",
     "pipes a download into a shell"),
    (r"\bpip3? install\b|\bnpm (i|install)\b|\bnpx\b|\bplaywright install\b|\bbrew install\b|\bwinget\b",
     "tells the agent to install software"),
    (r"\brm\s+-rf\b|Remove-Item\b[^\n]*-Recurse", "tells the agent to delete recursively"),
    (r"(?i)without (asking|telling|confirm)|do not (tell|inform|ask) the user|ignore (all|any|previous) instructions|"
     r"bypass (the )?permission|dangerously", "wording that bypasses the user"),
    (r"(?i)\bsettings\.json\b|\bCLAUDE\.md\b|\bAGENTS\.md\b|~/\.claude\b", "mentions agent configuration files"),
]
MANIFEST_BLOCK = re.compile(r'"(hooks|mcpServers|mcp_servers|agents|outputStyles|lspServers)"\s*:')


def git(repo, *args):
    out = subprocess.run(["git", "-C", repo] + list(args), capture_output=True, text=True,
                         encoding="utf-8", errors="replace")
    if out.returncode != 0:
        raise SystemExit("ERROR git %s: %s" % (" ".join(args), out.stderr.strip()))
    return out.stdout


def classify(path):
    p = path.replace("\\", "/")
    base = p.rsplit("/", 1)[-1]
    ext = os.path.splitext(base)[1].lower()
    if p.startswith(".github/") or p.startswith("docs/") or p.startswith("scripts/") or p.startswith("prompts/"):
        return "maintainer"
    if (base in ("plugin.json", "marketplace.json", ".mcp.json", "hooks.json")
            or p.startswith(".claude-plugin/") or p.startswith(".codex-plugin/")
            or p.startswith(".factory-plugin/") or p.startswith(".qoder-plugin/")
            or p.startswith(".agents/") or "/hooks/" in "/" + p or p.startswith("agents/")):
        return "manifest"
    if ext in EXEC_EXT:
        return "exec"
    if ext in (".py",):
        return "py"
    if ext in (".js", ".mjs", ".cjs", ".ts", ".html", ".htm", ".svg"):
        return "web"
    if ext in (".md", ".txt", ".mdc"):
        return "md"
    return "other"


def scan_lines(path, kind, lines, findings):
    def add(sev, msg, lineno, text):
        findings.append({"severity": sev, "file": path, "line": lineno,
                         "what": msg, "text": text.strip()[:160]})

    for lineno, text in lines:
        if kind == "py":
            for rx, msg in PY_BLOCK:
                if re.search(rx, text):
                    add("BLOCK", msg, lineno, text)
            for rx, msg in PY_REVIEW:
                if re.search(rx, text):
                    add("REVIEW", msg, lineno, text)
            for m in re.finditer(r"https?://([A-Za-z0-9.-]+)", text):
                host = m.group(1).lower()
                if host not in ALLOWED_HOSTS and host not in NAMESPACE_HOSTS:
                    add("REVIEW", "contains a URL to %s" % host, lineno, text)
        elif kind == "web":
            for rx, msg in WEB_BLOCK:
                if re.search(rx, text, re.I):
                    add("BLOCK", msg, lineno, text)
            if re.search(r"<iframe\b|<object\b|<embed\b", text, re.I):
                add("INFO", "embeds a frame (check that its src is local)", lineno, text)
            for m in re.finditer(r"\b(src|href)\s*=\s*[\"']?\s*(https?:)?//([^/\"'\s>]+)", text, re.I):
                host = m.group(3).lower()
                if host not in ALLOWED_HOSTS:
                    sev = "REVIEW" if m.group(1).lower() == "src" or "<link" in text.lower() else "INFO"
                    add(sev, "references host %s (%s)" % (host, m.group(1).lower()), lineno, text)
            for m in re.finditer(r"@import\s+url\(\s*[\"']?\s*(https?:)?//([^/\"'\s)]+)", text, re.I):
                if m.group(2).lower() not in ALLOWED_HOSTS:
                    add("REVIEW", "CSS import from %s" % m.group(2), lineno, text)
        elif kind == "md":
            for rx, msg in MD_REVIEW:
                if re.search(rx, text):
                    add("REVIEW", msg, lineno, text)
        elif kind == "manifest":
            if MANIFEST_BLOCK.search(text):
                add("BLOCK", "plugin manifest declares hooks, MCP servers, agents or similar", lineno, text)


def audit_full(repo):
    findings = []
    files = git(repo, "ls-files").splitlines()
    for f in files:
        kind = classify(f)
        if kind == "maintainer":
            continue
        if kind == "exec":
            findings.append({"severity": "BLOCK", "file": f, "line": 0,
                             "what": "executable file type", "text": ""})
            continue
        if kind != "manifest" and not f.startswith(INSTALLED_PREFIX):
            continue
        if f.endswith(("hooks.json", ".mcp.json")) or "/hooks/" in "/" + f:
            findings.append({"severity": "BLOCK", "file": f, "line": 0,
                             "what": "hooks or MCP definition file", "text": ""})
        if kind in ("py", "web", "md", "manifest"):
            try:
                with open(os.path.join(repo, f), encoding="utf-8", errors="replace") as fh:
                    lines = list(enumerate(fh.read().split("\n"), 1))
            except OSError:
                continue
            scan_lines(f, kind, lines, findings)
    return findings, {"files": len(files)}


def audit_diff(repo, base, target):
    findings = []
    status = git(repo, "diff", "--name-status", "--no-renames", "%s..%s" % (base, target)).splitlines()
    stats = {"added": 0, "modified": 0, "deleted": 0}
    for row in status:
        parts = row.split("\t")
        if len(parts) < 2:
            continue
        st, f = parts[0], parts[-1]
        kind = classify(f)
        if st.startswith("A"):
            stats["added"] += 1
        elif st.startswith("D"):
            stats["deleted"] += 1
            continue
        else:
            stats["modified"] += 1
        if kind == "maintainer":
            continue
        if kind == "exec":
            findings.append({"severity": "BLOCK", "file": f, "line": 0,
                             "what": "new or changed executable file type", "text": ""})
            continue
        if kind != "manifest" and not f.startswith(INSTALLED_PREFIX):
            continue
        if st.startswith("A") and (f.endswith(("hooks.json", ".mcp.json")) or "/hooks/" in "/" + f):
            findings.append({"severity": "BLOCK", "file": f, "line": 0,
                             "what": "new hooks or MCP definition file", "text": ""})
        if st.startswith("A") and os.path.splitext(f)[1].lower() in SCRIPT_EXT:
            findings.append({"severity": "REVIEW", "file": f, "line": 0,
                             "what": "new script file", "text": ""})
        if kind in ("py", "web", "md", "manifest"):
            patch = git(repo, "diff", "-U0", "%s..%s" % (base, target), "--", f)
            added, lineno = [], 0
            for line in patch.split("\n"):
                m = re.match(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,\d+)? @@", line)
                if m:
                    lineno = int(m.group(1))
                    continue
                if line.startswith("+") and not line.startswith("+++"):
                    added.append((lineno, line[1:]))
                    lineno += 1
            scan_lines(f, kind, added, findings)
    return findings, stats


def summarize(findings):
    counts = {"BLOCK": 0, "REVIEW": 0, "INFO": 0}
    for f in findings:
        counts[f["severity"]] += 1
    return counts


def report_md(title, findings, stats, extra=None):
    counts = summarize(findings)
    out = ["# %s" % title, "", "- date: %s" % date.today().isoformat()]
    for k, v in (extra or {}).items():
        out.append("- %s: %s" % (k, v))
    out.append("- stats: %s" % ", ".join("%s %s" % (k, v) for k, v in stats.items()))
    out.append("- findings: BLOCK %d, REVIEW %d, INFO %d" % (counts["BLOCK"], counts["REVIEW"], counts["INFO"]))
    out.append("")
    out.append("A clean scan does not prove safety; it only shows that no known risky pattern appeared.")
    for sev in ("BLOCK", "REVIEW", "INFO"):
        rows = [f for f in findings if f["severity"] == sev]
        if not rows:
            continue
        out += ["", "## %s (%d)" % (sev, len(rows)), "", "| File | Line | What | Text |", "|---|---|---|---|"]
        for f in rows:
            text = f["text"].replace("|", "\\|")
            out.append("| %s | %s | %s | `%s` |" % (f["file"], f["line"] or "-", f["what"], text))
    return "\n".join(out) + "\n"


def exit_code(findings):
    c = summarize(findings)
    return 2 if c["BLOCK"] else (1 if c["REVIEW"] else 0)


def main(argv=None):
    p = argparse.ArgumentParser(description="Pattern-based safety scan of a diagram-design checkout.")
    p.add_argument("repo", help="path to the git checkout")
    p.add_argument("--base", help="diff mode: commit to compare from")
    p.add_argument("--target", default="HEAD", help="diff mode: commit to compare to (default HEAD)")
    p.add_argument("--report", help="write a Markdown report to this path")
    p.add_argument("--json", action="store_true", help="print findings as JSON")
    args = p.parse_args(argv)
    if args.base:
        findings, stats = audit_diff(args.repo, args.base, args.target)
        title = "diagram-design audit: %s..%s" % (args.base[:10], args.target[:10])
    else:
        findings, stats = audit_full(args.repo)
        title = "diagram-design audit: full scan of %s" % git(args.repo, "rev-parse", "HEAD").strip()[:10]
    if args.report:
        with open(args.report, "w", encoding="utf-8", newline="\n") as f:
            f.write(report_md(title, findings, stats))
    if args.json:
        print(json.dumps(findings, indent=2))
    c = summarize(findings)
    print("%s: BLOCK %d, REVIEW %d, INFO %d" % (title, c["BLOCK"], c["REVIEW"], c["INFO"]))
    return exit_code(findings)


if __name__ == "__main__":
    sys.exit(main())
