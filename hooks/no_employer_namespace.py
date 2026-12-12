#!/usr/bin/env python3
"""Fail if a file names a blocked package namespace, such as com.example in com.example.app.

The blocked namespaces are stored only as SHA-256 hashes, so this public repo never names
them. Matching ignores letter case. To block another namespace, add the output of:
    printf %s 'com.example' | shasum -a 256
"""

import hashlib
import re
import sys

BLOCKED = {
    "6e943b080ca5f84c714e4c5dc0acb103c6d842bd6968da3e5cd715157a271ba4",
}

# Every pair of dotted words, overlapping, so x.com.example.app also yields com.example.
PAIR = re.compile(r"\b(?=([a-z][a-z0-9_]*\.[a-z][a-z0-9_]*)\b)")


def main(paths: list[str]) -> int:
    found = False
    for path in paths:
        try:
            with open(path, encoding="utf-8", errors="ignore") as f:
                lines = f.read().lower().splitlines()
        except OSError:
            continue
        for number, line in enumerate(lines, 1):
            for match in PAIR.finditer(line):
                if hashlib.sha256(match.group(1).encode()).hexdigest() in BLOCKED:
                    print(f"{path}:{number}: blocked package namespace")
                    found = True
                    break
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
