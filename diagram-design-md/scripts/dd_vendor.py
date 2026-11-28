#!/usr/bin/env python3
"""dd_vendor.py - install diagram-design-md, and install or update diagram-design safely.

diagram-design (https://github.com/cathrynlavery/diagram-design) is installed as a plain skill
copy, pinned to a reviewed commit, never as an auto-updating plugin:

  ~/.claude/vendor/diagram-design        git clone used for audits and diffs
  ~/.claude/skills/diagram-design        copy of skills/diagram-design at the pinned commit
  ~/.claude/skills/diagram-design-md     copy of this skill

Subcommands:
  install   Copy diagram-design-md into the skills folder (not when it runs as a plugin,
            or with --deps-only). If diagram-design is not
            installed yet, clone it, check out the commit in diagram-design.lock, run a
            full audit, and copy its skill folder unless the audit finds a BLOCK.
  sync      Bring a copy this tool installed up to the locked commit (the author's
            reviewed version). Never touches other copies; never downgrades.
  status    Show the installed, locked and upstream commits.
  check     Fetch upstream, audit what changed since the installed commit, and write a
            report. Never changes the installed copy (the weekly job runs this).
  apply     Update the installed copy to a commit after a person approved the report.

Standard library only (needs git on PATH). Python 3.9+.
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
from datetime import date, datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILL_SRC = HERE.parent
sys.path.insert(0, str(HERE))
import dd_audit  # noqa: E402

UPSTREAM = "https://github.com/cathrynlavery/diagram-design.git"
MARKER = ".ddmd-vendor.json"
COPY_ITEMS = ["SKILL.md", "README.md", "INSTALL.md", "diagram-design.lock", "scripts"]


class VendorError(Exception):
    pass


def paths(claude_dir):
    root = Path(claude_dir).expanduser() if claude_dir else Path.home() / ".claude"
    return {
        "root": root,
        "clone": root / "vendor" / "diagram-design",
        "reports": root / "vendor" / "diagram-design-reports",
        "dd_skill": root / "skills" / "diagram-design",
        "ddmd_skill": root / "skills" / "diagram-design-md",
        "plugins": root / "plugins" / "installed_plugins.json",
    }


def git(repo, *args, check=True):
    cmd = ["git"] + (["-C", str(repo)] if repo else []) + list(args)
    out = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if check and out.returncode != 0:
        raise VendorError("git %s failed: %s" % (" ".join(args), out.stderr.strip()))
    return out.stdout.strip()


def need_git():
    if not shutil.which("git"):
        raise VendorError("git is not on PATH; install git first")


def read_lock():
    lock = SKILL_SRC / "diagram-design.lock"
    with open(lock, encoding="utf-8") as f:
        data = json.load(f)
    if not data.get("commit") or len(data["commit"]) != 40:
        raise VendorError("diagram-design.lock has no full 40-character commit")
    return data


def read_marker(p):
    m = p["dd_skill"] / MARKER
    if m.exists():
        with open(m, encoding="utf-8") as f:
            return json.load(f)
    return None


def plugin_installed(p):
    f = p["plugins"]
    if not f.exists():
        return False
    try:
        text = f.read_text(encoding="utf-8")
    except OSError:
        return False
    return "diagram-design@" in text


def copy_tree(src, dst, ignore=None):
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst, ignore=ignore)


def ensure_clone(p):
    clone = p["clone"]
    if (clone / ".git").exists():
        git(clone, "fetch", "--quiet", "origin")
    else:
        clone.parent.mkdir(parents=True, exist_ok=True)
        print("cloning %s into %s" % (UPSTREAM, clone))
        git(None, "clone", "--quiet", UPSTREAM, str(clone))
    return clone


def checkout(clone, commit):
    git(clone, "checkout", "--quiet", "--detach", commit)
    head = git(clone, "rev-parse", "HEAD")
    if head != commit:
        raise VendorError("checkout landed on %s, expected %s" % (head, commit))
    return head


def install_dd_skill(p, commit, source):
    src = p["clone"] / "skills" / "diagram-design"
    if not (src / "SKILL.md").exists():
        raise VendorError("skills/diagram-design/SKILL.md missing at %s" % commit)
    copy_tree(src, p["dd_skill"], ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    marker = {"commit": commit, "installed": datetime.now(timezone.utc).isoformat(timespec="seconds"),
              "managed_by": "diagram-design-md/scripts/dd_vendor.py", "source": source}
    with open(p["dd_skill"] / MARKER, "w", encoding="utf-8", newline="\n") as f:
        json.dump(marker, f, indent=2)
        f.write("\n")


def write_report(p, name, text):
    p["reports"].mkdir(parents=True, exist_ok=True)
    path = p["reports"] / name
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return path


# ------------------------------------------------------------------ install


def cmd_install(args):
    p = paths(args.claude_dir)
    print("claude dir: %s" % p["root"])

    # 1. this skill (skipped when it runs as a plugin or with --deps-only)
    dst = p["ddmd_skill"]
    plugin_root = (p["root"] / "plugins").resolve()
    if args.deps_only:
        print("diagram-design-md: not copied (--deps-only)")
    elif plugin_root in SKILL_SRC.resolve().parents:
        print("diagram-design-md: runs as a plugin; not copied to the skills folder")
    elif SKILL_SRC.resolve() == dst.resolve():
        print("diagram-design-md: already running from the installed copy")
    else:
        dst.mkdir(parents=True, exist_ok=True)
        for item in COPY_ITEMS:
            s = SKILL_SRC / item
            if not s.exists():
                continue
            d = dst / item
            if s.is_dir():
                copy_tree(s, d, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            else:
                shutil.copy2(s, d)
        print("diagram-design-md: installed to %s" % dst)

    # 2. diagram-design
    if plugin_installed(p):
        print("diagram-design: installed as a plugin; left alone (updates follow the plugin, not this tool)")
        return 0
    marker = read_marker(p)
    if (p["dd_skill"] / "SKILL.md").exists() and marker is None:
        print("diagram-design: a copy not managed by this tool exists at %s; left alone" % p["dd_skill"])
        return 0
    if marker is not None and not args.reinstall:
        print("diagram-design: already installed at commit %s" % marker["commit"][:10])
        return 0

    need_git()
    lock = read_lock()
    clone = ensure_clone(p)
    commit = checkout(clone, lock["commit"])
    findings, stats = dd_audit.audit_full(str(clone))
    report = dd_audit.report_md("diagram-design install audit: full scan of %s" % commit[:10],
                                findings, stats, {"lock": "%s (version %s, reviewed %s)"
                                                  % (commit[:10], lock.get("version"), lock.get("reviewed"))})
    rpath = write_report(p, "%s-install-%s.md" % (date.today().isoformat(), commit[:10]), report)
    c = dd_audit.summarize(findings)
    print("audit: BLOCK %d, REVIEW %d, INFO %d (report: %s)" % (c["BLOCK"], c["REVIEW"], c["INFO"], rpath))
    if c["BLOCK"]:
        raise VendorError("audit found BLOCK items; diagram-design was NOT installed. Read the report.")
    install_dd_skill(p, commit, "lock")
    print("diagram-design: installed commit %s to %s" % (commit[:10], p["dd_skill"]))
    return 0


# ------------------------------------------------------------------ sync (follow the lock, never downgrade)


def has_commit(clone, commit):
    out = subprocess.run(["git", "-C", str(clone), "cat-file", "-e", commit + "^{commit}"],
                         capture_output=True)
    return out.returncode == 0


def is_ancestor(clone, a, b):
    out = subprocess.run(["git", "-C", str(clone), "merge-base", "--is-ancestor", a, b],
                         capture_output=True)
    return out.returncode == 0


def relation(clone, installed, lock):
    """How the installed commit relates to the locked one: same, behind, ahead or diverged."""
    if installed == lock:
        return "same"
    if is_ancestor(clone, installed, lock):
        return "behind"
    if is_ancestor(clone, lock, installed):
        return "ahead"
    return "diverged"


def cmd_sync(args):
    """Bring a diagram-design copy that this tool installed up to the locked commit.

    Never touches a plugin or a copy this tool did not install, and never moves an
    installed commit backwards (a newer, separately reviewed commit is kept).
    """
    p = paths(args.claude_dir)
    marker = read_marker(p)
    if marker is None:
        if plugin_installed(p) or (p["dd_skill"] / "SKILL.md").exists():
            print("diagram-design is not managed by this tool; left alone")
        else:
            print("diagram-design is not installed; run 'install'")
        return 0
    lock = read_lock()
    installed, target = marker["commit"], lock["commit"]
    if installed == target:
        print("diagram-design matches the lock: %s" % target[:10])
        return 0
    need_git()
    clone = p["clone"]
    if not (clone / ".git").exists():
        clone = ensure_clone(p)
    if not has_commit(clone, target) or not has_commit(clone, installed):
        git(clone, "fetch", "--quiet", "origin")
    rel = relation(clone, installed, target)
    if rel == "ahead":
        print("installed %s is newer than the lock %s; left alone (never downgrade)"
              % (installed[:10], target[:10]))
        return 0
    if rel == "diverged":
        print("installed %s and the lock %s are on different lines; left alone, check by hand"
              % (installed[:10], target[:10]))
        return 0
    if args.dry_run:
        print("update available: installed %s -> locked %s (version %s, reviewed %s)"
              % (installed[:10], target[:10], lock.get("version"), lock.get("reviewed")))
        return 10
    findings, stats = dd_audit.audit_diff(str(clone), installed, target)
    report = dd_audit.report_md("diagram-design sync audit: %s..%s" % (installed[:10], target[:10]),
                                findings, stats, {"lock": "%s (version %s, reviewed %s)"
                                                  % (target[:10], lock.get("version"), lock.get("reviewed"))})
    rpath = write_report(p, "%s-sync-%s.md" % (date.today().isoformat(), target[:10]), report)
    c = dd_audit.summarize(findings)
    print("audit: BLOCK %d, REVIEW %d, INFO %d (report: %s)" % (c["BLOCK"], c["REVIEW"], c["INFO"], rpath))
    if c["BLOCK"]:
        raise VendorError("BLOCK findings; not synced. Read the report.")
    checkout(clone, target)
    install_dd_skill(p, target, "sync")
    print("diagram-design: synced %s -> %s" % (installed[:10], target[:10]))
    return 0


# ------------------------------------------------------------------ status / check / apply


def cmd_status(args):
    p = paths(args.claude_dir)
    marker = read_marker(p)
    lock = read_lock()
    print("installed : %s" % (marker["commit"][:10] if marker else
                             ("plugin" if plugin_installed(p) else "not managed / not installed")))
    print("locked    : %s (version %s, reviewed %s)" % (lock["commit"][:10], lock.get("version"), lock.get("reviewed")))
    if (p["clone"] / ".git").exists():
        need_git()
        git(p["clone"], "fetch", "--quiet", "origin")
        print("upstream  : %s" % git(p["clone"], "rev-parse", "origin/HEAD")[:10])
    return 0


def cmd_check(args):
    p = paths(args.claude_dir)
    marker = read_marker(p)
    if marker is None:
        raise VendorError("diagram-design is not managed by this tool here; run install first")
    need_git()
    clone = ensure_clone(p)
    base = marker["commit"]
    target = git(clone, "rev-parse", "origin/HEAD")
    if base == target:
        print("up to date: %s" % base[:10])
        return 0
    count = git(clone, "rev-list", "--count", "%s..%s" % (base, target))
    findings, stats = dd_audit.audit_diff(str(clone), base, target)
    log = git(clone, "log", "--format=%h %ad %s", "--date=short", "%s..%s" % (base, target))
    report = dd_audit.report_md("diagram-design update check: %s..%s" % (base[:10], target[:10]),
                                findings, stats, {"commits": count, "installed": base,
                                                  "candidate": target})
    report += "\n## Commits\n\n```text\n%s\n```\n" % log
    report += ("\n## To apply after review\n\n```text\npython %s apply %s\n```\n"
               % (Path(__file__).resolve(), target))
    rpath = write_report(p, "%s-check-%s.md" % (date.today().isoformat(), target[:10]), report)
    c = dd_audit.summarize(findings)
    print("candidate %s (%s commits): BLOCK %d, REVIEW %d, INFO %d" % (target[:10], count, c["BLOCK"], c["REVIEW"], c["INFO"]))
    print("report: %s" % rpath)
    return dd_audit.exit_code(findings)


def cmd_apply(args):
    p = paths(args.claude_dir)
    marker = read_marker(p)
    if marker is None:
        raise VendorError("diagram-design is not managed by this tool here; run install first")
    need_git()
    clone = ensure_clone(p)
    target = git(clone, "rev-parse", args.commit)
    findings, _ = dd_audit.audit_diff(str(clone), marker["commit"], target)
    c = dd_audit.summarize(findings)
    if c["BLOCK"] and not args.accept_block:
        raise VendorError("BLOCK findings between %s and %s; not applied (pass --accept-block only "
                          "after a person read the report)" % (marker["commit"][:10], target[:10]))
    checkout(clone, target)
    install_dd_skill(p, target, "apply")
    print("diagram-design: updated %s -> %s" % (marker["commit"][:10], target[:10]))
    print("to share it, update diagram-design.lock in gr-tools to %s and commit" % target)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--claude-dir", help="Claude config folder (default ~/.claude)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("install")
    s.add_argument("--reinstall", action="store_true", help="reinstall diagram-design at the locked commit")
    s.add_argument("--deps-only", action="store_true",
                   help="install diagram-design only; do not copy this skill (for plugin installs)")
    s.set_defaults(func=cmd_install)
    s = sub.add_parser("sync", help="bring a copy this tool installed up to the lock (never downgrade)")
    s.add_argument("--dry-run", action="store_true", help="only report; exit 10 when an update is available")
    s.set_defaults(func=cmd_sync)
    sub.add_parser("status").set_defaults(func=cmd_status)
    sub.add_parser("check").set_defaults(func=cmd_check)
    s = sub.add_parser("apply")
    s.add_argument("commit")
    s.add_argument("--accept-block", action="store_true")
    s.set_defaults(func=cmd_apply)
    args = ap.parse_args(argv)
    try:
        return args.func(args)
    except VendorError as e:
        print("ERROR %s" % e, file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main())
