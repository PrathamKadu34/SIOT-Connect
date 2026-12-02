# -*- coding: utf-8 -*-
"""SIOT Connect logo v2 - graduation figure + rainbow book + 3 icon bubbles + wordmark.
Generates logo-tree.svg (static), logo-anim.svg (animated), and emblem-only svg for icons."""
GREEN   = "#28a728"; GREEN_D = "#128712"; GREEN_L = "#3fc03f"
ORANGE  = "#f47b20"; RED     = "#e02120"; YELLOW  = "#f7d117"
NAVYW   = "#0b3559"
OUT = r"C:\Users\kadup\OneDrive\Documents\Default Project\SIOT Connect"
TMP = r"C:\Users\kadup\AppData\Local\Temp\logorender"

# ---------- static parts ----------
icircles = (
    # bell (top)
    '<g class="ic ic-bell"><circle cx="256" cy="64" r="54" fill="%s"/>'
    '<path d="M256 38 c-14 0 -22 10 -23 22 l-4 16 7 2 v14 h40 v-14 l7 -2 -4 -16 c-1 -12 -9 -22 -23 -22 z" fill="#fff"/>'
    '<circle cx="256" cy="96" r="7" fill="#fff"/>'
    '<path d="M218 46 q-8 10 -2 24" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>'
    '<path d="M294 46 q8 10 2 24" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/></g>' % RED
    # document (left)
    + '<g class="ic ic-doc"><circle cx="110" cy="168" r="46" fill="%s"/>'
      '<rect x="93" y="140" width="34" height="56" rx="6" fill="#fff"/>'
      '<path d="M100 154 h20 M100 165 h20 M100 176 h20" stroke="%s" stroke-width="5" stroke-linecap="round"/></g>' % (ORANGE, ORANGE)
    # people (right)
    + '<g class="ic ic-people"><circle cx="402" cy="168" r="46" fill="%s"/>'
      '<circle cx="390" cy="154" r="8" fill="#fff"/><circle cx="414" cy="154" r="8" fill="#fff"/>'
      '<circle cx="402" cy="146" r="10" fill="#fff"/>'
      '<path d="M374 190 v-4 c0-9 7-16 16-16 s16 7 16 16 v4 z" fill="#fff"/>'
      '<path d="M400 192 v-3 c0-8 6-14 14-14 s14 6 14 14 v3 z" fill="#fff"/></g>' % YELLOW)
arcs = ('<path class="arc a1" d="M132 128 A 178 178 0 0 1 234 56" stroke="%s" stroke-width="11" fill="none" stroke-linecap="round"/>'
        '<path class="arc a2" d="M278 56 A 178 178 0 0 1 380 128" stroke="%s" stroke-width="11" fill="none" stroke-linecap="round"/>'
        '<path class="arc a3" d="M84 190 A 175 175 0 0 0 110 296" stroke="%s" stroke-width="11" fill="none" stroke-linecap="round"/>'
        '<path class="arc a4" d="M428 190 A 175 175 0 0 1 402 296" stroke="%s" stroke-width="11" fill="none" stroke-linecap="round"/>'
        '<path class="arc a5" d="M402 296 A 175 175 0 0 1 384 340" stroke="%s" stroke-width="11" fill="none" stroke-linecap="round"/>') % (
        GREEN, GREEN, ORANGE, GREEN, RED)
# grad figure
figure = (
    '<g class="fig">'
    '<circle class="head" cx="256" cy="222" r="33" fill="%s"/>'
    '<path class="headg" d="M238 258 a33 33 0 0 0 36 0 l 4 14 a40 40 0 0 1 -44 0 z" fill="%s"/>'
    '<g id="cap"><path d="M148 168 L256 132 L364 168 L256 200 Z" fill="%s"/>'
    '<path d="M222 191 h68 v16 q-34 12 -68 0 z" fill="%s"/>'
    '<path d="M340 176 l14 44" stroke="%s" stroke-width="6" stroke-linecap="round" fill="none"/>'
    '<circle cx="354" cy="176" r="6" fill="%s"/>'
    '<path d="M340 220 q6 10 14 12 q8 2 13 -4 l-4 26 q-14 4 -23 -6 z" fill="%s"/></g>'
    '<path class="body" d="M188 336 C 206 276 306 276 324 336 L 324 352 L 188 352 Z" fill="%s"/>'
    '<path d="M241 296 h30 l-15 20 z" fill="#fff"/>'
    '</g>') % (GREEN, GREEN_D, GREEN_D, GREEN, YELLOW, YELLOW, YELLOW, GREEN_D)
# open book pages (green base first, then colored blades)
book = ('<g id="book">'
    '<path class="pg pg-l3" d="M254 466 Q 150 408 34 386 Q 130 478 254 486 Z" fill="%s"/>'
    '<path class="pg pg-r3" d="M258 466 Q 362 408 478 386 Q 382 478 258 486 Z" fill="%s"/>'
    '<path class="pg pg-l1" d="M252 438 Q 190 332 84 318 Q 152 432 252 460 Z" fill="%s"/>'
    '<path class="pg pg-r1" d="M260 438 Q 322 332 428 318 Q 360 432 260 460 Z" fill="%s"/>'
    '<path class="pg pg-l2" d="M253 450 Q 168 374 62 350 Q 138 456 253 472 Z" fill="%s"/>'
    '<path class="pg pg-r2" d="M259 450 Q 344 374 450 350 Q 374 456 259 472 Z" fill="%s"/>'
    '</g>') % (GREEN, GREEN, YELLOW, YELLOW, ORANGE, RED)
wordmark = ('<g id="wm">'
    '<text x="44" y="568" font-family="Arial, sans-serif" font-size="88" font-weight="800" fill="%s">SIOT</text>'
    '<text x="228" y="568" font-family="Arial, sans-serif" font-size="88" font-weight="800" fill="%s">Connect</text>'
    '<text x="256" y="612" font-family="Arial, sans-serif" font-size="27" font-weight="600" fill="%s" text-anchor="middle" letter-spacing="7">CAMPUS MANAGEMENT</text>'
    '</g>') % (GREEN, RED, NAVYW)

ANIM_CSS = """@keyframes pop{from{transform:scale(0) rotate(-90deg);opacity:0}to{transform:scale(1) rotate(0);opacity:1}}
@keyframes draw{to{stroke-dashoffset:0}}
@keyframes drop{from{opacity:0;transform:translateY(-64px)}to{opacity:1;transform:translateY(0)}}
@keyframes page{from{opacity:0;transform:rotate(-14deg)}to{opacity:1;transform:rotate(0deg)}}
@keyframes float{from{transform:translateY(-7px)}to{transform:translateY(7px)}}
@keyframes swing{0%,100%{transform:rotate(0)}45%{transform:rotate(14deg)}65%{transform:rotate(8deg)}}
@keyframes up{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:translateY(0)}}
.ic{transform-box:fill-box;transform-origin:center;animation:pop .7s cubic-bezier(.2,1.45,.4,1) both}
.ic-bell{animation-delay:.12s}.ic-doc{animation-delay:.26s}.ic-people{animation-delay:.4s}
.arc{stroke-dasharray:230;stroke-dashoffset:230;animation:draw .85s ease forwards}
.a1{animation-delay:.1s}.a2{animation-delay:.22s}.a3{animation-delay:.34s}.a4{animation-delay:.46s}.a5{animation-delay:.58s}
.head{transform-box:fill-box;transform-origin:center;animation:pop .6s .42s both}
.headg,.body{opacity:0;animation:up .6s .55s both}
#cap{transform-box:fill-box;transform-origin:50% 0;animation:drop .8s .62s cubic-bezier(.2,1.35,.4,1) both}
.pg{transform-box:fill-box;animation:page .55s ease both;opacity:0}
.pg-r3{transform-origin:0% 100%}.pg-l3{transform-origin:100% 100%}
.pg-r1{transform-origin:0% 100%}.pg-l1{transform-origin:100% 100%}
.pg-r2{transform-origin:0% 100%}.pg-l2{transform-origin:100% 100%}
.pg-l1{animation-delay:.18s}.pg-r1{animation-delay:.28s}.pg-l2{animation-delay:.38s}
.pg-r2{animation-delay:.48s}.pg-l3{animation-delay:.58s}.pg-r3{animation-delay:.68s}
#tassel{transform-box:fill-box;transform-origin:50% 0;animation:swing 2.6s 2.1s ease-in-out infinite}
#emblem{transform-box:fill-box;transform-origin:center;animation:float 4.6s 2.6s ease-in-out infinite alternate}
#wm{opacity:0;animation:up .9s .95s ease both}
@media (prefers-reduced-motion:reduce){*{animation:none!important;opacity:1!important;stroke-dashoffset:0!important;transform:none!important}}"""

def build(anim):
    style = ("<style>" + ANIM_CSS + "</style>") if anim else ""
    tassel, emblem, fig = (' id="tassel"', ' id="emblem"', '')
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 640">', style]
    parts.append(f'<g{emblem}>')
    parts.append(icircles)
    parts.append(arcs)
    parts.append(figure.replace('<path class="headg"', f'<g{fig}>'
                                if False else '<g>' , 1) if False else figure)
    parts.append(book)
    parts.append('</g>')
    parts.append(wordmark)
    parts.append('</svg>')
    return "\n".join(parts)

# emblem-only variant (for icons): shift emblem into square canvas of its own
def build_emblem():
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">'
            '<g id="emblem" transform="translate(0,-64)">' + icircles + arcs + figure + book + '</g></svg>')

def svg_doc(anim):
    style = ("<style>" + ANIM_CSS + "</style>") if anim else ""
    emblem_open = '<g id="emblem">' if anim else '<g>'
    js = lambda s: s
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 640">']
    if anim: parts.append(style)
    parts.append(emblem_open)
    parts.append(icircles)
    parts.append(arcs)
    f = figure
    if anim: f = f.replace('<path d="M340 220', '<g id="tassel Britt" ').replace('<path d="M340 220 q6 10 14 12 q8 2 13 -4 l-4 26 q-14 4 -23 -6 z" fill="#f7d117"/>', '')  # placeholder, replaced below
    parts.append(figure)
    parts.append(book)
    parts.append('</g>')
    parts.append(wordmark)
    parts.append('</svg>')
    return "\n".join(parts)

ANIM_TASSEL = ('<g id="tassel">'
               '<path d="M340 176 l14 44" stroke="%s" stroke-width="6" stroke-linecap="round" fill="none"/>'
               '<circle cx="354" cy="176" r="6" fill="%s"/>'
               '<path d="M340 220 q6 10 14 12 q8 2 13 -4 l-4 26 q-14 4 -23 -6 z" fill="%s"/></g>') % (YELLOW, YELLOW, YELLOW)
STATIC_FIGURE = figure

def doc(anim):
    style = ("<style>" + ANIM_CSS + "</style>") if anim else ""
    fig = figure.replace('<path d="M340 176 l14 44" stroke="#f7d117" stroke-width="6" stroke-linecap="round" fill="none"/><circle cx="354" cy="176" r="6" fill="#f7d117"/><path d="M340 220 q6 10 14 12 q8 2 13 -4 l-4 26 q-14 4 -23 -6 z" fill="#f7d117"/>', '')
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 640">']
    if anim: parts.append(style)
    parts.append('<g id="emblem">')
    parts.append(icircles); parts.append(arcs)
    parts.append(fig); parts.append(ANIM_TASSEL if anim else STATIC_TASSEL)
    parts.append(book)
    parts.append('</g>')
    parts.append(wordmark)
    parts.append('</svg>')
    return "\n".join(parts)

STATIC_TASSEL = ('<path d="M340 176 l14 44" stroke="%s" stroke-width="6" stroke-linecap="round" fill="none"/>'
                 '<circle cx="354" cy="176" r="6" fill="%s"/>'
                 '<path d="M340 220 q6 10 14 12 q8 2 13 -4 l-4 26 q-14 4 -23 -6 z" fill="%s"/>') % (YELLOW, YELLOW, YELLOW)

# clean figure without tassel pieces for doc assembly
figure_no_tassel = (figure
    .replace('<path d="M340 176 l14 44" stroke="%s" stroke-width="6" stroke-linecap="round" fill="none"/>' % YELLOW, '')
    .replace('<circle cx="354" cy="176" r="6" fill="%s"/>' % YELLOW, '')
    .replace('<path d="M340 220 q6 10 14 12 q8 2 13 -4 l-4 26 q-14 4 -23 -6 z" fill="%s"/>' % YELLOW, ''))

def w(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

# STATIC
w(OUT + r"\logo-tree.svg",
  '\n'.join(['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 640">',
             '<g>', icircles, arcs, figure_no_tassel, STATIC_TASSEL, book, '</g>', wordmark, '</svg>']))
# ANIMATED
w(OUT + r"\logo-anim.svg", doc(anim=True))
# EMBLEM for icon render (content spans y ~2..486; crop tight)
w(TMP + r"\logo-emblem.svg",
  '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -8 512 504">'
  '<g>' + icircles + arcs + figure_no_tassel + STATIC_TASSEL + book + '</g></svg>')
print("logo files written")
