"""World map drawn from Natural Earth 1:110m land (public domain), with numbered pins that never overlap."""
import json
from pathlib import Path

LAND = Path(__file__).resolve().parent.parent / "data" / "ne_110m_land.json"
WEST, EAST, NORTH, SOUTH = -125.0, 160.0, 62.0, -46.0


def project(lon, lat, w, h):
    return (lon - WEST) / (EAST - WEST) * w, (NORTH - lat) / (NORTH - SOUTH) * h


def spread(points, r, w, h):
    """Push pins apart until no two overlap; returns new positions."""
    pos = [list(p) for p in points]
    for _ in range(400):
        moved = False
        for i in range(len(pos)):
            for j in range(i + 1, len(pos)):
                dx, dy = pos[j][0] - pos[i][0], pos[j][1] - pos[i][1]
                d = (dx * dx + dy * dy) ** .5
                if d < 2 * r + 1.5:
                    push = (2 * r + 1.5 - d) / 2
                    ux, uy = (dx / d, dy / d) if d > .01 else (1.0, 0.0)
                    pos[i][0] -= ux * push; pos[i][1] -= uy * push
                    pos[j][0] += ux * push; pos[j][1] += uy * push
                    moved = True
        for p in pos:
            p[0] = min(max(p[0], r + 1), w - r - 1)
            p[1] = min(max(p[1], r + 1), h - r - 1)
        if not moved:
            break
    return pos


def world_map(pins, w, h, r=9.5):
    """pins: (number, lon, lat, colour). Returns an inline <svg> string."""
    out = [f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg">'
           f'<rect width="{w}" height="{h}" fill="#cde3ee"/>']
    for feature in json.loads(LAND.read_text())["features"]:
        geom = feature["geometry"]
        polys = [geom["coordinates"]] if geom["type"] == "Polygon" else geom["coordinates"]
        for poly in polys:
            ring = poly[0]
            if max(p[1] for p in ring) < SOUTH:
                continue
            pts = " ".join("%.1f,%.1f" % project(lon, lat, w, h) for lon, lat in ring)
            out.append(f'<polygon points="{pts}" fill="#efe4c4" stroke="#9c9478" stroke-width=".6"/>')
    true_pos = [project(lon, lat, w, h) for _, lon, lat, _ in pins]
    shown = spread(true_pos, r, w, h)
    for (x0, y0), (x, y) in zip(true_pos, shown):
        out.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="#333" stroke-width="1"/>'
                   f'<circle cx="{x0:.1f}" cy="{y0:.1f}" r="2" fill="#333"/>')
    for (n, _, _, colour), (x, y) in zip(pins, shown):
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{colour}" stroke="#fff" stroke-width="1.6"/>'
                   f'<text x="{x:.1f}" y="{y + 4.3:.1f}" text-anchor="middle" font-family="Inter, DejaVu Sans" '
                   f'font-size="12" font-weight="800" fill="#fff">{n}</text>')
    out.append("</svg>")
    return "".join(out)
