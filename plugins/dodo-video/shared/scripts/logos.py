#!/usr/bin/env python3
"""Download real brand logos as SVGs in their official brand colour (from the Simple Icons set).

Usage: logos.py OUT_DIR slug [slug ...]
  e.g. logos.py assets/img claude cursor githubcopilot supabase vercel framer rust kubernetes
Slugs are Simple Icons slugs (https://simpleicons.org). A slug that 404s is not in the set:
get that logo from the brand's own site (favicon.svg / icon.svg) or Wikimedia instead.

Multi-colour logos: Simple Icons is single-colour. For brands whose real logo has several
colours, the official multi-colour SVG is fetched instead (see MULTI below).
Black-on-brand marks (OpenAI, Notion, Vercel, Cursor, X, GitHub, MCP) are kept black.
"""
import json, os, sys, urllib.request

VER = "15.22.0"
MULTI = {"slack": "https://upload.wikimedia.org/wikipedia/commons/d/d5/Slack_icon_2019.svg"}
BLACK = {"openai", "notion", "vercel", "cursor", "x", "github", "githubcopilot", "modelcontextprotocol", "rust", "render", "railway"}

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(req, timeout=30).read().decode("utf-8")

def main(out, slugs):
    os.makedirs(out, exist_ok=True)
    data = json.loads(get(f"https://cdn.jsdelivr.net/npm/simple-icons@{VER}/data/simple-icons.json"))
    icons = data if isinstance(data, list) else data.get("icons", data)
    def slugify(t):
        return "".join(ch for ch in t.lower().replace("+", "plus").replace(".", "dot").replace("&", "and") if ch.isalnum())
    hexes = {(i.get("slug") or slugify(i["title"])): i["hex"] for i in icons}
    for s in slugs:
        try:
            if s in MULTI:
                svg = get(MULTI[s])
                if "viewBox" not in svg.split(">")[0]:
                    svg = svg.replace('<svg width="127" height="127"', '<svg viewBox="0 0 127 127" width="127" height="127"', 1)
            else:
                svg = get(f"https://cdn.jsdelivr.net/npm/simple-icons@{VER}/icons/{s}.svg")
                col = "000000" if s in BLACK else hexes.get(s, "0D0D0D")
                svg = svg.replace("<svg ", f'<svg fill="#{col}" ', 1)
            if "<script" in svg.lower(): raise ValueError("svg contains script")
            open(os.path.join(out, f"{s}.svg"), "w").write(svg); print(f"ok   {s}")
        except Exception as e:
            print(f"MISS {s}: {e}  -> get it from the brand's site instead")

if __name__ == "__main__":
    if len(sys.argv) < 3: sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2:])
