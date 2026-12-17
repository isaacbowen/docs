# a sunflower of 38 seeds, one per year, laid on the golden angle from the centre out.
# every seed sits where two spirals cross (one family of 8, one of 13), neither on top.
# the 39th place is drawn open: the year that's next, a space already shaped for it.
import math
N, OPEN = 38, 39
BG, UP, LOW, INK, PETAL = "#f4efe6", "#2f4858", "#c2703d", "#3b2f2a", "#e2b04a"
S, C = 1024, 512
GA = math.pi * (3 - math.sqrt(5))          # the golden angle
c = 52                                      # spacing
def pos(n):
    r, t = c * math.sqrt(n), n * GA
    return C + r * math.cos(t), C + r * math.sin(t)
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}">',
       f'<rect width="{S}" height="{S}" fill="{BG}"/>']
# petals: 21, behind the head
R0 = c * math.sqrt(OPEN) + 70
for k in range(21):
    a = k * 2 * math.pi / 21 + 0.07
    x, y = C + R0 * math.cos(a), C + R0 * math.sin(a)
    out.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="86" ry="30" fill="{PETAL}" opacity="0.92" '
               f'transform="rotate({math.degrees(a):.1f} {x:.1f} {y:.1f})"/>')
out.append(f'<circle cx="{C}" cy="{C}" r="{R0-30:.1f}" fill="{BG}"/>')
# the two threads: each seed joined to the one 8 on and the one 13 on, along the spiral between them
def thread(step, color):
    turn = step * GA
    d = turn - 2 * math.pi * round(turn / (2 * math.pi))   # the short way round
    for n in range(0, OPEN + 1 - step):
        pts = []
        for i in range(25):
            t = i / 24
            r, a = c * math.sqrt(n + step * t), n * GA + d * t
            pts.append(f"{C + r*math.cos(a):.1f},{C + r*math.sin(a):.1f}")
        dash = ' stroke-dasharray="7 10"' if n + step == OPEN else ''
        out.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{color}" stroke-width="6" '
                   f'stroke-linecap="round" stroke-linejoin="round" opacity="0.9"{dash}/>')
thread(8, UP); thread(13, LOW)
for n in range(1, N + 1):
    x, y = pos(n)
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{13 + n*0.35:.1f}" fill="{INK}"/>')
out.append(f'<circle cx="{C}" cy="{C}" r="9" fill="{INK}"/>')   # where it began
x, y = pos(OPEN)
out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{13 + OPEN*0.35:.1f}" fill="{BG}" stroke="{INK}" '
           f'stroke-width="4" stroke-dasharray="5 6"/>')
out.append('</svg>')
open(__file__.replace("gen.py", "sunflower.svg"), "w").write("\n".join(out))
