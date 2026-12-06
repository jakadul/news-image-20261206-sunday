"""Flat SVG drawings, one per illustrated story. Each function takes the box size (w, h) and returns an <svg>.

Everything is drawn from simple shapes so the picture reads at small sizes: one subject, one strong colour.
"""


def svg(w, h, sky, body):
    return (f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" preserveAspectRatio="none" '
            f'xmlns="http://www.w3.org/2000/svg"><rect width="{w}" height="{h}" fill="{sky}"/>{body}</svg>')


def sky_grad(key, top, bottom, w, h):
    return (f'<defs><linearGradient id="s{key}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
            f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs><rect width="{w}" height="{h}" fill="url(#s{key})"/>')


def blocks(w, h, base, xs, heights, colour, lit="#f6c35b", dark="#2a3550", seed=0):
    out = ""
    for i, (x, hh) in enumerate(zip(xs, heights)):
        out += f'<rect x="{x:.0f}" y="{base - hh:.0f}" width="{w:.0f}" height="{hh:.0f}" fill="{colour}"/>'
        for r in range(6, int(hh) - 6, 11):
            for c in range(5, int(w) - 5, 9):
                on = (r * 7 + c * 3 + i + seed) % 5 == 0
                out += f'<rect x="{x + c:.0f}" y="{base - hh + r:.0f}" width="4" height="5" fill="{lit if on else dark}"/>'
    return out


def smoke(cx, cy, s=1.0, col="#575a63"):
    return (f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{18 * s:.0f}" ry="{11 * s:.0f}" fill="{col}" opacity=".9"/>'
            f'<ellipse cx="{cx + 14 * s:.0f}" cy="{cy - 10 * s:.0f}" rx="{15 * s:.0f}" ry="{9 * s:.0f}" fill="{col}" opacity=".75"/>'
            f'<ellipse cx="{cx - 8 * s:.0f}" cy="{cy - 16 * s:.0f}" rx="{11 * s:.0f}" ry="{7 * s:.0f}" fill="{col}" opacity=".6"/>')


def fire(cx, cy, s=1.0):
    return (f'<path d="M{cx - 12 * s:.0f} {cy:.0f} Q{cx - 14 * s:.0f} {cy - 18 * s:.0f} {cx - 3 * s:.0f} {cy - 28 * s:.0f} '
            f'Q{cx - 2 * s:.0f} {cy - 16 * s:.0f} {cx + 5 * s:.0f} {cy - 20 * s:.0f} Q{cx + 14 * s:.0f} {cy - 10 * s:.0f} {cx + 12 * s:.0f} {cy:.0f}Z" fill="#ff7b1c"/>'
            f'<path d="M{cx - 6 * s:.0f} {cy:.0f} Q{cx - 6 * s:.0f} {cy - 10 * s:.0f} {cx:.0f} {cy - 15 * s:.0f} Q{cx + 7 * s:.0f} {cy - 8 * s:.0f} {cx + 6 * s:.0f} {cy:.0f}Z" fill="#ffd24a"/>')


def gaza(w, h):
    b = sky_grad("gz", "#3b3f52", "#a46b4c", w, h)
    b += smoke(w * .5, h * .3, 1.5, "#4b4d55")
    b += blocks(30, h, h - 8, [w * .05, w * .2, w * .62, w * .8], [h * .55, h * .7, h * .62, h * .5], "#c9b79a",
                lit="#7d6f5c", dark="#a99a80")
    # the struck building: broken top, rubble
    x = w * .38
    b += (f'<path d="M{x:.0f} {h - 8:.0f} L{x:.0f} {h * .38:.0f} L{x + 18:.0f} {h * .3:.0f} L{x + 30:.0f} {h * .45:.0f} '
          f'L{x + 46:.0f} {h * .34:.0f} L{x + 50:.0f} {h - 8:.0f}Z" fill="#b5a386"/>')
    for r in range(int(h * .5), int(h - 14), 12):
        b += f'<rect x="{x + 8:.0f}" y="{r}" width="8" height="6" fill="#2b2b30"/><rect x="{x + 30:.0f}" y="{r}" width="8" height="6" fill="#2b2b30"/>'
    b += fire(x + 26, h * .42, .9)
    b += f'<path d="M{x - 16:.0f} {h - 8:.0f} L{x:.0f} {h - 20:.0f} L{x + 14:.0f} {h - 14:.0f} L{x + 34:.0f} {h - 22:.0f} L{x + 66:.0f} {h - 8:.0f}Z" fill="#8a7a62"/>'
    b += f'<rect y="{h - 8:.0f}" width="{w}" height="8" fill="#6d5f4b"/>'
    return svg(w, h, "#3b3f52", b)


def riyadh(w, h):
    b = sky_grad("ry", "#f3a65c", "#f8dca0", w, h)
    b += blocks(26, h, h - 6, [w * .04, w * .14, w * .74, w * .86], [h * .35, h * .5, h * .42, h * .3], "#a98c6a",
                lit="#ffe7a6", dark="#8b7254", seed=2)
    # Al Faisaliah: tapering tower with a ball near the top
    cx, top = w * .5, h * .1
    b += (f'<path d="M{cx - 34:.0f} {h - 6:.0f} L{cx - 4:.0f} {top + 10:.0f} L{cx + 4:.0f} {top + 10:.0f} L{cx + 34:.0f} {h - 6:.0f}Z" fill="#3e5a73"/>'
          f'<path d="M{cx - 20:.0f} {h - 6:.0f} L{cx - 2:.0f} {top + 26:.0f} L{cx + 2:.0f} {top + 26:.0f} L{cx + 20:.0f} {h - 6:.0f}Z" fill="#6f93ad"/>'
          f'<circle cx="{cx:.0f}" cy="{top + 30:.0f}" r="9" fill="#e7c15a" stroke="#3e5a73" stroke-width="2"/>'
          f'<line x1="{cx:.0f}" y1="{top - 4:.0f}" x2="{cx:.0f}" y2="{top + 12:.0f}" stroke="#3e5a73" stroke-width="2"/>')
    # drone arriving and impact puff on the upper floors
    b += (f'<path d="M{w * .86:.0f} {h * .18:.0f} l-18 5 l18 5 l-4 -5z" fill="#222"/>'
          f'<line x1="{w * .86:.0f}" y1="{h * .2:.0f}" x2="{cx + 14:.0f}" y2="{h * .42:.0f}" stroke="#222" stroke-width="1.5" stroke-dasharray="4 3"/>')
    b += smoke(cx + 20, h * .44, .8, "#5d5d62") + fire(cx + 12, h * .5, .55)
    b += f'<rect y="{h - 6:.0f}" width="{w}" height="6" fill="#c9a874"/>'
    return svg(w, h, "#f3a65c", b)


def ebola(w, h):
    b = sky_grad("eb", "#2f6b4f", "#8fbf7f", w, h)
    # forest hills
    b += f'<path d="M0 {h * .55:.0f} Q{w * .2:.0f} {h * .25:.0f} {w * .42:.0f} {h * .5:.0f} T{w:.0f} {h * .45:.0f} L{w} {h} L0 {h}Z" fill="#245a3b"/>'
    # road and a supply truck with a red cross
    b += f'<path d="M0 {h - 4:.0f} L{w:.0f} {h - 20:.0f} L{w:.0f} {h} L0 {h}Z" fill="#9a6a3d"/>'
    tx, ty = w * .52, h - 46
    b += (f'<rect x="{tx:.0f}" y="{ty:.0f}" width="66" height="30" rx="3" fill="#f2f2f2" stroke="#333"/>'
          f'<rect x="{tx + 66:.0f}" y="{ty + 10:.0f}" width="22" height="20" rx="3" fill="#d9d9d9" stroke="#333"/>'
          f'<rect x="{tx + 27:.0f}" y="{ty + 6:.0f}" width="12" height="18" fill="#d62828"/><rect x="{tx + 24:.0f}" y="{ty + 9:.0f}" width="18" height="12" fill="#d62828"/>'
          f'<circle cx="{tx + 14:.0f}" cy="{ty + 32:.0f}" r="7" fill="#222"/><circle cx="{tx + 74:.0f}" cy="{ty + 32:.0f}" r="7" fill="#222"/>')
    # medical tent
    b += (f'<path d="M{w * .06:.0f} {h - 10:.0f} L{w * .2:.0f} {h * .42:.0f} L{w * .34:.0f} {h - 12:.0f}Z" fill="#e9eef2" stroke="#556"/>'
          f'<rect x="{w * .18:.0f}" y="{h * .58:.0f}" width="10" height="4" fill="#1d6fb8"/><rect x="{w * .18 + 3:.0f}" y="{h * .58 - 3:.0f}" width="4" height="10" fill="#1d6fb8"/>')
    return svg(w, h, "#2f6b4f", b)


def knesset(w, h):
    b = sky_grad("kn", "#1c2b4a", "#56688f", w, h)
    # crescent moon and clock face: a night deadline
    b += f'<circle cx="{w * .86:.0f}" cy="{h * .3:.0f}" r="11" fill="#f5e6b3"/><circle cx="{w * .86 + 5:.0f}" cy="{h * .3 - 3:.0f}" r="10" fill="#2a3b5f"/>'
    x0, x1 = w * .12, w * .7
    b += f'<rect x="{x0:.0f}" y="{h * .5:.0f}" width="{x1 - x0:.0f}" height="{h * .38:.0f}" fill="#d8cdb4"/>'
    for i in range(9):
        x = x0 + 6 + i * (x1 - x0 - 12) / 8
        b += f'<rect x="{x - 2:.0f}" y="{h * .5:.0f}" width="5" height="{h * .38:.0f}" fill="#b4a684"/>'
    b += f'<rect x="{x0 - 4:.0f}" y="{h * .44:.0f}" width="{x1 - x0 + 8:.0f}" height="7" fill="#efe6cf"/>'
    cx, cy = w * .41, h * .26
    b += (f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="13" fill="#fff" stroke="#d62828" stroke-width="3"/>'
          f'<line x1="{cx:.0f}" y1="{cy:.0f}" x2="{cx:.0f}" y2="{cy - 9:.0f}" stroke="#111" stroke-width="2.2"/>'
          f'<line x1="{cx:.0f}" y1="{cy:.0f}" x2="{cx - 1:.0f}" y2="{cy - 7:.0f}" stroke="#111" stroke-width="2.2"/>')
    b += f'<rect y="{h * .88:.0f}" width="{w}" height="{h * .12:.0f}" fill="#46526b"/>'
    return svg(w, h, "#1c2b4a", b)


def gambia(w, h):
    b = f'<rect width="{w}" height="{h / 3:.0f}" fill="#ce1126"/><rect y="{h / 3:.0f}" width="{w}" height="{h / 3:.0f}" fill="#0c1c8c"/>'
    b += f'<rect y="{2 * h / 3:.0f}" width="{w}" height="{h / 3 + 1:.0f}" fill="#3a7728"/>'
    b += f'<rect y="{h / 3 - 3:.0f}" width="{w}" height="3" fill="#fff"/><rect y="{2 * h / 3:.0f}" width="{w}" height="3" fill="#fff"/>'
    # three ballot drums with marbles
    for i, col in enumerate(["#e6b422", "#7aa6d8", "#d8d8d8"]):
        x = w * .18 + i * w * .26
        b += (f'<rect x="{x - 16:.0f}" y="{h * .3:.0f}" width="32" height="{h * .6:.0f}" rx="6" fill="{col}" stroke="#222" stroke-width="1.5"/>'
              f'<circle cx="{x:.0f}" cy="{h * .3 + 7:.0f}" r="4" fill="#222"/>')
    b += f'<circle cx="{w * .18:.0f}" cy="{h * .16:.0f}" r="6" fill="#fff" stroke="#222"/>'
    return svg(w, h, "#ce1126", b)


def ukraine(w, h):
    b = sky_grad("ua", "#0f1d3a", "#3b4f7a", w, h)
    for x0, y0, x1, y1 in [(w, 0, w * .6, h * .55), (w * .8, 0, w * .32, h * .5)]:
        b += (f'<line x1="{x0:.0f}" y1="{y0:.0f}" x2="{x1:.0f}" y2="{y1:.0f}" stroke="#ffcf6b" stroke-width="2" stroke-dasharray="6 4"/>'
              f'<circle cx="{x1:.0f}" cy="{y1:.0f}" r="3" fill="#fff4c4"/>')
    b += blocks(28, h, h - 4, [w * .04, w * .24, w * .5, w * .74], [h * .45, h * .62, h * .5, h * .4], "#3f4c6b", seed=1)
    b += fire(w * .3, h * .4, .8) + smoke(w * .32, h * .24, .8)
    return svg(w, h, "#0f1d3a", b)


def nigeria(w, h):
    b = sky_grad("ng", "#e8925a", "#f3c98b", w, h)
    b += f'<rect y="{h * .72:.0f}" width="{w}" height="{h * .28:.0f}" fill="#b98a4b"/>'
    for i, x in enumerate([w * .1, w * .36, w * .62, w * .84]):
        r = 17
        burnt = i in (1, 2)
        b += (f'<rect x="{x - r:.0f}" y="{h * .5:.0f}" width="{2 * r}" height="{h * .24:.0f}" fill="{"#5b4636" if burnt else "#c69c6d"}"/>'
              f'<path d="M{x - r - 4:.0f} {h * .5:.0f} L{x:.0f} {h * .26:.0f} L{x + r + 4:.0f} {h * .5:.0f}Z" fill="{"#3a2f28" if burnt else "#e2c27a"}"/>')
        if burnt:
            b += smoke(x + 6, h * .2, .6, "#4e4b4b")
    return svg(w, h, "#e8925a", b)


def somalia(w, h):
    b = sky_grad("so", "#7ec3e6", "#d7eef7", w, h)
    b += f'<rect y="{h * .74:.0f}" width="{w}" height="{h * .26:.0f}" fill="#d9b77c"/>'
    for x, hh in [(w * .06, .4), (w * .3, .3), (w * .72, .36)]:
        b += f'<rect x="{x:.0f}" y="{h * (.74 - hh):.0f}" width="44" height="{h * hh:.0f}" fill="#f0ece2" stroke="#b9b1a0"/>'
    # hospital with red crescent
    hx = w * .48
    b += (f'<rect x="{hx:.0f}" y="{h * .34:.0f}" width="54" height="{h * .4:.0f}" fill="#fff" stroke="#999"/>'
          f'<circle cx="{hx + 27:.0f}" cy="{h * .5:.0f}" r="8" fill="#d62828"/><circle cx="{hx + 30:.0f}" cy="{h * .48:.0f}" r="7" fill="#fff"/>')
    b += smoke(w * .2, h * .24, .7, "#5a5a5a")
    b += f'<circle cx="{w * .9:.0f}" cy="{h * .2:.0f}" r="9" fill="#ffcf4d"/>'
    return svg(w, h, "#7ec3e6", b)


def tornado(w, h):
    b = sky_grad("tn", "#3d4652", "#7d8790", w, h)
    cx = w * .45
    b += (f'<path d="M{cx - 60:.0f} {h * .08:.0f} Q{cx:.0f} {h * .02:.0f} {cx + 60:.0f} {h * .08:.0f} Q{cx + 16:.0f} {h * .45:.0f} '
          f'{cx + 4:.0f} {h - 10:.0f} L{cx - 4:.0f} {h - 10:.0f} Q{cx - 18:.0f} {h * .45:.0f} {cx - 60:.0f} {h * .08:.0f}Z" fill="#c8ccd0" opacity=".9"/>')
    for y in (.2, .38, .56):
        b += f'<path d="M{cx - 40 * (1 - y):.0f} {h * y:.0f} Q{cx:.0f} {h * y + 6:.0f} {cx + 40 * (1 - y):.0f} {h * y:.0f}" stroke="#8b9096" stroke-width="2" fill="none"/>'
    b += f'<rect y="{h - 10:.0f}" width="{w}" height="10" fill="#4f6b3a"/>'
    for x in (w * .72, w * .86):
        b += f'<rect x="{x:.0f}" y="{h - 30:.0f}" width="26" height="20" fill="#e8e0d0"/><path d="M{x - 3:.0f} {h - 30:.0f} L{x + 13:.0f} {h - 44:.0f} L{x + 29:.0f} {h - 30:.0f}Z" fill="#8c3b2e"/>'
    b += f'<rect x="{w * .14:.0f}" y="{h - 22:.0f}" width="26" height="12" fill="#e8e0d0" transform="rotate(-18 {w * .14:.0f} {h - 22:.0f})"/>'
    return svg(w, h, "#3d4652", b)


def schumer(w, h):
    b = sky_grad("sc", "#9fc4e8", "#e8f1fa", w, h)
    cx = w * .5
    b += (f'<rect x="{cx - 70:.0f}" y="{h * .6:.0f}" width="140" height="{h * .4:.0f}" fill="#f3f1ea"/>'
          f'<path d="M{cx - 34:.0f} {h * .6:.0f} Q{cx:.0f} {h * .12:.0f} {cx + 34:.0f} {h * .6:.0f}Z" fill="#f3f1ea" stroke="#c9c5b8"/>'
          f'<rect x="{cx - 4:.0f}" y="{h * .1:.0f}" width="8" height="{h * .16:.0f}" fill="#f3f1ea"/>')
    for i in range(10):
        b += f'<rect x="{cx - 64 + i * 14:.0f}" y="{h * .64:.0f}" width="5" height="{h * .36:.0f}" fill="#d5d0c2"/>'
    # podium with a microphone
    b += (f'<rect x="{w * .08:.0f}" y="{h * .58:.0f}" width="30" height="{h * .42:.0f}" fill="#1d3557"/>'
          f'<line x1="{w * .08 + 15:.0f}" y1="{h * .58:.0f}" x2="{w * .08 + 22:.0f}" y2="{h * .4:.0f}" stroke="#222" stroke-width="2"/>'
          f'<circle cx="{w * .08 + 22:.0f}" cy="{h * .38:.0f}" r="4" fill="#222"/>')
    return svg(w, h, "#9fc4e8", b)


def shark(w, h):
    b = sky_grad("sh", "#8fd3f4", "#2a7fb6", w, h)
    b += f'<rect y="{h * .45:.0f}" width="{w}" height="{h * .55:.0f}" fill="#1f6f9e"/>'
    for y in (.55, .7, .85):
        b += f'<path d="M0 {h * y:.0f} Q{w * .25:.0f} {h * y - 5:.0f} {w * .5:.0f} {h * y:.0f} T{w:.0f} {h * y:.0f}" stroke="#7cc4e6" stroke-width="2" fill="none"/>'
    b += f'<path d="M{w * .55:.0f} {h * .6:.0f} L{w * .63:.0f} {h * .3:.0f} L{w * .7:.0f} {h * .6:.0f}Z" fill="#3b4a56"/>'
    b += f'<rect x="{w * .14:.0f}" y="{h * .5:.0f}" width="62" height="10" rx="5" fill="#f2c14e" transform="rotate(-10 {w * .14:.0f} {h * .5:.0f})"/>'
    b += f'<path d="M{w * .8:.0f} {h * .45:.0f} L{w:.0f} {h * .3:.0f} L{w:.0f} {h * .45:.0f}Z" fill="#e8d6a8"/>'
    return svg(w, h, "#8fd3f4", b)


def ecuador(w, h):
    b = sky_grad("ec", "#5f6b78", "#a3aeb8", w, h)
    for i in range(14):
        x = (i * 37) % w
        b += f'<line x1="{x}" y1="0" x2="{x - 8}" y2="{h * .5:.0f}" stroke="#d7e2ea" stroke-width="1" opacity=".7"/>'
    b += f'<path d="M0 {h * .3:.0f} L{w * .5:.0f} {h * .2:.0f} L{w:.0f} {h * .4:.0f} L{w:.0f} {h} L0 {h}Z" fill="#4c6b3a"/>'
    b += f'<path d="M{w * .28:.0f} {h * .22:.0f} Q{w * .42:.0f} {h * .55:.0f} {w * .34:.0f} {h:.0f} L{w * .7:.0f} {h:.0f} Q{w * .55:.0f} {h * .6:.0f} {w * .5:.0f} {h * .2:.0f}Z" fill="#8a5a2b"/>'
    b += (f'<rect x="{w * .56:.0f}" y="{h * .7:.0f}" width="30" height="18" fill="#e8dcc5" transform="rotate(14 {w * .56:.0f} {h * .7:.0f})"/>'
          f'<rect x="{w * .1:.0f}" y="{h * .64:.0f}" width="30" height="22" fill="#e8dcc5"/><path d="M{w * .1 - 3:.0f} {h * .64:.0f} L{w * .1 + 15:.0f} {h * .5:.0f} L{w * .1 + 33:.0f} {h * .64:.0f}Z" fill="#9b3b2b"/>')
    return svg(w, h, "#5f6b78", b)


def f1(w, h):
    b = sky_grad("f1", "#1b1f3b", "#5a3d6e", w, h)
    b += f'<rect y="{h * .62:.0f}" width="{w}" height="{h * .38:.0f}" fill="#3a3d44"/>'
    for i in range(0, int(w), 24):
        b += f'<rect x="{i}" y="{h * .62:.0f}" width="12" height="4" fill="{"#d62828" if (i // 24) % 2 else "#fff"}"/>'
    # two cars: blue overtaking orange
    def car(x, y, body, s=1):
        return (f'<path d="M{x:.0f} {y:.0f} l{60 * s:.0f} 0 l{8 * s:.0f} -8 l{-24 * s:.0f} 0 l-8 -6 l{-20 * s:.0f} 0 l-6 6 l{-10 * s:.0f} 0z" fill="{body}"/>'
                f'<circle cx="{x + 12 * s:.0f}" cy="{y:.0f}" r="{6 * s:.0f}" fill="#111"/><circle cx="{x + 52 * s:.0f}" cy="{y:.0f}" r="{6 * s:.0f}" fill="#111"/>')
    b += car(w * .1, h * .86, "#ff8000") + car(w * .5, h * .8, "#1e41ff")
    for i in range(5):
        for j in range(2):
            b += f'<rect x="{w * .78 + i * 8:.0f}" y="{h * .12 + j * 8:.0f}" width="8" height="8" fill="{"#fff" if (i + j) % 2 else "#111"}"/>'
    return svg(w, h, "#1b1f3b", b)


def lebanon(w, h):
    b = sky_grad("lb", "#6d7f99", "#c7d0db", w, h)
    b += blocks(30, h, h - 10, [w * .05, w * .68, w * .84], [h * .5, h * .62, h * .45], "#b9aa92",
                lit="#7a6a52", dark="#9d8f78", seed=3)
    b += f'<rect y="{h - 12:.0f}" width="{w}" height="12" fill="#55524c"/>'
    # a line of soldiers with shields facing a crowd with flags
    for i in range(5):
        x = w * .44 + i * 12
        b += (f'<rect x="{x:.0f}" y="{h - 34:.0f}" width="9" height="22" fill="#3e5a3a"/>'
              f'<circle cx="{x + 4.5:.0f}" cy="{h - 38:.0f}" r="4" fill="#3e5a3a"/>')
    for i in range(6):
        x = w * .06 + i * 14
        b += (f'<rect x="{x:.0f}" y="{h - 30:.0f}" width="8" height="18" fill="#2b2b2b"/>'
              f'<circle cx="{x + 4:.0f}" cy="{h - 34:.0f}" r="4" fill="#2b2b2b"/>')
    for x in (w * .1, w * .26):
        b += (f'<line x1="{x:.0f}" y1="{h - 34:.0f}" x2="{x:.0f}" y2="{h * .2:.0f}" stroke="#222" stroke-width="1.5"/>'
              f'<rect x="{x:.0f}" y="{h * .2:.0f}" width="20" height="12" fill="#f2d22e"/>')
    b += smoke(w * .36, h * .3, .6, "#6a6a6a")
    return svg(w, h, "#6d7f99", b)


SCENES = {f.__name__: f for f in (gaza, riyadh, ebola, knesset, gambia, ukraine, nigeria, somalia, tornado, schumer,
                                   shark, ecuador, f1, lebanon)}
