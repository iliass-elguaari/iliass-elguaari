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

W, H = 1000, 440
X0, Y0, X1, Y1 = 40, 66, 956, 412  # pitch
CY = (Y0 + Y1) / 2

# (x, y, kit number, club, role, when)
STOPS = [
    (170, 300, 1, "uOttawa", "B.A.Sc. Software Engineering", "SEP 2025"),
    (310, 190, 2, "Freelance, France", "Backend developer", "JAN 2026"),
    (495, 305, 3, "uORover", "Navigation software", "SEP 2026"),
    (670, 185, 4, "Next Room", "Full-stack developer", "NOV 2026"),
    (815, 300, 5, "Statistics Canada", "Software Engineer", "JAN 2027"),
]
GOAL = (X1 - 6, CY)

T = 9  # seconds; the move plays once on load, then holds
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
    end = 0.94  # last keyframe before the final hold

    css = [
        f".a{{animation-duration:{T}s;animation-iteration-count:1;animation-fill-mode:both;animation-timing-function:linear}}",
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
            f"@keyframes p{i}{{0%,{p(s)}{{stroke-dashoffset:1}}{p(e)},100%{{stroke-dashoffset:0}}}}"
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
            f"{p(t)},100%{{fill:{RED};stroke:{RED}}}}}"
        )
        css.append(
            f"@keyframes h{i}{{0%,{p(max(t - 0.01, 0))}{{opacity:0;transform:scale(.6)}}"
            f"{p(t)}{{opacity:.9;transform:scale(1)}}{p(t + 0.06)},100%{{opacity:0;transform:scale(2.2)}}}}"
        )
        css.append(f".n{i}{{animation-name:n{i}}}.h{i}{{animation-name:h{i};transform-origin:{x}px {y}px}}")
        body.append(f'<circle class="a h{i}" cx="{x}" cy="{y}" r="25" fill="none" stroke="{RED}" stroke-width="2" opacity="0"/>')
        body.append(f'<circle class="a n{i}" cx="{x}" cy="{y}" r="21" fill="#11161F" stroke="#3A4250" stroke-width="2"/>')
        body.append(
            f'<text x="{x}" y="{y + 6}" text-anchor="middle" font-size="17" font-weight="700" fill="{CHALK}">{n}</text>'
        )
        high = y < CY  # labels go above the high players so passes never cross them
        ly = y - 96 if high else y + 52
        body.append(f'<text class="m" x="{x}" y="{ly if high else ly + 44}" text-anchor="middle" font-size="14" fill="{RED}">{when}</text>')
        ly = ly + 24 if high else ly
        body.append(f'<text x="{x}" y="{ly}" text-anchor="middle" font-size="22" font-weight="700" fill="{CHALK}">{club}</text>')
        body.append(f'<text x="{x}" y="{ly + 22}" text-anchor="middle" font-size="17" fill="{MUTED}">{role}</text>')

    # goal: net flashes and the label lights up when the ball goes in
    gx, gy = GOAL
    p = lambda f: f"{f * 100:.2f}%"
    css.append(
        f"@keyframes g{{0%,{p(goal_t - 0.005)}{{opacity:.35}}{p(goal_t)}{{opacity:1}}"
        f"{p(goal_t + 0.03)}{{opacity:.55}}{p(goal_t + 0.06)}{{opacity:1}}100%{{opacity:1}}}}"
        f".g{{animation-name:g}}"
    )
    css.append(
        f"@keyframes q{{0%,{p(goal_t - 0.005)}{{opacity:.55}}{p(goal_t)},100%{{opacity:1}}}}.q{{animation-name:q}}"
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
        f'<text class="m" x="{X1 - 30}" y="{CY - 72}" text-anchor="end" font-size="14" fill="{RED}">SUMMER 2027</text>'
        f'<text x="{X1 - 30}" y="{CY - 44}" text-anchor="end" font-size="19" font-weight="700" fill="{CHALK}">Open to internships</text>'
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
    values += [f"{gx},{gy}"]
    keys += [1]
    ball = (
        f'<g class="a bl"><g>'
        f'<circle r="8" fill="{CHALK}"/><circle r="8" fill="none" stroke="{NIGHT}" stroke-width="1.2"/>'
        f'<path d="M0,-3.4 3.2,-1 2,2.8 -2,2.8 -3.2,-1Z" fill="{NIGHT}"/>'
        f'<animateMotion dur="{T}s" repeatCount="1" fill="freeze" calcMode="linear" '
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
        f'<circle cx="{mid}" cy="{CY}" r="54"/>'
        f'<rect x="{X0}" y="{CY - 95}" width="100" height="190"/><rect x="{X0}" y="{CY - 44}" width="36" height="88"/>'
        f'<rect x="{X1 - 100}" y="{CY - 95}" width="100" height="190"/><rect x="{X1 - 36}" y="{CY - 44}" width="36" height="88"/>'
        f'<path d="M{X0 + 100},{CY - 34} A44,44 0 0 1 {X0 + 100},{CY + 34}"/>'
        f'<path d="M{X1 - 100},{CY - 34} A44,44 0 0 0 {X1 - 100},{CY + 34}"/>'
        f"</g>"
        f'<circle cx="{mid}" cy="{CY}" r="3" fill="{LINE}"/>'
    )

    head = (
        f'<text class="m" x="{X0}" y="42" font-size="15" fill="{MUTED}">2025 → 2027</text>'
    )
    
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
        f'aria-label="My career as a passing move: uOttawa, freelance in France, uORover, Next Room, Statistics Canada, '
        f'then a shot at the goal: open to a Summer 2027 internship.">'
        f"<style>{''.join(css)}</style>"
        f'<rect width="{W}" height="{H}" rx="14" fill="{NIGHT}"/>'
        f"{stripes}{marks}{head}{''.join(body)}</svg>"
    )


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "pitch.svg"), "w") as f:
        f.write(svg())
    print("wrote", os.path.join(OUT, "pitch.svg"))
