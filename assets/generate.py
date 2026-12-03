#!/usr/bin/env python3
"""Generates the profile's lo-fi SVG art: banner, terminal and project cards.

    python3 assets/generate.py

Everything is plain SVG + CSS/SMIL animation (no scripts), so GitHub renders it as an image.
Edit the data below and re-run.
"""
import base64
import html
import pathlib
import random

OUT = pathlib.Path(__file__).parent

# lo-fi palette (same as HueInvert)
NIGHT, CREAM, PINK, HOT = "#1A1230", "#FFF4E6", "#FF9CC2", "#FF7AC6"
PEACH, MINT, LILAC, DIM = "#FFB36B", "#9CFFB0", "#C4A7FF", "#B9AFCB"
MONO = "'JetBrains Mono','SF Mono','Cascadia Mono',Menlo,Consolas,monospace"
SANS = "'IBM Plex Sans',-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def stars(rng, n, w, h, max_r=1.6):
    out = []
    for i in range(n):
        x, y = rng.uniform(0, w), rng.uniform(0, h)
        r = 0.5 + rng.random() * max_r
        dur = 2.5 + rng.random() * 4
        delay = rng.random() * 5
        out.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{CREAM}" '
            f'style="animation: twinkle {dur:.1f}s ease-in-out {delay:.1f}s infinite"/>'
        )
    return "\n    ".join(out)


# ── banner ────────────────────────────────────────────────────────────────────────────────

def banner():
    W, H, HOR = 1200, 330, 238
    rng = random.Random(0xC0FFEE)
    sun_x, sun_y, sun_r = 975, HOR + 22, 118
    stripes, gap, y = [], 3.0, sun_y - sun_r * 0.42
    while y < sun_y:
        stripes.append(f'<rect x="{sun_x - sun_r}" y="{y:.1f}" width="{2 * sun_r}" height="{gap:.1f}" fill="#B04F7C"/>')
        y += 15
        gap += 2.0
    verticals = "\n    ".join(
        f'<line x1="{W / 2}" y1="{HOR}" x2="{W / 2 + i * 120}" y2="{H + 60}"/>' for i in range(-16, 17)
    )
    horizontals = "\n    ".join(
        f'<line x1="0" y1="{HOR}" x2="{W}" y2="{HOR}" style="animation-delay: {-i * 0.4:.1f}s"/>' for i in range(8)
    )
    scan = "".join(f'<rect y="{y}" width="{W}" height="1"/>' for y in range(0, H, 4))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Suhas Rahul Sachidanandan: ML engineer, computer vision, on-device and agentic AI">
  <style>
    @keyframes twinkle {{ 0%, 100% {{ opacity: .25 }} 50% {{ opacity: 1 }} }}
    @keyframes ride {{ 0% {{ transform: translateY(0); opacity: 0 }} 15% {{ opacity: .55 }} 100% {{ transform: translateY({H - HOR}px); opacity: .55 }} }}
    @keyframes blink {{ 0%, 49% {{ opacity: 1 }} 50%, 100% {{ opacity: 0 }} }}
    @keyframes rise {{ from {{ transform: translateY(8px); opacity: 0 }} to {{ transform: none; opacity: 1 }} }}
    .h line {{ animation: ride 3.2s cubic-bezier(.55, 0, 1, .45) infinite; }}
    .cursor {{ animation: blink 1.1s steps(1) infinite; }}
    .t1 {{ animation: rise .8s ease-out .1s both; }}
    .t2 {{ animation: rise .8s ease-out .35s both; }}
    .t3 {{ animation: rise .8s ease-out .6s both; }}
    .t4 {{ animation: rise .8s ease-out .85s both; }}
  </style>
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#150E29"/><stop offset=".4" stop-color="#2A1A4A"/>
      <stop offset=".75" stop-color="#5A2468"/><stop offset="1" stop-color="#B04F7C"/>
    </linearGradient>
    <linearGradient id="ground" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#2A1640"/><stop offset="1" stop-color="#0C0818"/>
    </linearGradient>
    <linearGradient id="sun" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#FFE29A"/><stop offset=".55" stop-color="#FF8A8A"/><stop offset="1" stop-color="#D9488F"/>
    </linearGradient>
    <radialGradient id="glow"><stop offset="0" stop-color="{HOT}" stop-opacity=".35"/><stop offset="1" stop-color="{HOT}" stop-opacity="0"/></radialGradient>
    <clipPath id="above"><rect width="{W}" height="{HOR}"/></clipPath>
    <clipPath id="below"><rect y="{HOR}" width="{W}" height="{H - HOR}"/></clipPath>
    <clipPath id="sunclip"><circle cx="{sun_x}" cy="{sun_y}" r="{sun_r}"/></clipPath>
  </defs>

  <rect width="{W}" height="{H}" fill="url(#sky)"/>
  <g>
    {stars(rng, 80, W, HOR * 0.85)}
  </g>
  <circle cx="{sun_x}" cy="{sun_y}" r="{sun_r * 1.9:.0f}" fill="url(#glow)"/>
  <g clip-path="url(#above)">
    <g clip-path="url(#sunclip)">
      <rect x="{sun_x - sun_r}" y="{sun_y - sun_r}" width="{2 * sun_r}" height="{2 * sun_r}" fill="url(#sun)"/>
      {"".join(stripes)}
    </g>
  </g>

  <rect y="{HOR}" width="{W}" height="{H - HOR}" fill="url(#ground)"/>
  <g clip-path="url(#below)" stroke="{HOT}" stroke-width="1" stroke-opacity=".38">
    {verticals}
  </g>
  <g class="h" clip-path="url(#below)" stroke="{HOT}" stroke-width="1">
    {horizontals}
  </g>
  <line x1="0" y1="{HOR}" x2="{W}" y2="{HOR}" stroke="{HOT}" stroke-opacity=".7"/>

  <g font-family="{MONO}">
    <text class="t1" x="64" y="78" font-size="17" fill="{MINT}">suhas@bay-area ~ $ whoami<tspan class="cursor" fill="{CREAM}">▍</tspan></text>
    <text class="t2" x="62" y="136" font-size="46" font-weight="700" fill="{CREAM}">Suhas Rahul Sachidanandan</text>
    <text class="t3" x="64" y="176" font-size="19" fill="{PINK}">ML engineer · computer vision · on-device &amp; agentic AI</text>
    <text class="t4" x="64" y="210" font-size="14" fill="{CREAM}" fill-opacity=".7">san francisco · gen ai/ml @ saayam for all · homelab tinkerer</text>
  </g>

  <g fill="#000" fill-opacity=".07">{scan}</g>
</svg>
'''


# ── terminal ──────────────────────────────────────────────────────────────────────────────

TERMINAL = [
    ("$ ", "cat now.txt", MINT),
    ("▸ ", "gen ai/ml developer @ saayam for all: the llm microservice behind its help platform", CREAM),
    ("▸ ", "shipping hueinvert 2.0: hue-preserving dark mode for macos & windows", CREAM),
    ("▸ ", "building an explainable, offline ai photo editor (flutter · glsl · tflite)", CREAM),
    ("▸ ", "running always-on ai agents on my proxmox homelab", CREAM),
    ("$ ", "ls achievements/", MINT),
    ("  ", "4_hackathon_builds/  2_papers_published/  12_projects/  3.9_ms_gpa.txt", PEACH),
]


def terminal():
    W, LINE, TOP = 880, 27, 62
    H = TOP + LINE * len(TERMINAL) + 34
    rows, t = [], 0.3
    for i, (prompt, text, color) in enumerate(TERMINAL):
        y = TOP + i * LINE
        dur = max(0.35, len(text) * 0.022) if prompt == "$ " else 0.35
        pc = MINT if prompt == "$ " else (HOT if prompt.strip() else color)
        rows.append(f'''  <clipPath id="c{i}"><rect x="28" y="{y - 18}" width="0" height="{LINE}">
      <animate attributeName="width" from="0" to="{W - 56}" begin="{t:.2f}s" dur="{dur:.2f}s" fill="freeze"/>
    </rect></clipPath>
  <text x="32" y="{y}" clip-path="url(#c{i})"><tspan fill="{pc}">{esc(prompt)}</tspan><tspan fill="{color}">{esc(text)}</tspan></text>''')
        t += dur + (0.45 if prompt == "$ " else 0.12)
    cy = TOP + len(TERMINAL) * LINE
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="cat now.txt: Gen AI/ML developer at Saayam For All; shipping HueInvert 2.0; building an explainable offline AI photo editor; running AI agents on a Proxmox homelab. 4 hackathon builds, 2 papers, 12 projects, 3.9 M.S. GPA.">
  <rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="14" fill="{NIGHT}" stroke="#FFFFFF" stroke-opacity=".12"/>
  <rect x=".5" y=".5" width="{W - 1}" height="34" rx="14" fill="#241A3D"/>
  <rect x=".5" y="20" width="{W - 1}" height="15" fill="#241A3D"/>
  <circle cx="22" cy="18" r="6" fill="#FF5F57"/><circle cx="42" cy="18" r="6" fill="#FEBC2E"/><circle cx="62" cy="18" r="6" fill="#28C840"/>
  <text x="{W / 2}" y="23" text-anchor="middle" font-family="{MONO}" font-size="12.5" fill="{DIM}">suhas@bay-area: ~</text>
  <g font-family="{MONO}" font-size="14.5">
{chr(10).join(rows)}
  <text x="32" y="{cy}" fill="{MINT}">$ <tspan fill="{CREAM}">▍<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1.1s" begin="{t:.2f}s" repeatCount="indefinite"/></tspan></text>
  </g>
</svg>
'''


# ── project cards ─────────────────────────────────────────────────────────────────────────

def wrap(text, width):
    lines, cur = [], ""
    for word in text.split():
        if len(cur) + len(word) + (1 if cur else 0) > width:
            lines.append(cur)
            cur = word
        else:
            cur = f"{cur} {word}" if cur else word
    if cur:
        lines.append(cur)
    return lines


CARDS = [
    dict(slug="hueinvert", title="HueInvert", accent=HOT, image="hueinvert-icon.png",
         chip="v2.0 · macOS + Windows",
         text="Hue-preserving dark mode for any single window. White turns black, red stays red, "
              "and photos & video keep their real colours.",
         tags=["Swift", "Metal", "Rust", "Direct3D 11", "WGC"]),
    dict(slug="hoardr", title="HOARDR", accent=PEACH, emoji="🛍️",
         chip="tokens& × AWS hackathon · Nov 2026",
         text="Free-stuff hunting agent with an audit trail. Judges every listing, drops the junk, "
              "and every keeper comes with a receipt.",
         tags=["Next.js", "TypeScript", "Vercel AI SDK", "SingleStore"]),
    dict(slug="photo-editor", title="Explainable AI Photo Editor", accent=MINT, emoji="📸",
         chip="in progress · on-device",
         text="Offline iOS & Android editor whose AI explains each photo and animates real sliders. "
              "Parameters, never pixels; under 25 MB.",
         tags=["Flutter", "GLSL", "PyTorch", "TFLite INT8"]),
    dict(slug="dealdesk", title="DealDesk Local", accent=LILAC, emoji="💼",
         chip="Dell × NVIDIA hackathon · Oct 2026",
         text="Private pricing agent for enterprise sales. Qwen3.6 served locally with vLLM on a "
              "Dell Pro Max GB10; nothing leaves the machine.",
         tags=["vLLM", "Qwen3.6", "OpenClaw", "FastAPI"]),
    dict(slug="a11y-agent", title="Accessibility Regression Agent", accent=PINK, emoji="♿",
         chip="Open Source AI Week · solo",
         text="Scans an app before and after a dependency update, isolates new accessibility "
              "failures, has Cline write the fix and files the issue.",
         tags=["Playwright", "axe-core", "Cline", "Composio"]),
    dict(slug="homelab", title="Self-Hosted AI Agents", accent="#7FE0D0", emoji="🏠",
         chip="running 24/7 · homelab",
         text="Hermes Agent and OpenClaw as always-on personal agents on my Proxmox homelab, "
              "next to Pi-hole, Jellyfin and Code Server.",
         tags=["Proxmox", "LXC", "Docker", "Ollama"]),
]


def card(c):
    W, H = 420, 200
    lines = wrap(c["text"], 52)[:3]
    if "image" in c:
        data = base64.b64encode((OUT / c["image"]).read_bytes()).decode()
        badge = f'<image x="22" y="20" width="46" height="46" href="data:image/png;base64,{data}"/>'
    else:
        badge = (f'<rect x="22" y="20" width="46" height="46" rx="12" fill="{c["accent"]}" fill-opacity=".16"/>'
                 f'<text x="45" y="52" text-anchor="middle" font-size="24">{c["emoji"]}</text>')
    tags, x = [], 22
    for tag in c["tags"]:
        w = len(tag) * 7.2 + 18
        tags.append(f'<rect x="{x:.0f}" y="160" width="{w:.0f}" height="22" rx="11" fill="{c["accent"]}" fill-opacity=".13"/>'
                    f'<text x="{x + w / 2:.0f}" y="175" text-anchor="middle">{esc(tag)}</text>')
        x += w + 6
    body = "".join(f'<tspan x="22" dy="{0 if i == 0 else 19}">{esc(l)}</tspan>' for i, l in enumerate(lines))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(c["title"])}: {esc(c["text"])}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#241A3D"/><stop offset="1" stop-color="{NIGHT}"/></linearGradient>
    <linearGradient id="edge" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c["accent"]}"/><stop offset="1" stop-color="{c["accent"]}" stop-opacity="0"/></linearGradient>
  </defs>
  <rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="16" fill="url(#bg)" stroke="#FFFFFF" stroke-opacity=".12"/>
  <rect x="16" y="0" width="{W - 32}" height="2" fill="url(#edge)"/>
  {badge}
  <text x="82" y="40" font-family="{MONO}" font-size="17" font-weight="700" fill="{CREAM}">{esc(c["title"])}</text>
  <text x="82" y="60" font-family="{MONO}" font-size="11.5" fill="{c["accent"]}">{esc(c["chip"])}</text>
  <text x="22" y="96" font-family="{SANS}" font-size="13.5" fill="{CREAM}" fill-opacity=".82">{body}</text>
  <g font-family="{MONO}" font-size="11" fill="{CREAM}">{"".join(tags)}</g>
</svg>
'''


if __name__ == "__main__":
    (OUT / "banner.svg").write_text(banner())
    (OUT / "terminal.svg").write_text(terminal())
    for c in CARDS:
        (OUT / f'card-{c["slug"]}.svg').write_text(card(c))
    print("wrote", sorted(p.name for p in OUT.glob("*.svg")))
