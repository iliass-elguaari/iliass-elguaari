"""Draws assets/pitch.svg: my career so far as one passing move on a pitch.

Each stop is a player; the ball is passed from one to the next and the last
pass goes into the goal, which is the internship I am looking for.
Run: python3 scripts/pitch.py assets
"""
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "assets"

RED = "#FF2D3D"
NIGHT = "#06090F"
CHALK = "#F4F8F2"
MUTED = "#8A93A3"
LINE = "#1E2632"

W, H = 1200, 500
X0, Y0, X1, Y1 = 50, 78, 1150, 430  # pitch
CY = (Y0 + Y1) / 2

# (x, y, kit number, club, role, when)
STOPS = [
    (150, 300, 1, "uOttawa", "Software Engineering (Co-op)", "SEP 2025"),
    (340, 195, 2, "Freelance, France", "APIs for 9 small businesses", "JAN 2026"),
    (535, 305, 3, "uORover", "Mars rover navigation software", "SEP 2026"),
    (735, 190, 4, "Next Room", "Full-stack developer", "NOV 2026"),
    (930, 300, 5, "Statistics Canada", "Software Engineer", "JAN 2027"),
]
GOAL = (X1 - 6, CY)

T = 12  # seconds per loop
START, PASS, HOLD = 0.06, 0.075, 0.06  # fractions of the loop


def schedule():
    """Arrival time at each stop and at the goal, as fractions of the loop."""
    times = [START]
    t = START
    for _ in range(len(STOPS)):  # 4 passes + 1 shot
        t += HOLD + PASS
        times.append(t)
    return times


def svg():
    times = schedule()
    pts = [(x, y) for x, y, *_ in STOPS] + [GOAL]
    goal_t = times[-1]
    end = 0.94  # everything resets after this

    css = [
        f".a{{animation-duration:{T}s;animation-iteration-count:infinite;animation-timing-function:linear}}",
        "text{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif}",
        ".m{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.14em}",
    ]
    body = []

    # passes: each line draws itself while the ball travels it
    for i in range(len(pts) - 1):
        (ax, ay), (bx, by) = pts[i], pts[i + 1]
        s = times[i] + HOLD
        e = times[i + 1]
        p = lambda f: f"{f * 100:.2f}%"
        css.append(
            f"@keyframes p{i}{{0%,{p(s)}{{stroke-dashoffset:1}}{p(e)},{p(end)}{{stroke-dashoffset:0}}"
            f"{p(end + 0.03)},100%{{stroke-dashoffset:1}}}}"
        )
        css.append(f".p{i}{{animation-name:p{i}}}")
        body.append(
            f'<line class="a p{i}" x1="{ax}" y1="{ay}" x2="{bx}" y2="{by}" pathLength="1" '
            f'stroke="{RED}" stroke-width="2.2" stroke-dasharray="1" stroke-dashoffset="1" '
            f'stroke-linecap="round" opacity=".85"/>'
        )

    # players
    for i, (x, y, n, club, role, when) in enumerate(STOPS):
        t = times[i]
        p = lambda f: f"{f * 100:.2f}%"
        css.append(
            f"@keyframes n{i}{{0%,{p(max(t - 0.01, 0))}{{fill:#11161F;stroke:#3A4250}}"
            f"{p(t)},{p(end)}{{fill:{RED};stroke:{RED}}}{p(end + 0.03)},100%{{fill:#11161F;stroke:#3A4250}}}}"
        )
        css.append(
            f"@keyframes h{i}{{0%,{p(max(t - 0.01, 0))}{{opacity:0;transform:scale(.6)}}"
            f"{p(t)}{{opacity:.9;transform:scale(1)}}{p(t + 0.06)},100%{{opacity:0;transform:scale(2.2)}}}}"
        )
        css.append(f".n{i}{{animation-name:n{i}}}.h{i}{{animation-name:h{i};transform-origin:{x}px {y}px}}")
        body.append(f'<circle class="a h{i}" cx="{x}" cy="{y}" r="24" fill="none" stroke="{RED}" stroke-width="2" opacity="0"/>')
        body.append(f'<circle class="a n{i}" cx="{x}" cy="{y}" r="20" fill="#11161F" stroke="#3A4250" stroke-width="2"/>')
        body.append(
            f'<text x="{x}" y="{y + 5.5}" text-anchor="middle" font-size="16" font-weight="700" fill="{CHALK}">{n}</text>'
        )
        high = y < CY  # labels go above the high players so passes never cross them
        ly = y - 76 if high else y + 48
        body.append(f'<text class="m" x="{x}" y="{ly if high else ly + 39}" text-anchor="middle" font-size="11" fill="{RED}">{when}</text>')
        ly = ly + 19 if high else ly
        body.append(f'<text x="{x}" y="{ly}" text-anchor="middle" font-size="18" font-weight="700" fill="{CHALK}">{club}</text>')
        body.append(f'<text x="{x}" y="{ly + 20}" text-anchor="middle" font-size="13.5" fill="{MUTED}">{role}</text>')

    # goal: net flashes and the label lights up when the ball goes in
    gx, gy = GOAL
    p = lambda f: f"{f * 100:.2f}%"
    css.append(
        f"@keyframes g{{0%,{p(goal_t - 0.005)}{{opacity:.35}}{p(goal_t)}{{opacity:1}}"
        f"{p(goal_t + 0.03)}{{opacity:.55}}{p(goal_t + 0.06)}{{opacity:1}}{p(end)}{{opacity:1}}{p(end + 0.03)},100%{{opacity:.35}}}}"
        f".g{{animation-name:g}}"
    )
    css.append(
        f"@keyframes q{{0%,{p(goal_t - 0.005)}{{opacity:.55}}{p(goal_t)},{p(end)}{{opacity:1}}{p(end + 0.03)},100%{{opacity:.55}}}}.q{{animation-name:q}}"
    )
    net = [f'<rect x="{X1}" y="{CY - 46}" width="26" height="92" fill="none" stroke="{CHALK}" stroke-width="2"/>']
    for k in range(1, 9):
        yy = CY - 46 + k * 92 / 9
        net.append(f'<line x1="{X1}" y1="{yy:.1f}" x2="{X1 + 26}" y2="{yy:.1f}" stroke="{CHALK}" stroke-width=".7"/>')
    for k in range(1, 3):
        xx = X1 + k * 26 / 3
        net.append(f'<line x1="{xx:.1f}" y1="{CY - 46}" x2="{xx:.1f}" y2="{CY + 46}" stroke="{CHALK}" stroke-width=".7"/>')
    body.append(f'<g class="a g" opacity=".35">{"".join(net)}</g>')
    body.append(
        f'<g class="a q" opacity=".55">'
        f'<text class="m" x="{X1 - 30}" y="{CY - 64}" text-anchor="end" font-size="12" fill="{RED}">SUMMER 2027</text>'
        f'<text x="{X1 - 30}" y="{CY - 40}" text-anchor="end" font-size="20" font-weight="800" fill="{CHALK}">Your team?</text>'
        f"</g>"
    )

    # the ball, moved with SMIL so it holds at each player
    values, keys = [], []
    x0, y0 = pts[0]
    values += [f"{x0},{y0}"]; keys += [0]
    for i, (x, y) in enumerate(pts):
        t = times[i]
        values.append(f"{x},{y}"); keys.append(t)
        if i < len(pts) - 1:
            values.append(f"{x},{y}"); keys.append(t + HOLD)
    values += [f"{gx},{gy}", f"{x0},{y0}", f"{x0},{y0}"]
    keys += [end, end + 0.0001, 1]
    css.append(f"@keyframes b{{0%,{p(end)}{{opacity:1}}{p(end + 0.005)},{p(end + 0.04)}{{opacity:0}}{p(end + 0.05)},100%{{opacity:1}}}}.bl{{animation-name:b}}")
    ball = (
        f'<g class="a bl"><g>'
        f'<circle r="8" fill="{CHALK}"/><circle r="8" fill="none" stroke="{NIGHT}" stroke-width="1.2"/>'
        f'<path d="M0,-3.4 3.2,-1 2,2.8 -2,2.8 -3.2,-1Z" fill="{NIGHT}"/>'
        f'<animateMotion dur="{T}s" repeatCount="indefinite" calcMode="linear" '
        f'values="{";".join(values)}" keyTimes="{";".join(f"{k:.4f}" for k in keys)}"/>'
        f"</g></g>"
    )
    body.append(ball)

    css.append(
        "@media (prefers-reduced-motion:reduce){.a{animation:none!important}"
        f"[class*=' n']{{fill:{RED};stroke:{RED}}}[class*=' p']{{stroke-dashoffset:0}}.g,.q{{opacity:1}}}}"
    )

    # pitch markings
    stripes = "".join(
        f'<rect x="{X0 + k * (X1 - X0) / 10:.1f}" y="{Y0}" width="{(X1 - X0) / 10:.1f}" height="{Y1 - Y0}" fill="#0A0F17"/>'
        for k in range(0, 10, 2)
    )
    mid = (X0 + X1) / 2
    marks = (
        f'<g fill="none" stroke="{LINE}" stroke-width="2">'
        f'<rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}" rx="3"/>'
        f'<line x1="{mid}" y1="{Y0}" x2="{mid}" y2="{Y1}"/>'
        f'<circle cx="{mid}" cy="{CY}" r="62"/>'
        f'<rect x="{X0}" y="{CY - 105}" width="120" height="210"/><rect x="{X0}" y="{CY - 48}" width="42" height="96"/>'
        f'<rect x="{X1 - 120}" y="{CY - 105}" width="120" height="210"/><rect x="{X1 - 42}" y="{CY - 48}" width="42" height="96"/>'
        f'<path d="M{X0 + 120},{CY - 40} A52,52 0 0 1 {X0 + 120},{CY + 40}"/>'
        f'<path d="M{X1 - 120},{CY - 40} A52,52 0 0 0 {X1 - 120},{CY + 40}"/>'
        f"</g>"
        f'<circle cx="{mid}" cy="{CY}" r="3" fill="{LINE}"/>'
    )

    head = (
        f'<text class="m" x="{X0}" y="46" font-size="13" font-weight="700" fill="{CHALK}">THE MATCH SO FAR</text>'
        f'<text class="m" x="{X0 + 225}" y="46" font-size="13" fill="{MUTED}">2025 → 2027</text>'
        f'<circle class="a lv" cx="{X1 - 62}" cy="41.5" r="5" fill="{RED}"/>'
        f'<text class="m" x="{X1}" y="46" text-anchor="end" font-size="13" font-weight="700" fill="{RED}">LIVE</text>'
        f'<text x="{X0}" y="{H - 30}" font-size="14" fill="{MUTED}">Semi-pro footballer in France, then a Canada Soccer referee. Same game now, just in code.</text>'
    )
    css.append("@keyframes lv{0%,100%{opacity:1}50%{opacity:.2}}.lv{animation:lv 1.6s infinite}")

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
        f'aria-label="My career as a passing move: uOttawa, freelance in France, uORover, Next Room, Statistics Canada, '
        f'then a shot at the goal, a Summer 2027 internship on your team.">'
        f"<style>{''.join(css)}</style>"
        f'<rect width="{W}" height="{H}" rx="14" fill="{NIGHT}"/>'
        f"{stripes}{marks}{head}{''.join(body)}</svg>"
    )


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "pitch.svg"), "w") as f:
        f.write(svg())
    print("wrote", os.path.join(OUT, "pitch.svg"))
