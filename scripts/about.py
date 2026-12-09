"""Draws assets/about-datasheet.svg: the About me card.

Same dark and red theme as the banner, kept plain and professional. It says
what I do and what it achieved; the career pitch below covers where and when,
so the two never repeat. Rows fade in once when the page loads.
Run: python3 scripts/about.py assets
"""
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "assets"
RED, NIGHT, CHALK, MUTED, LINE = "#FF2D3D", "#06090F", "#F4F8F2", "#9AA3B2", "#1A202B"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"

# (label, headline, detail)
ROWS = [
    ("FOCUS", "Backend & full-stack development", "Java · Spring Boot · PostgreSQL · React"),
    ("RECENT WORK", "AI features shipped from API to UI", "Student housing platform, 1,200+ sign-ups"),
    ("IMPACT", "REST APIs for 9 small businesses", "Over half grew sales by about 30%"),
    ("LANGUAGES", "English and French", "Professional fluency in both"),
    ("BEYOND CODE", "Former semi-pro soccer player", "Former Canada Soccer referee"),
]

ALT = (
    "About me. Focus: backend and full-stack development with Java, Spring Boot, PostgreSQL and React. "
    "Recent work: AI features shipped from API to UI on a student housing platform with 1,200+ sign-ups. "
    "Impact: REST APIs for 9 small businesses; over half grew sales by about 30%. "
    "Languages: English and French. Beyond code: former semi-pro soccer player and Canada Soccer referee."
)

W = 1000
TOP, STEP = 108, 56
H = TOP + (len(ROWS) - 1) * STEP + 46


def esc(s):
    return s.replace("&", "&amp;")


def card():
    label_x, main_x, right_x = 48, 230, W - 44
    css = [
        f"text{{font-family:{SANS}}}.m{{font-family:{MONO};letter-spacing:.12em}}",
        "@keyframes in{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}",
        ".r{opacity:0;animation:in .5s ease-out forwards}",
        "@media (prefers-reduced-motion:reduce){.r{opacity:1;animation:none}}",
    ]
    out = [
        f'<rect width="{W}" height="{H}" rx="14" fill="{NIGHT}"/>',
        f'<rect x="22" y="30" width="3" height="{H - 60}" rx="1.5" fill="{RED}"/>',
        f'<text class="m" x="{label_x}" y="50" font-size="15" font-weight="700" fill="{CHALK}">AT A GLANCE</text>',
        f'<text class="m" x="{right_x}" y="50" text-anchor="end" font-size="15" fill="{MUTED}">OTTAWA, ON</text>',
        f'<line x1="{label_x}" y1="68" x2="{right_x}" y2="68" stroke="{LINE}" stroke-width="1.5"/>',
    ]
    for i, (label, main, detail) in enumerate(ROWS):
        y = TOP + i * STEP
        css.append(f".r{i}{{animation-delay:{0.15 + i * 0.12:.2f}s}}")
        row = [
            f'<text class="m" x="{label_x}" y="{y + 5}" font-size="14" font-weight="700" fill="{RED}">{label}</text>',
            f'<text x="{main_x}" y="{y + 7}" font-size="21" font-weight="600" fill="{CHALK}">{esc(main)}</text>',
            f'<text x="{right_x}" y="{y + 6}" text-anchor="end" font-size="16" fill="{MUTED}">{esc(detail)}</text>',
        ]
        if i < len(ROWS) - 1:
            row.append(f'<line x1="{label_x}" y1="{y + STEP / 2}" x2="{right_x}" y2="{y + STEP / 2}" stroke="{LINE}" stroke-width="1"/>')
        out.append(f'<g class="r r{i}">{"".join(row)}</g>')
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
        f'aria-label="{esc(ALT)}"><style>{"".join(css)}</style>{"".join(out)}</svg>'
    )


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "about-datasheet.svg"), "w") as f:
        f.write(card())
    print("wrote about-datasheet.svg")
