"""
Rebrand the project to INFINITY X AUTH.

Run from the project root:  python rebrand_to_infinityx.py

It also repairs identifiers that an older script broke
(for example "class alizaib auth", "from .alizaib_auth import alizaib auth").
Kept on purpose: the owner login (ALIZAIBXITER), the SQLite file name,
environment variable names, localStorage/cookie keys, repo and URL names.
"""

import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))

SKIP_DIRS = {".git", "__pycache__", ".freebuff", "storage", "node_modules", ".venv", "venv"}
TEXT_EXT = {".py", ".html", ".js", ".css", ".md", ".txt", ".bat", ".ps1", ".json",
            ".hpp", ".cpp", ".cs", ".java", ".yaml", ".yml", ".cfg", ".ini", ".procfile"}
SKIP_FILES = {"rebrand_to_infinityx.py"}

# (old, new) applied in this exact order.
RULES = [
    # --- file names of the logo and the SDK sources ---
    ("ALIZAIB.png", "INFINITYX.png"),
    ("alizaib_auth.py", "infinityx_auth.py"),
    ("alizaibAuth.js", "infinityxAuth.js"),
    ("alizaibAuth.hpp", "InfinityXAuth.hpp"),
    ("alizaibAuth.cs", "InfinityXAuth.cs"),
    ("alizaibAuth.java", "InfinityXAuth.java"),

    # --- broken identifiers: old brand with a lowercase " auth" ---
    ("ToxicAuth as AlizaibAuth", "InfinityXAuth"),
    ("alizaib authSDK", "InfinityXAuthSDK"),
    ("exports.alizaib auth", "exports.InfinityXAuth"),
    ("public class alizaib auth", "public class InfinityXAuth"),
    ("class alizaib auth", "class InfinityXAuth"),
    ("public alizaib auth(", "public InfinityXAuth("),
    ("new alizaib auth", "new InfinityXAuth"),
    ("import alizaib auth", "import InfinityXAuth"),
    ("alizaib auth auth", "InfinityXAuth auth"),
    (": alizaib auth", ": InfinityXAuth"),
    (" alizaib auth(", " InfinityXAuth("),
    (" alizaib auth;", " InfinityXAuth;"),
    (" alizaib auth)", " InfinityXAuth)"),
    (" alizaib auth,", " InfinityXAuth,"),
    (" alizaib auth\"", " InfinityXAuth\""),
    ("alizaib auth.cs", "InfinityXAuth.cs"),
    ("alizaib auth.hpp", "InfinityXAuth.hpp"),
    ("alizaib auth.java", "InfinityXAuth.java"),
    ("alizaib auth is", "Infinity X Auth is"),
    ("module name", "module name"),

    # --- module path ---
    ("sdk.python.toxic_auth", "sdk.python.infinityx_auth"),
    ("sdk.python.alizaib_auth", "sdk.python.infinityx_auth"),
    ("from .alizaib_auth import", "from .infinityx_auth import"),
    ("sdk/js/toxicAuth", "sdk/js/infinityxAuth"),
    ("ToxicAuth", "InfinityXAuth"),
    ("toxic_auth", "infinityx_auth"),
    ("toxicAuth", "infinityxAuth"),

    # --- class / namespace names ---
    ("AlizaibXiterAuthSDK", "InfinityXAuthSDK"),
    ("AlizaibXiterAuth", "InfinityXAuth"),
    ("AlizaibXiter", "InfinityX"),
    ("AlizaibAuth", "InfinityXAuth"),

    # --- display brand ---
    ("Alizaib Xiter Auth", "Infinity X Auth"),
    ("Alizaib Xiter", "Infinity X"),
    ("ALIZAIB AUTH", "INFINITY X AUTH"),
    ("Alizaib Auth", "Infinity X Auth"),
    ("alizaib auth", "Infinity X Auth"),
    ("ALIZAIB", "INFINITY X"),
    ("Alizaib", "Infinity X"),

    # --- sample user name and Discord contact ---
    ("e.g. alizaib9999", "e.g. infinityx9999"),
]

DUP_LINE = re.compile(r'^\s*(?:const\s+)?InfinityXAuth\s*=\s*InfinityXAuth;\s*$')


def target_files():
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            if name in SKIP_FILES:
                continue
            ext = os.path.splitext(name)[1].lower()
            if ext and ext not in TEXT_EXT:
                continue
            yield os.path.join(dirpath, name)


def main():
    changed = []
    for path in target_files():
        try:
            with open(path, "rb") as f:
                raw = f.read()
            text = raw.decode("utf-8")
        except (UnicodeDecodeError, OSError):
            continue

        original = text
        for old, new in RULES:
            if old == new:
                continue
            if old in text:
                text = text.replace(old, new)

        # Drop lines that became "InfinityXAuth = InfinityXAuth;" (old aliases).
        lines = text.splitlines(keepends=True)
        kept = [ln for ln in lines if not DUP_LINE.match(ln.rstrip("\r\n"))]
        if len(kept) != len(lines):
            text = "".join(kept)

        if text != original:
            with open(path, "wb") as f:
                f.write(text.encode("utf-8"))
            changed.append(os.path.relpath(path, ROOT))

    renamed = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            new_name = None
            if name == "ALIZAIB.png":
                new_name = "INFINITYX.png"
            elif name == "alizaib_auth.py":
                new_name = "infinityx_auth.py"
            elif name == "alizaibAuth.js":
                new_name = "infinityxAuth.js"
            elif name == "alizaibAuth.hpp":
                new_name = "InfinityXAuth.hpp"
            elif name == "alizaibAuth.cs":
                new_name = "InfinityXAuth.cs"
            elif name == "alizaibAuth.java":
                new_name = "InfinityXAuth.java"
            if new_name:
                src = os.path.join(dirpath, name)
                dst = os.path.join(dirpath, new_name)
                if os.path.exists(dst):
                    os.remove(src)
                else:
                    os.rename(src, dst)
                renamed.append(os.path.relpath(dst, ROOT))

    print(f"Edited {len(changed)} file(s):")
    for p in changed:
        print("  " + p)
    print(f"\nRenamed {len(renamed)} file(s):")
    for p in renamed:
        print("  " + p)

    print("\nRemaining 'alizaib' / 'Alizaib' mentions (kept on purpose or to review):")
    for path in target_files():
        try:
            with open(path, "r", encoding="utf-8", newline="") as f:
                for i, line in enumerate(f, 1):
                    if re.search(r"alizaib", line, re.I):
                        print(f"  {os.path.relpath(path, ROOT)}:{i}: {line.strip()[:150]}")
        except (UnicodeDecodeError, OSError):
            continue


if __name__ == "__main__":
    sys.exit(main())
