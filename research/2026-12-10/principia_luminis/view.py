"""Reproducible SVG of three exact conditional probability tables."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from probe import source, Table


def conditional(records):
    counts = Counter(records)
    totals = Counter(i for i, _ in records)
    return [[F(counts[i, j], totals[i]) for j in range(16)] for i in range(16)]


def shared_bit(k):
    m = 16**k
    t = Table(m)
    low = Counter()
    for i, j in product(range(m), repeat=2):
        if (i ^ j) < m//2:
            t.add(i, j)
            low[i % (m//16), j % (m//16)] += 1
    if t.score() != F(1, (m-1)**2) or len(low) != (m//16)**2 or set(low.values()) != {128}:
        raise AssertionError("shared bit comparison")
    if k == 1 and t.spectral() != t.score():
        raise AssertionError("Walsh check")


stops = [(F(0), "eff4f6"), (F(1, 16), "5ec4b3"),
         (F(1, 8), "187597"), (F(1), "142d57")]


def color(value):
    for (x, c), (y, d) in zip(stops, stops[1:]):
        if x <= value <= y:
            u = (value-x)/(y-x)
            rgb = [round((1-u)*int(c[j:j+2], 16)+u*int(d[j:j+2], 16)) for j in (0, 2, 4)]
            return "#" + "".join(f"{v:02x}" for v in rgb)
    raise ValueError(value)


def svg():
    shared_bit(1)
    shared_bit(2)
    data, _, _ = source(8191, 3)
    native = [(f % 16, w % 16) for f, w in data]
    partial = [(i, j) for i, j in product(range(16), repeat=2) if (i ^ j) < 8]
    lock = [(i, i) for i in range(16)]
    panels = [("Selected BBP", "8,191 literal clocks", native),
              ("One shared bit", "All 128 compatible pairs", partial),
              ("Complete lock", "Winding equals clock", lock)]
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1168" height="540" viewBox="0 0 1168 540">',
             '<title>Winding conditioned on the forced clock, at one hexadecimal digit</title>',
             '<desc>Each row sums to one. The selected table is diffuse, the one-bit control has two square blocks, and the locked table is diagonal.</desc>',
             '<rect width="1168" height="540" fill="white"/>',
             '<g font-family="DejaVu Sans,Arial,sans-serif" fill="#142d45">']
    def label(x, y, content, size=14, weight=400, anchor="start"):
        parts.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{content}</text>')
    label(35, 38, "What the clock reveals about the winding", 26, 700)
    label(35, 67, "Each row fixes a clock value. Columns give winding values. Every row sums to one.", 16)
    for idx, (name, note, records) in enumerate(panels):
        ox, oy = 65+380*idx, 144
        label(ox, 109, name, 20, 700)
        label(ox, 132, note, 15)
        paths = defaultdict(list)
        for i, row in enumerate(conditional(records)):
            label(ox-14, oy+i*19+14, f"{i:X}", 12, anchor="middle")
            label(ox+i*19+9, oy+321, f"{i:X}", 12, anchor="middle")
            for j, value in enumerate(row):
                paths[color(value)].append(f"M{ox+j*19} {oy+i*19}h18v18h-18Z")
        for key, val in paths.items():
            parts.append(f'<path fill="{key}" d="{"".join(val)}"/>')
    label(35, 509, "Conditional probability", 15, 700)
    for i, (p, c) in enumerate(stops):
        x = 247+i*111
        parts.append(f'<rect x="{x}" y="493" width="23" height="20" fill="#{c}"/>')
        label(x+31, 509, str(p), 14)
    label(731, 509, "Finite observations and comparison laws", 15)
    return "\n".join(parts+["</g>", "</svg>"])


if __name__ == "__main__":
    print(svg())
