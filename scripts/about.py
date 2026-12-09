"""Draws the About me cards in the red circuit-board theme.

assets/about-datasheet.svg: About me as a chip datasheet, pins light up in turn.
Run: python3 scripts/about.py assets
"""
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "assets"
RED, NIGHT, CHALK, MUTED, LINE = "#FF2D3D", "#06090F", "#F4F8F2", "#8A93A3", "#1E2632"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"

ROWS = [
    ("NOW", "Full-stack developer", "Next Room", "Spring Boot · AI features · React / Next.js"),
    ("NEXT", "Software Engineer", "Statistics Canada", "Starts January 2027"),
    ("SIDE", "GN&C software", "uORover", "uOttawa's Mars rover team"),
    ("BASE", "Software Engineering", "uOttawa", "Co-op · English and French"),
    ("OFF-FIELD", "Former semi-pro soccer player", "", "Ex Canada Soccer referee"),
]

ALT = (
    "About me. Now: full-stack developer at Next Room. Next: Software Engineer at Statistics Canada, "
    "January 2027. Side: GN&C software for uORover. Base: Software Engineering at uOttawa, English and French. "
    "Off-field: former semi-pro soccer player. Seeking: a Summer 2027 software internship."
)


def esc(s):
    return s.replace("&", "&amp;")


def datasheet():
    W, H = 1200, 440
    top, step = 96, 58
    T = 7.5
    n = len(ROWS)
    css = [
        f"text{{font-family:{SANS}}}.m{{font-family:{MONO};letter-spacing:.12em}}",
        f".a{{animation-duration:{T}s;animation-iteration-count:infinite;animation-timing-function:ease-out}}",
        "@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:.15}}.bk{animation:blink 1.1s steps(1) infinite}",
    ]
    out = [f'<rect width="{W}" height="{H}" rx="14" fill="{NIGHT}"/>']
    # dotted board
    out.append(
        '<defs><pattern id="d" width="20" height="20" patternUnits="userSpaceOnUse">'
        '<circle cx="10" cy="10" r="1" fill="#141821"/></pattern></defs>'
        f'<rect width="{W}" height="{H}" rx="14" fill="url(#d)"/>'
    )
    out.append(
        f'<text class="m" x="48" y="52" font-size="13" font-weight="700" fill="{CHALK}">DATASHEET</text>'
        f'<text class="m" x="168" y="52" font-size="13" fill="{MUTED}">U1 · ILIASS EL GUAARI · REV 12.2026</text>'
        f'<text class="m" x="{W - 48}" y="52" text-anchor="end" font-size="13" fill="{MUTED}">PINOUT</text>'
        f'<line x1="48" y1="68" x2="{W - 48}" y2="68" stroke="{LINE}" stroke-width="1.5"/>'
    )
    # vertical bus the pulse runs down
    bus_x = 86
    ys = [top + i * step for i in range(n)]
    out.append(f'<line x1="{bus_x}" y1="{ys[0] - 14}" x2="{bus_x}" y2="{ys[-1] + step + 14}" stroke="{LINE}" stroke-width="2"/>')
    css.append(
        f"@keyframes pulse{{0%{{transform:translateY(0);opacity:0}}5%{{opacity:1}}70%{{transform:translateY({(n) * step}px);opacity:1}}75%,100%{{opacity:0;transform:translateY({(n) * step}px)}}}}"
        f".pl{{animation-name:pulse;animation-timing-function:linear}}"
    )
    out.append(f'<circle class="a pl" cx="{bus_x}" cy="{ys[0] - 14}" r="4" fill="{RED}"/>')
    for i, (pin, role, org, detail) in enumerate(ROWS):
        y = ys[i]
        t = (0.05 + 0.65 * (i + 0.25) / n) * 100
        css.append(
            f"@keyframes l{i}{{0%,{t - 0.5:.1f}%{{fill:#2A1014}}{t:.1f}%,92%{{fill:{RED}}}100%{{fill:#2A1014}}}}.l{i}{{animation-name:l{i}}}"
        )
        out.append(f'<line x1="{bus_x}" y1="{y}" x2="{bus_x + 34}" y2="{y}" stroke="{LINE}" stroke-width="2"/>')
        out.append(f'<rect class="a l{i}" x="{bus_x + 34}" y="{y - 9}" width="18" height="18" rx="2" fill="#2A1014"/>')
        out.append(f'<text class="m" x="{bus_x + 66}" y="{y + 5}" font-size="12" fill="{MUTED}">{i + 1:02d}</text>')
        out.append(f'<text class="m" x="{bus_x + 104}" y="{y + 5}" font-size="13" font-weight="700" fill="{RED}">{pin}</text>')
        out.append(
            f'<text x="{bus_x + 240}" y="{y + 6}" font-size="20" fill="{CHALK}">'
            + (f'{esc(role)} <tspan fill="{MUTED}">·</tspan> <tspan font-weight="700">{esc(org)}</tspan></text>' if org else f'{esc(role)}</text>')
        )
        out.append(f'<text x="{W - 48}" y="{y + 5}" text-anchor="end" font-size="14" fill="{MUTED}">{esc(detail)}</text>')
        out.append(f'<line x1="{bus_x + 66}" y1="{y + step / 2}" x2="{W - 48}" y2="{y + step / 2}" stroke="#11151D" stroke-width="1"/>')
    # seeking row, highlighted
    y = ys[-1] + step
    css.append(
        f"@keyframes ls{{0%,70%{{opacity:.35}}72%,92%{{opacity:1}}100%{{opacity:.35}}}}.ls{{animation-name:ls}}"
    )
    out.append(f'<line x1="{bus_x}" y1="{y}" x2="{bus_x + 34}" y2="{y}" stroke="{LINE}" stroke-width="2"/>')
    out.append(f'<rect x="{bus_x + 34}" y="{y - 9}" width="18" height="18" rx="2" fill="{RED}"/>')
    out.append(f'<rect class="a ls" x="{bus_x + 26}" y="{y - 17}" width="34" height="34" rx="5" fill="none" stroke="{RED}" stroke-width="1.5"/>')
    out.append(f'<text class="m" x="{bus_x + 66}" y="{y + 5}" font-size="12" fill="{MUTED}">{n + 1:02d}</text>')
    out.append(f'<text class="m" x="{bus_x + 104}" y="{y + 5}" font-size="13" font-weight="700" fill="{RED}">SEEKING</text>')
    out.append(f'<text x="{bus_x + 240}" y="{y + 6}" font-size="20" font-weight="700" fill="{CHALK}">Summer 2027 software internship</text>')
    out.append(
        f'<circle class="bk" cx="{W - 176}" cy="{y}" r="5" fill="{RED}"/>'
        f'<text class="m" x="{W - 48}" y="{y + 5}" text-anchor="end" font-size="13" font-weight="700" fill="{RED}">STATUS: OPEN</text>'
    )
    return svg(W, H, css, out)


def terminal():
    W = 1200
    lines = [
        ("$ ", "whoami", None),
        ("", "Iliass El Guaari · Software Engineering @ uOttawa", MUTED),
        ("$ ", "cat now.txt", None),
        ("", "Full-stack dev @ Next Room  →  Software Engineer @ Statistics Canada (Jan 2027)", MUTED),
        ("$ ", "cat side.txt", None),
        ("", "Mars rover navigation @ uORover · ex semi-pro soccer · English / French", MUTED),
        ("$ ", "./hire-me --summer-2027", None),
        ("", "✔ Open to a Summer 2027 software internship", RED),
    ]
    top, step = 98, 34
    H = top + len(lines) * step + 34
    css = [f"text{{font-family:{MONO}}}", "@keyframes sh{to{opacity:1}}", "@keyframes cur{0%,49%{opacity:1}50%,100%{opacity:0}}.cur{animation:cur 1s steps(1) infinite}"]
    out = [
        f'<rect width="{W}" height="{H}" rx="14" fill="{NIGHT}" stroke="{LINE}" stroke-width="2"/>',
        f'<path d="M1,48 H{W - 1}" stroke="{LINE}" stroke-width="1.5"/>',
        f'<circle cx="30" cy="25" r="7" fill="{RED}"/><circle cx="54" cy="25" r="7" fill="#3A4250"/><circle cx="78" cy="25" r="7" fill="#3A4250"/>',
        f'<text x="{W / 2}" y="30" text-anchor="middle" font-size="13" fill="{MUTED}">iliass@uottawa: ~</text>',
    ]
    t = 0.3
    cps = 0.035  # seconds per typed character
    for i, (prompt, text, color) in enumerate(lines):
        y = top + i * step
        typed = color is None
        width = 11.4 * (len(prompt) + len(text)) + 4
        dur = len(text) * cps if typed else 0.01
        steps = max(len(text), 1) if typed else 1
        fill = color or CHALK
        weight = ' font-weight="700"' if color == RED else ""
        body = (f'<tspan fill="{RED}">{prompt}</tspan>' if prompt else "") + esc(text)
        if typed:  # typed out character by character behind a growing clip
            css.append(
                f"@keyframes w{i}{{from{{width:0}}to{{width:{width:.0f}px}}}}"
                f".w{i}{{animation:w{i} {dur:.2f}s steps({steps}) {t:.2f}s forwards}}"
            )
            out.append(f'<clipPath id="c{i}"><rect class="w{i}" x="40" y="{y - 22}" width="0" height="32"/></clipPath>')
            out.append(f'<text clip-path="url(#c{i})" x="40" y="{y}" font-size="19" fill="{fill}">{body}</text>')
        else:  # program output appears at once
            css.append(f".o{i}{{opacity:0;animation:sh .01s {t:.2f}s forwards}}")
            out.append(f'<text class="o{i}" x="40" y="{y}" font-size="19"{weight} fill="{fill}">{body}</text>')
        t += dur + (0.45 if typed else 0.35)
    y = top + len(lines) * step
    css.append(f".lastp{{opacity:0;animation:sh .01s {t:.2f}s forwards}}")
    out.append(
        f'<g class="lastp"><text x="40" y="{y}" font-size="19" fill="{RED}">$ </text>'
        f'<rect class="cur" x="64" y="{y - 17}" width="11" height="21" fill="{CHALK}"/></g>'
    )
    return svg(W, H, css, out)


def svg(W, H, css, out):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(ALT)}">'
        f"<style>{''.join(css)}</style>{''.join(out)}</svg>"
    )


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, fn in (("about-datasheet.svg", datasheet),):
        with open(os.path.join(OUT, name), "w") as f:
            f.write(fn())
        print("wrote", name)
