"""
Generates assets/header.svg: a terminal / neofetch-style profile card.

Usage:
  python make_header.py                              # monogram avatar
  python make_header.py my_photo.jpg                 # your photo as avatar
  python make_header.py my_photo.jpg --user yourgithubname

The photo is embedded inside the SVG (base64), because GitHub does not load
relative images from inside an SVG. Use a square-ish photo, ~500x500px.
"""
import argparse, base64, html, mimetypes, pathlib

ap = argparse.ArgumentParser()
ap.add_argument("photo", nargs="?", help="path to your avatar photo")
ap.add_argument("--user", default="dhatri", help="name shown in the prompt bar")
args = ap.parse_args()

# ---- content (edit freely) -------------------------------------------------
TITLE = "< Dhatri Mehta >"
INFO = [
    ("Role",  "Software Developer · Web & Mobile"),
    ("Host",  "Ahmedabad, India"),
    ("Work",  "Genovari · R&D"),
    ("Study", "MCA · LJ University"),
    ("Lang",  "TypeScript, JavaScript, Python, Kotlin"),
    ("Stack", "React Native, Expo, MERN"),
]
SECTION = "Projects"
PROJECTS = [
    ("Nestora",    "iOS · Android"),
    ("Trackova",   "iOS · Android"),
    ("QuickDials", "Web"),
    ("LeadGenX360", "Mobile"),
    ("StudyMusic", "Android"),
]
PILL = "dmehta.tech@gmail.com"
SWATCHES = ["#475569", "#64748b", "#8fa8c8", "#94a3b8", "#a5b4fc", "#cbd5e1", "#e2e8f0", "#f8fafc"]
# ---------------------------------------------------------------------------

e = html.escape
W, H = 1060, 457
LABEL, VALUE, MUTED, ACCENT = "#8fa8c8", "#f1f5f9", "#64748b", "#8fa8c8"

# avatar (rounded square inside the left card)
AX, AY, AS = 38, 62, 278
if args.photo:
    p = pathlib.Path(args.photo)
    mime = mimetypes.guess_type(p.name)[0] or "image/png"
    b64 = base64.b64encode(p.read_bytes()).decode()
    avatar = (f'<image href="data:{mime};base64,{b64}" x="{AX}" y="{AY}" width="{AS}" height="{AS}" '
              f'clip-path="url(#av)" preserveAspectRatio="xMidYMid slice"/>')
else:
    avatar = (f'<rect x="{AX}" y="{AY}" width="{AS}" height="{AS}" rx="14" fill="url(#avfill)"/>'
              f'<text x="{AX+AS/2}" y="{AY+AS/2+24}" text-anchor="middle" font-size="76" font-weight="700" '
              f'fill="#e2e8f0" letter-spacing="3" class="sans">DM</text>')

info = ""
for i, (k, v) in enumerate(INFO):
    y = 90 + i * 21
    info += (f'<text x="360" y="{y}" font-size="15"><tspan fill="{LABEL}">{e(k)}:</tspan>'
             f'<tspan fill="{VALUE}"> {e(v)}</tspan></text>\n    ')

rows = ""
for i, (name, val) in enumerate(PROJECTS):
    y = 246 + i * 22
    rows += (f'<text x="360" y="{y}" font-size="15" fill="{VALUE}">{e(name)}</text>'
             f'<text x="1023" y="{y}" font-size="15" text-anchor="end" fill="{VALUE}">{e(val)}</text>\n    ')

sw = ""
for i, c in enumerate(SWATCHES):
    sw += f'<rect x="{361 + i*26}" y="352" width="18" height="18" rx="3" fill="{c}"/>'

user = e(args.user)
seg3_w = 24 + 9 * max(len(args.user), 4) + 22

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Dhatri Mehta, Software Developer, Web and Mobile">
  <defs>
    <linearGradient id="avfill" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#334155"/><stop offset="1" stop-color="#1e293b"/>
    </linearGradient>
    <clipPath id="av"><rect x="{AX}" y="{AY}" width="{AS}" height="{AS}" rx="14"/></clipPath>
    <style>
      text {{ font-family: 'JetBrains Mono','Fira Code',Consolas,'SF Mono','DejaVu Sans Mono',Menlo,monospace; }}
      .sans {{ font-family: 'Segoe UI',-apple-system,Helvetica,Arial,sans-serif; }}
      .blink {{ animation: blink 1.1s steps(1) infinite; }}
      @keyframes blink {{ 50% {{ opacity: 0; }} }}
    </style>
  </defs>

  <rect width="{W}" height="{H}" rx="24" fill="#0b1220"/>
  <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="24" fill="none" stroke="#1e293b"/>

  <!-- left card: avatar -->
  <rect x="28" y="22" width="296" height="364" rx="18" fill="#1e293b" stroke="#94a3b8" stroke-opacity="0.75" stroke-width="2"/>
  {avatar}

  <!-- right card: info -->
  <rect x="341" y="22" width="702" height="364" rx="18" fill="#1e293b" stroke="#94a3b8" stroke-opacity="0.75" stroke-width="2"/>
  <text x="692" y="53" font-size="20" text-anchor="middle" fill="{VALUE}">{e(TITLE)}</text>
  <line x1="580" y1="65" x2="804" y2="65" stroke="{MUTED}" stroke-width="1.5" stroke-dasharray="4 3"/>

  {info}
  <line x1="360" y1="216" x2="620" y2="216" stroke="{MUTED}" stroke-width="1.5" stroke-dasharray="4 3"/>
  <line x1="764" y1="216" x2="1023" y2="216" stroke="{MUTED}" stroke-width="1.5" stroke-dasharray="4 3"/>
  <text x="692" y="221" font-size="15" text-anchor="middle" fill="{ACCENT}">{e(SECTION)}</text>
  {rows}
  {sw}

  <!-- prompt bar -->
  <polygon points="28,404 92,404 110,438 28,438" fill="#334155"/>
  <polygon points="80,404 170,404 188,438 98,438" fill="#64748b"/>
  <polygon points="158,404 {158+seg3_w+18},404 {158+seg3_w},438 176,438" fill="#8fa8c8"/>
  <text x="48" y="426" font-size="15" fill="#e2e8f0">gh</text>
  <text x="116" y="426" font-size="15" fill="#f1f5f9">~/</text>
  <text x="194" y="426" font-size="15" fill="#0b1220">{user}</text>
  <text class="blink" x="{158+seg3_w+34}" y="428" font-size="17" fill="#cbd5e1">_</text>

  <rect x="725" y="406" width="317" height="32" rx="16" fill="#e2e8f0"/>
  <text x="883.5" y="427" font-size="14" text-anchor="middle" fill="#0b1220">{e(PILL)}</text>
</svg>
'''
out = pathlib.Path(__file__).parent / "assets" / "header.svg"
out.parent.mkdir(exist_ok=True)
out.write_text(svg, encoding="utf-8")
print("wrote", out)
