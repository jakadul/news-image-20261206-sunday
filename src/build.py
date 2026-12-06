"""Write the front page for Sunday 6 December 2026 as one HTML file. Usage: python3 src/build.py out.html"""
import html
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from scenes import SCENES  # noqa: E402
from stories import BRIEFS, DATE_CHECK, LEADS, NUMBERS, PANELS, TIMELINE, coverage  # noqa: E402
from worldmap import world_map  # noqa: E402

esc = html.escape
STATUS_COLOUR = {"CONFIRMED": "#1b7a3d", "OFFICIAL": "#1f4e8c", "REPORTED": "#a85d00", "CLAIM": "#6a3d9a"}
INK = ["#b3261e", "#1b7a3d", "#c45a00", "#6a3d9a", "#1f4e8c", "#0f6e74"]
LEAD_ART, PANEL_ART, MAP_SIZE = (330, 76), (196, 60), (342, 170)


def badge(status):
    return f'<span class="badge" style="background:{STATUS_COLOUR[status]}">{status}</span>'


def timeline(items, w=870, h=44):
    """A 00:00-24:00 UTC axis; one dot per event, labels alternating above and below."""
    x_of = lambda t: 8 + (w - 16) * (int(t[:2]) + int(t[3:]) / 60) / 24
    parts = [f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg">',
             f'<line x1="8" y1="{h / 2}" x2="{w - 8}" y2="{h / 2}" stroke="#13213a" stroke-width="2"/>']
    for hour in range(0, 25, 3):
        x = 8 + (w - 16) * hour / 24
        parts.append(f'<line x1="{x:.0f}" y1="{h / 2 - 3}" x2="{x:.0f}" y2="{h / 2 + 3}" stroke="#13213a"/>')
    slot = (w - 16) / len(items)
    for i, (t, label) in enumerate(items):
        x = x_of(t)
        lx = 8 + slot * (i + .5)  # labels sit in even slots, joined to their true time by a leader line
        up = i % 2 == 0
        y_text, y_lead = (13, 17) if up else (h - 2, h - 13)
        anchor = "start" if i == 0 else "end" if i == len(items) - 1 else "middle"
        lx = 8 if i == 0 else w - 8 if i == len(items) - 1 else lx
        parts.append(f'<line x1="{x:.1f}" y1="{h / 2}" x2="{lx + (40 if i == 0 else -40 if i == len(items) - 1 else 0):.1f}" y2="{y_lead}" stroke="{INK[i % len(INK)]}" stroke-width="1.2"/>'
                     f'<circle cx="{x:.1f}" cy="{h / 2}" r="5.5" fill="{INK[i % len(INK)]}" stroke="#fff" stroke-width="1.5"/>'
                     f'<text x="{lx:.1f}" y="{y_text}" text-anchor="{anchor}" font-family="Inter, DejaVu Sans" font-size="13.5" '
                     f'fill="#16181d"><tspan font-weight="800" fill="{INK[i % len(INK)]}">{esc(t)}</tspan> {esc(label)}</text>')
    parts.append("</svg>")
    return "".join(parts)


def lead_card(s):
    return (f'<article class="card lead"><div class="art">{SCENES[s["scene"]](*LEAD_ART)}'
            f'<span class="no">{s["n"]}</span><span class="tag">{esc(s["tag"])}</span></div>'
            f'<div class="txt"><div class="kick">{esc(s["place"])} · {esc(s["beat"])}</div>'
            f'<h2>{esc(s["head"])}</h2><p>{esc(s["body"])}</p>'
            f'<div class="why"><b>Why it matters</b> {esc(s["why"])}</div>'
            f'<div class="foot"><span class="src">{esc(s["src"])}</span>{badge(s["status"])}</div></div></article>')


def panel_card(s):
    return (f'<article class="card panel"><div class="art">{SCENES[s["scene"]](*PANEL_ART)}'
            f'<span class="no">{s["n"]}</span><span class="tag">{esc(s["tag"])}</span>'
            f'<span class="artsrc">{esc(s["src"])}</span><span class="artbadge">{badge(s["status"])}</span></div>'
            f'<div class="txt"><div class="kick">{esc(s["place"])} · {esc(s["beat"])}</div>'
            f'<h2>{esc(s["head"])}</h2><p>{esc(s["body"])}</p></div></article>')


def page():
    n, n_cont, n_fields = coverage()
    pins = [(s["n"], s["lon"], s["lat"], "#b3261e" if s in LEADS else "#1d3557") for s in LEADS + PANELS]
    # briefs far from the crowded Europe / Middle East cluster get a pin too, in a lighter colour
    pins += [(b[0], b[4], b[5], "#5f7fa6") for b in BRIEFS if b[4] < -20 or b[4] > 60]
    nums = "".join(f'<div class="num"><b style="color:{INK[i]}">{esc(v)}</b><span>{esc(t)}</span></div>'
                   for i, (v, t) in enumerate(NUMBERS))
    briefs = "".join(f'<li><span class="bn">{num}</span><b>{esc(place)}</b> {esc(text)} <i>{esc(src)}</i></li>'
                     for num, place, text, src, *_ in BRIEFS)
    legend = "".join(f'{badge(k)} {esc(d)} ' for k, d in
                     [("CONFIRMED", "2+ outlets"), ("OFFICIAL", "govt / agency"),
                      ("REPORTED", "outlets, unconfirmed"), ("CLAIM", "one side")])
    css = (HERE / "style.css").read_text()
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>
<header>
 <div class="kicker">The world in one day · every story happened or was first reported on Sunday 6 Dec 2026 · times UTC</div>
 <h1>Sunday <em>6 December</em> 2026</h1>
 <div class="dek">Eisenkot moves to oust Netanyahu · Hamas military chief killed · Houthi drone hits Riyadh</div>
 <div class="reach"><b>{n} stories</b><span>{n_cont} continents · {n_fields} fields</span><span>all dated 6 December</span></div>
</header>
<section class="nums"><div class="numhead">Sunday in<br>numbers</div>{nums}</section>
<section class="tl"><div class="tlh">The day<br>in UTC</div>{timeline(TIMELINE)}</section>
<section class="leads">{"".join(lead_card(s) for s in LEADS)}</section>
<section class="row">{"".join(panel_card(s) for s in PANELS[:5])}</section>
<section class="row">{"".join(panel_card(s) for s in PANELS[5:])}</section>
<section class="bottom">
 <div class="map"><div class="maph">Where it happened <span>pins = story no. · red = lead story</span></div>{world_map(pins, *MAP_SIZE)}</div>
 <div class="also"><div class="alsoh">Also on Sunday 6 December</div><ul>{briefs}</ul></div>
</section>
<footer>
 <div class="check"><b>Date check · left out, not 6 Dec:</b> {esc(" · ".join(DATE_CHECK))}</div>
 <div class="legend">{legend}<span class="rec"><b>A record, not a forecast:</b> from 6 Dec reports</span></div>
</footer>
</body></html>"""


if __name__ == "__main__":
    Path(sys.argv[1]).write_text(page())
