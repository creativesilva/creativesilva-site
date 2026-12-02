#!/usr/bin/env python3
"""Prove a builder change did not alter a single generated page.

Runs every page builder inside a throwaway sandbox, hashes every page it
writes, and compares that against a committed manifest. Nothing is ever
written into the real repo, so this is safe to run at any time.

    python3 tools/verify-builders.py --save      write/refresh the manifest
    python3 tools/verify-builders.py             check against the manifest

Exit codes: 0 all pages identical, 1 something changed, 2 a builder broke.

Why this exists: the 48 builders are being consolidated onto one engine. The
only acceptable outcome of that refactor is byte-identical output, so this is
the gate. Run it before and after every consolidation step.
"""
import argparse
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
MANIFEST = os.path.join(REPO, "tools", "golden-manifest.txt")

# Not page builders, so they are not part of the output gate:
#   class-critique       needs --title/--slug for a specific gallery
#   image-catalog        injects a block into build-resources.html
#   master-photographer-deck  builds a .pptx and needs the pptx package
#   module-docs          regenerates catalog data, not pages
SKIP = {
    "build-class-critique.py",
    "build-image-catalog.py",
    "build-master-photographer-deck.py",
    "build-module-docs.py",
}

# read-only repo paths the builders expect to find beside them
LINK = ["assets", "css", "js", "curriculum.html", "build-resources.html", "index.html"]
# output folders a builder may write into
MKDIR = ["curriculum", "curriculum/shared", "curriculum/mrc", "curriculum/photo1",
         "curriculum/photo2", "curriculum/da1a", "curriculum/da1b", "share"]


def build_sandbox(root):
    os.makedirs(os.path.join(root, "tools"))
    for name in os.listdir(os.path.join(REPO, "tools")):
        if name.endswith(".py"):
            shutil.copy2(os.path.join(REPO, "tools", name), os.path.join(root, "tools", name))
    # link the read-only paths FIRST: creating a real dir of the same name would
    # silently block the symlink and the builders would not find their assets
    for rel in LINK:
        src = os.path.join(REPO, rel)
        dst = os.path.join(root, rel)
        if os.path.exists(src) and not os.path.exists(dst):
            try:
                os.symlink(src, dst)
            except OSError:
                pass
    for rel in MKDIR:
        os.makedirs(os.path.join(root, rel), exist_ok=True)
    return root


def run_builders(root):
    """Run each page builder. Returns (ran, broken)."""
    ran, broken = [], []
    names = sorted(n for n in os.listdir(os.path.join(root, "tools"))
                   if n.startswith("build-") and n.endswith(".py") and n not in SKIP)
    for name in names:
        proc = subprocess.run([sys.executable, os.path.join("tools", name)],
                              cwd=root, capture_output=True, text=True)
        if proc.returncode == 0:
            ran.append(name)
        else:
            tail = (proc.stdout + proc.stderr).strip().splitlines()
            broken.append((name, tail[-1] if tail else "no output"))
    return ran, broken


def hash_pages(root):
    """sha256 of every generated html file, keyed by path relative to the sandbox."""
    out = {}
    for base in ("curriculum", "share"):
        top = os.path.join(root, base)
        for dirpath, _dirs, files in os.walk(top):
            if os.path.islink(dirpath):
                continue
            for fn in sorted(files):
                if not fn.endswith(".html"):
                    continue
                full = os.path.join(dirpath, fn)
                rel = os.path.relpath(full, root)
                with open(full, "rb") as fh:
                    out[rel] = hashlib.sha256(fh.read()).hexdigest()
    return out


def read_manifest():
    if not os.path.exists(MANIFEST):
        return None
    pairs = {}
    with open(MANIFEST, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            h, _, rel = line.partition("  ")
            pairs[rel] = h
    return pairs


def write_manifest(pages, ran, broken):
    with open(MANIFEST, "w", encoding="utf-8") as fh:
        fh.write("# Golden output manifest for the Canvas page builders.\n")
        fh.write("# sha256 of every page, generated in a sandbox by tools/verify-builders.py.\n")
        fh.write(f"# {len(ran)} builders, {len(pages)} pages. Refresh with --save only when a\n")
        fh.write("# page SHOULD change, never to paper over an unexpected diff.\n")
        if broken:
            fh.write(f"# builders that did not run: {', '.join(n for n, _ in broken)}\n")
        for rel in sorted(pages):
            fh.write(f"{pages[rel]}  {rel}\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--save", action="store_true", help="write the manifest instead of checking it")
    args = ap.parse_args()

    with tempfile.TemporaryDirectory(prefix="silva-verify-") as root:
        build_sandbox(root)
        ran, broken = run_builders(root)
        pages = hash_pages(root)

    print(f"builders run: {len(ran)}    pages generated: {len(pages)}")
    if broken:
        print(f"\n{len(broken)} builder(s) did not run:")
        for name, why in broken:
            print(f"  {name}: {why[:120]}")

    if args.save:
        write_manifest(pages, ran, broken)
        print(f"\nmanifest saved: {os.path.relpath(MANIFEST, REPO)}")
        return 2 if broken else 0

    old = read_manifest()
    if old is None:
        print("\nno manifest yet. Run with --save first.")
        return 2

    changed = sorted(r for r in pages if r in old and pages[r] != old[r])
    added = sorted(set(pages) - set(old))
    removed = sorted(set(old) - set(pages))

    if not (changed or added or removed):
        print(f"\nIDENTICAL: all {len(pages)} pages match the manifest.")
        return 2 if broken else 0

    print("")
    for rel in changed:
        print(f"  CHANGED  {rel}")
    for rel in added:
        print(f"  NEW      {rel}")
    for rel in removed:
        print(f"  MISSING  {rel}")
    print(f"\n{len(changed)} changed, {len(added)} new, {len(removed)} missing")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
