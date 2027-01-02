"""World picture of where the hospital list is strong and thin. Static SVG that GitHub can show.
Country outlines: Natural Earth (public domain) through the world-atlas npm package.
usage: python3 draw_map.py <countries-110m.json> <hospitals folder>"""
import json, csv, sys, os, math, collections
import country_converter as coco
topo = json.load(open(sys.argv[1])); root = sys.argv[2]
base = list(csv.DictReader(open(os.path.join(root, 'data/base_hospitals.csv'), encoding='utf-8')))
prof = list(csv.DictReader(open(os.path.join(root, 'data/hospitals40.csv'), encoding='utf-8')))
n = collections.Counter(b['iso2'] for b in base)
sx, sy = topo['transform']['scale']; tx, ty = topo['transform']['translate']
arcs = []
for a in topo['arcs']:
    x = y = 0; p = []
    for dx, dy in a: x += dx; y += dy; p.append((x*sx+tx, y*sy+ty))
    arcs.append(p)
W, MAPH, TOP = 1080, 500, 92
def P(lon, lat): return round((lon+180)/360*(W-40)+20, 1), round(TOP + (84-lat)/(84+56)*MAPH, 1)
def ring(ids):
    pts = []
    for i in ids:
        q = arcs[i] if i >= 0 else arcs[~i][::-1]
        pts += q[1:] if pts else q
    return pts
def path(polys):
    d = ''
    for poly in polys:
        for r in poly:
            pts = ring(r)
            if max(abs(pts[i][0]-pts[i-1][0]) for i in range(1, len(pts))) > 180:   # crosses the date line
                pts = [(x-360 if x > 0 else x, y) for x, y in pts]
                if sum(x for x, y in pts) / len(pts) < -180: pts = [(x+360, y) for x, y in pts]
                pts = [(min(max(x, -180), 180), y) for x, y in pts]
            d += 'M' + 'L'.join('%s %s' % P(x, max(y, -56)) for x, y in pts) + 'Z'
    return d
STEPS = [(1, 4, '#b9dbe0'), (5, 24, '#7fbcc5'), (25, 99, '#3f929f'), (100, 9999, '#0b5563')]
NONE = '#ffffff'
col = lambda k: next((c for a, b, c in STEPS if a <= k <= b), NONE)
G = topo['objects']['countries']['geometries']
iso = coco.convert([int(g['id']) if g.get('id') else g['properties']['name'] for g in G], to='ISO2', not_found='')
iso = [iso] if isinstance(iso, str) else iso
FIXN = {'Kosovo': 'XK', 'N. Cyprus': 'CY', 'Somaliland': 'SO'}
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 820" font-family="Segoe UI,Helvetica,Arial,sans-serif" role="img" aria-label="World map of the hospital list. {len(base):,} hospitals in {len(n)} countries. Strongest in China, the United States, Japan, India, Brazil, Russia and Poland. Thin in central and west Africa, central Asia, the Caribbean and the Pacific.">',
     f'<rect width="{W}" height="820" rx="18" fill="#eef3f4"/>',
     f'<text x="30" y="44" font-size="25" font-weight="700" fill="#12303a">Where the hospital list is strong, and where it is thin</text>',
     f'<text x="30" y="70" font-size="15.5" fill="#3d545c">{len(base):,} hospitals in {len(n)} countries. Darker means more hospitals on our list, not more hospitals in the country.</text>']
for g, c in zip(G, iso):
    if g['properties']['name'] == 'Antarctica' or 'arcs' not in g: continue
    c = FIXN.get(g['properties']['name'], c); polys = [g['arcs']] if g['type'] == 'Polygon' else g['arcs']
    k = n.get(c, 0)
    o.append(f'<path d="{path(polys)}" fill="{col(k)}" stroke="#8fa3aa" stroke-width=".5"><title>{g["properties"]["name"]}: {k} on the list</title></path>')
for p in prof:
    x, y = P(float(p['lon']), float(p['lat']))
    o.append(f'<circle cx="{x}" cy="{y}" r="5" fill="#d9541e" stroke="#fff" stroke-width="1.8"><title>{p["name"].replace("&", "and")}, {p["city"]}</title></circle>')
y0 = TOP + MAPH + 22
x = 30
for c, t in [(NONE, 'None yet')] + [(c, f'{a} to {b}' if b < 9999 else f'{a} or more') for a, b, c in STEPS]:
    o.append(f'<rect x="{x}" y="{y0-13}" width="22" height="16" rx="3" fill="{c}" stroke="#8fa3aa" stroke-width=".6"/><text x="{x+29}" y="{y0}" font-size="14.5" fill="#12303a">{t}</text>'); x += 128
o.append(f'<circle cx="{x+16}" cy="{y0-5}" r="5.5" fill="#d9541e" stroke="#fff" stroke-width="1.8"/><text x="{x+29}" y="{y0}" font-size="14.5" fill="#12303a">One of the 40 full profiles</text>')
# bars by region
o.append(f'<text x="30" y="{y0+34}" font-size="14.5" fill="#3d545c">By region: number of hospitals, and in how many countries</text>')
reg = collections.Counter(b['region'] for b in base); nc = {r: len({b['iso2'] for b in base if b['region'] == r}) for r in reg}
rows = reg.most_common(); mx = rows[0][1]
for i, (r, k) in enumerate(rows):
    cx = 30 + (i % 3) * 345; cy = y0 + 62 + (i // 3) * 50
    o.append(f'<text x="{cx}" y="{cy}" font-size="14.5" fill="#12303a">{r}</text><text x="{cx+318}" y="{cy}" font-size="14.5" font-weight="700" text-anchor="end" fill="#12303a">{k:,} <tspan font-weight="400" fill="#3d545c">in {nc[r]}</tspan></text><rect x="{cx}" y="{cy+7}" width="{round(318*k/mx)}" height="8" rx="4" fill="#0a6c7c"/>')
o.append('</svg>')
open(os.path.join(root, 'coverage.svg'), 'w', encoding='utf-8').write('\n'.join(o))
have = {c for c in n}; shown = {FIXN.get(g['properties']['name'], c) for g, c in zip(G, iso)}
print('countries with none on the map:', sorted(g['properties']['name'] for g, c in zip(G, iso) if FIXN.get(g['properties']['name'], c) not in have))
