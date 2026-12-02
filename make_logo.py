import math, random
random.seed(42)

# ---------- palette ----------
GREEN   = "#2aa32a"; GREEN_D = "#1e7d20"; GREEN_L = "#3cc13c"
ORANGE  = "#f28222"; ORANGE_D= "#d96a10"
RED     = "#dd3123"; RED_D   = "#b82317"
YELLOW  = "#f6d200"; YELLOW_D= "#d9b400"

# ---------- leaf canopy ----------
leaves = []
cx, cy = 256.0, 150.0
palette_g = [GREEN, GREEN_L, GREEN_D]
for ring, (rr, n) in enumerate([(38, 10), (70, 14), (100, 18), (124, 20)]):
    for i in range(n):
        ang = (i + ring * 0.5) * (2 * math.pi / n) + random.uniform(-0.12, 0.12)
        x = cx + rr * math.cos(ang) * 1.12   # canopy slightly wider than tall
        y = cy + rr * math.sin(ang) * 0.92
        rx = random.uniform(11, 16); s_ = random.choice([5, 6])
        rot = math.degrees(ang) + 90 + random.uniform(-16, 16)
        fill = random.choice(palette_g)
        leaves.append((x, y, rx, s_, rot, fill))
# crown fill: smaller leaves inside
for i in range(26):
    a = random.uniform(0, 2 * math.pi); r = random.uniform(8, 82)
    x = cx + r * random.uniform(0.9, 1.1) * math.cos(a) * 1.05
    y = cy + r * 0.9 * math.sin(a)
    leaves.append((x, y, random.uniform(8, 12), 4.5, random.uniform(0, 180),
                   random.choice(palette_g)))

def leaves_svg(stagger):
    out, t = [], 0
    for (x, y, rx, ry, rot, fill) in leaves:
        d = f' style="animation-delay:{stagger + t:.2f}s"' if stagger is not None else ''
        t += 0.035
        out.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" '
                   f'transform="rotate({rot:.1f} {x:.1f} {y:.1f})" fill="{fill}"'
                   + (f' class="leaf"{d}' if stagger is not None else '') + '/>')
    return "\n".join(out)

# ---------- branches ----------
branches = []
fans = [(-95, 150, 190), (-60, 205, 205), (-35, 120, 225), (-8, 220, 250),
        (8, 235, 252), (35, 130, 235), (62, 215, 208), (95, 160, 195)]
for k, (ang, r0, r1) in enumerate(fans):
    a = math.radians(ang)
    x0, y0 = 256 + 6 * math.sin(a), 262 - 6 * math.cos(a)
    x1, y1 = 256 + r1 * math.cos(a) * 0.9, 258 - r1 * math.sin(a) * 0.55
    mx, my = 256 + r0 * math.cos(a), 258 - r0 * math.sin(a)
    branches.append(f'<path d="M{x0:.0f} {y0:.0f} C{mx:.0f} {my:.0f} {mx*0.9:.0f} {(my+y1)/2:.0f} {x1:.0f} {y1:.0f}" '
                    f'stroke="{GREEN_D}" stroke-width="3.2" fill="none" stroke-linecap="round"/>')

# ---------- rings (painter order: green, orange, red, yellow) ----------
def ring(cx_, cy_, r_out, w, color, dark, cls=None, delay=None):
    s = ""
    if cls:
        s  = f'<g class="{cls}" style="transform-box:fill-box;transform-origin:center;'
        s += (f'animation-delay:{delay}s"' if delay is not None else '"') + '> '
    else:
        s = '<g>'
    # bold outer ring
    s += f'<circle cx="{cx_}" cy="{cy_}" r="{r_out}" fill="none" stroke="{color}" stroke-width="{w}"/>'
    # distressed dash overlay
    s += (f'<circle cx="{cx_}" cy="{cy_}" r="{r_out}" fill="none" stroke="{dark}" stroke-width="{w}" '
          f'stroke-dasharray="9 13" opacity="0.28"/>')
    # inner thin ring + dot
    ri = r_out * 0.46
    s += f'<circle cx="{cx_}" cy="{cy_}" r="{ri:.0f}" fill="none" stroke="{color}" stroke-width="{max(5, w*0.42):.0f}"/>'
    s += f'<circle cx="{cx_}" cy="{cy_}" r="{ri*0.42:.0f}" fill="{color}" stroke="none"/>'
    return s + '</g>'

rings_html = (
    ring(256, 402, 66, 26, GREEN,  GREEN_D,  'ring', 0.30) +
    ring(140, 398, 52, 21, ORANGE, ORANGE_D, 'ring', 0.42) +
    ring(374, 392, 56, 22, RED,    RED_D,    'ring', 0.54) +
    ring(298, 452, 60, 22, YELLOW, YELLOW_D, 'ring', 0.66)
)

# ---------- trunk ----------
trunk = (f'<path d="M256 240 C 250 290 253 330 251 356 C 250 372 254 384 256 392" '
         f'stroke="{GREEN}" stroke-width="17" fill="none" stroke-linecap="round"/>'
         f'<path d="M244 262 C 240 300 240 330 239 352" stroke="{GREEN_D}" stroke-width="5" fill="none" stroke-linecap="round" opacity="0.55"/>'
         f'<path d="M268 262 C 273 300 272 332 271 354" stroke="{GREEN_L}" stroke-width="4.5" fill="none" stroke-linecap="round" opacity="0.6"/>')

GLASS_ANIM = """@keyframes pop{from{transform:scale(0) rotate(-100deg);opacity:0}to{transform:scale(1) rotate(0deg);opacity:1}}
@keyframes draw{to{stroke-dashoffset:0}}
@keyframes leaf{from{opacity:0;transform:scale(.15)}to{opacity:1;transform:scale(1)}}
@keyframes sway{from{transform:rotate(-1.4deg)}to{transform:rotate(1.4deg)}}
.ring{transform-box:fill-box;transform-origin:center;animation:pop .75s cubic-bezier(.2,1.45,.4,1) both}
.leaf{transform-box:fill-box;transform-origin:center;animation:leaf .5s ease both}
#trunk{stroke-dasharray:420;stroke-dashoffset:420;animation:draw 1.1s .1s ease-out forwards}
#canopy{transform-box:fill-box;transform-origin:50% 100%;animation:sway 4.5s 2s ease-in-out infinite alternate}
@media (prefers-reduced-motion:reduce){.ring,.leaf,#trunk{animation:none;opacity:1;stroke-dashoffset:0;transform:none}}"""

def svg_doc(anim):
    style = ""
    canopy_cls, leaves_arg, trunk_id = "", None, ""
    if anim:
        style = "<style>" + GLASS_ANIM + "</style>"
        canopy_cls, leaves_arg, trunk_id = ' id="canopy"', 0.55, ' id="trunk"'
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">' , style]
    parts.append('<g class="tree"><g' + canopy_cls + '>')
    parts.append("\n".join(branches))
    parts.append('<path' + trunk_id + ' d="M256 240 C 250 290 253 330 251 356 C 250 372 254 384 256 392" '
                 f'stroke="{GREEN}" stroke-width="17" fill="none" stroke-linecap="round"/>')
    parts.append(leaves_svg(leaves_arg))
    parts.append('</g>')
    parts.append(trunk)
    parts.append(rings_html)
    parts.append('</g></svg>')
    return "\n".join(parts)

with open("logo-tree.svg", "w", encoding="utf-8") as f:
    f.write(svg_doc(False))
with open("logo-anim.svg", "w", encoding="utf-8") as f:
    f.write(svg_doc(True))
print("generated logo-tree.svg + logo-anim.svg")
