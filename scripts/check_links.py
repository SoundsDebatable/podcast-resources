#!/usr/bin/env python3
"""Fail if any Markdown file links to a domain not in .github/allowed-domains.txt."""
import pathlib, re, sys
from urllib.parse import urlparse

root = pathlib.Path(__file__).resolve().parent.parent
allowed = [l.strip().lower() for l in (root / ".github/allowed-domains.txt").read_text().splitlines()
           if l.strip() and not l.startswith("#")]
url_re = re.compile(r"https?://[^\s)>\]\"']+")
bad = []
for md in sorted(root.glob("*.md")):
    text = re.sub(r"<!--.*?-->", "", md.read_text(encoding="utf-8"), flags=re.S)
    for n, line in enumerate(text.splitlines(), 1):
        for url in url_re.findall(line):
            host = (urlparse(url).hostname or "").lower()
            if not any(host == d or host.endswith("." + d) for d in allowed):
                bad.append(f"{md.name}:{n}: {url}")
if bad:
    print("Disallowed links (must be soundsdebatable.com or an affiliate domain):")
    print("\n".join(bad))
    sys.exit(1)
print("All links OK.")
