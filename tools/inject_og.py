#!/usr/bin/env python3
"""Insert Open Graph / Twitter Card tags into a Godot web export's index.html
and copy web/og-image.jpg next to it. Safe to re-run. Usage:

  python3 tools/inject_og.py build/web/index.html https://example.com/dragonwarrior-ai
"""
from __future__ import annotations
import re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OG = ROOT / "web" / "og-image.jpg"
TITLE = "Dragon Warrior II : Betrayal"
DESC = "Branded a traitor. Ten abominations. One name to reclaim. A gothic side-scrolling shooter of flesh and bone."
ALT = "Dragon Warrior II : Betrayal — a long-haired knight riding an armoured blue dragon"

START = "<!-- dw2-og -->"
END = "<!-- /dw2-og -->"


def inject(html_path: Path, base: str) -> None:
    base = base.rstrip("/")
    image = f"{base}/og-image.jpg"
    block = f"""{START}
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESC}">
<meta property="og:type" content="website">
<meta property="og:url" content="{base}/">
<meta property="og:image" content="{image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{ALT}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{TITLE}">
<meta name="twitter:description" content="{DESC}">
<meta name="twitter:image" content="{image}">
{END}
"""
    html = html_path.read_text(encoding="utf-8")
    html = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", html, flags=re.S)
    if "<title>" in html:
        html = html.replace("<title>", block + "<title>", 1)
    elif "</head>" in html:
        html = html.replace("</head>", block + "</head>", 1)
    else:
        raise SystemExit(f"could not find <title> or </head> in {html_path}")
    html_path.write_text(html, encoding="utf-8")
    dest = html_path.parent / "og-image.jpg"
    shutil.copyfile(OG, dest)
    print(f"og tags -> {html_path}  (url={base}/)")
    print(f"og image -> {dest}  ({dest.stat().st_size} bytes)")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: inject_og.py path/to/index.html https://absolute-base-url")
    inject(Path(sys.argv[1]), sys.argv[2])
