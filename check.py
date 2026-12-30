"""Checks every diagram in diagrams.txt, and that the picture venn-7.svg shows the first one.

Needs Python 3.8 or newer and nothing else. PROOF.md explains why these tests are enough.
Run:  python check.py
"""
import re
from collections import Counter
from functools import cmp_to_key
from pathlib import Path

HERE = Path(__file__).resolve().parent


def need(condition, message):
    if not condition:
        raise SystemExit("WRONG: " + message)


def ones(x):
    return bin(x).count("1")


def turn(x, k):
    """Rename curve i to curve i + k (mod 7) in the region label x."""
    return ((x << k) | (x >> (7 - k))) & 127


def orbits(step, items):
    """The cycles of the one-to-one map `step`."""
    left, result = set(items), []
    while left:
        start = x = left.pop()
        cycle = [start]
        while step(x) != start:
            x = step(x)
            left.remove(x)
            cycle.append(x)
        result.append(cycle)
    return result


def can_be_split(p):
    """p: the regions around a point, in cyclic order. A cut makes two regions neighbours
    that were not neighbours before. This works only if they differ in exactly one curve."""
    m = len(p)
    return any(ones(p[i] ^ p[j]) == 1
               for i in range(m) for j in range(i + 2, m) if (i, j) != (0, m - 1))


def check(numbers, rigid=True):
    need(len(numbers) == 42, "a diagram needs 42 numbers")
    need(all(0 <= x <= 127 for x in numbers), "region labels go from 0 to 127")
    rows = [numbers[0:14], numbers[14:28], numbers[28:42]]
    points = [[turn(x, k) for x in row] for row in rows for k in range(7)]

    # A step (x, y) goes from region x to the next region y around a meeting point.
    after = {}
    for p in points:
        need(len(set(p)) == 14, "a region occurs twice around one point")
        for i in range(14):
            x, y, z = p[i], p[(i + 1) % 14], p[(i + 2) % 14]
            need(ones(x ^ y) == 1, "neighbouring regions must differ in one curve")
            need((x, y) not in after, "a step is used twice")
            after[x, y] = (y, z)
        colours = Counter(p[i] ^ p[(i + 1) % 14] for i in range(14))
        need(sorted(colours.values()) == [2] * 7, "a curve does not pass exactly once")
    need(all((y, x) in after for x, y in after), "an arc has only one side")

    # The regions, and Euler's formula.
    regions = orbits(lambda s: after[s[1], s[0]], after)
    need(len(regions) == 128, "there must be 128 regions")
    need({c[0][0] for c in regions} == set(range(128)), "a label is missing")
    arcs = len(after) // 2
    seen, queue = {0}, [0]
    for x in queue:
        for y in (x ^ (1 << k) for k in range(7)):
            if (x, y) in after and y not in seen:
                seen.add(y)
                queue.append(y)
    need(len(seen) == 128, "the drawing is not in one piece")
    need(len(points) - arcs + len(regions) == 2, "the surface is not a sphere")

    # Each curve must be one closed line that visits all 21 points once.
    for k in range(7):
        def along(s):
            t = after[s]
            while t[0] ^ t[1] != 1 << k:
                t = after[t]
            return t[1], t[0]
        loops = orbits(along, [s for s in after if s[0] ^ s[1] == 1 << k])
        need([len(c) for c in loops] == [21, 21], "a curve is not one closed line")

    # Rigid: no point can be split.
    if rigid:
        need(not any(can_be_split(p) for p in points), "a point can be split")
    return points, after


def fingerprint(after):
    """The same for two diagrams exactly if their drawings are the same when all curves
    have the same colour, whatever the outer region, and left or right."""
    before = {t: s for s, t in after.items()}
    best = None
    for mirror in (False, True):
        for first in after:
            number, order, code = {first[0]: 0}, [first], []
            for u, w0 in order:
                w = w0
                while True:
                    if w not in number:
                        number[w] = len(number)
                        order.append((w, u))
                    code.append(number[w])
                    w = before[u, w][0] if mirror else after[w, u][1]
                    if w == w0:
                        break
                code.append(-1)
            if best is None or code < best:
                best = code
    return tuple(best)


def check_picture(path, points):
    """Works with the drawn lines only, in whole numbers (thousandths of a unit).
    `points` are the 21 lists of regions of the diagram that the picture must show."""
    curves = []
    for d in re.findall(r'<path id="curve-\d+" d="([^"]*)"', path.read_text()):
        need(re.fullmatch(r"M( -?[\d.]+,-?[\d.]+)+ Z", d), "a drawn curve is not closed")
        pts = [tuple(int(round(1000 * float(t))) for t in pair.split(","))
               for pair in re.findall(r"-?[\d.]+,-?[\d.]+", d)]
        if pts[0] == pts[-1]:
            pts.pop()
        curves.append(pts)
    need(len(curves) == 7, "the picture must have 7 curves")
    owners = {}
    for i, c in enumerate(curves):
        need(len(set(c)) == len(c), "a drawn curve visits a corner twice")
        for p in c:
            owners.setdefault(p, []).append(i)
    meeting = {p for p, o in owners.items() if len(o) > 1}
    need(len(meeting) == 21 and all(len(owners[p]) == 7 for p in meeting),
         "the picture must have 21 points with 7 curves each")

    # No two drawn segments may touch except at a common end.
    segments = sorted((min(a, b), max(a, b)) for c in curves
                      for a, b in zip(c, c[1:] + c[:1]))

    def side(a, b, p):
        v = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
        return (v > 0) - (v < 0)

    def on(a, b, p):
        return (side(a, b, p) == 0 and min(a[0], b[0]) <= p[0] <= max(a[0], b[0])
                and min(a[1], b[1]) <= p[1] <= max(a[1], b[1]))

    for i, (a, b) in enumerate(segments):
        for c, d in segments[i + 1:]:
            if c[0] > b[0]:
                break
            if max(c[1], d[1]) < min(a[1], b[1]) or min(c[1], d[1]) > max(a[1], b[1]):
                continue
            common = {a, b} & {c, d}
            if common:
                need(len(common) == 1, "a segment is drawn twice")
                e, = common
                p = a if b == e else b
                q = c if d == e else d
                need(not on(a, b, q) and not on(c, d, p), "two segments overlap")
            else:
                need(not (on(a, b, c) or on(a, b, d) or on(c, d, a) or on(c, d, b))
                     and not (side(a, b, c) != side(a, b, d)
                              and side(c, d, a) != side(c, d, b)),
                     "two curves meet at an extra place")

    # 21 points and 147 arcs in one piece give 128 regions. Find the label on both
    # sides of the middle of every arc by counting crossings with a ray.
    def inside(c, x, y):
        odd = False
        for (x1, y1), (x2, y2) in zip(c, c[1:] + c[:1]):
            if (2000 * y1 > y) != (2000 * y2 > y):
                v = (x - 2000 * x1) * (y2 - y1) - (y - 2000 * y1) * (x2 - x1)
                need(v != 0, "a test point lies on a curve")
                odd ^= (v > 0) == (y2 > y1)
        return odd

    labels, rays = set(), {p: [] for p in meeting}
    for c in curves:
        size = len(c)
        cuts = [i for i, p in enumerate(c) if p in meeting]
        for i, j in zip(cuts, cuts[1:] + [cuts[0] + size]):
            m = (i + j) // 2
            (x1, y1), (x2, y2) = c[m % size], c[(m + 1) % size]
            sides = []
            for s in (1, -1):
                x = 1000 * (x1 + x2) - s * (y2 - y1)
                y = 1000 * (y1 + y2) + s * (x2 - x1)
                sides.append(sum(1 << k for k, other in enumerate(curves)
                                 if inside(other, x, y)))
            labels.update(sides)
            # At both ends of the arc: its direction, and the region on its first side.
            for end, near, region in ((c[i % size], c[(i + 1) % size], sides[0]),
                                      (c[j % size], c[(j - 1) % size], sides[1])):
                rays[end].append((near[0] - end[0], near[1] - end[1], region))
    need(len(labels) == 128, "the picture does not show all 128 regions")

    # The regions around every drawn point must be those of the diagram.
    def by_angle(a, b):
        half_a, half_b = (a[1], a[0]) < (0, 0), (b[1], b[0]) < (0, 0)
        if half_a != half_b:
            return half_a - half_b
        cross = a[0] * b[1] - a[1] * b[0]
        need(cross != 0, "two arcs leave a point in the same direction")
        return -1 if cross > 0 else 1

    def from_smallest(p):
        i = p.index(min(p))
        return tuple(p[i:] + p[:i])

    drawn = [[r[2] for r in sorted(around, key=cmp_to_key(by_angle))]
             for around in rays.values()]
    wanted = {from_smallest(p) for p in points}
    need({from_smallest(p) for p in drawn} == wanted
         or {from_smallest(p[::-1]) for p in drawn} == wanted,
         "the picture does not show the first diagram")


if __name__ == "__main__":
    lines = (HERE / "diagrams.txt").read_text().splitlines()
    need(len(lines) == 38, "diagrams.txt must have 38 lines")
    prints, first = set(), None
    for number, line in enumerate(lines, 1):
        points, after = check([int(t) for t in line.split()])
        first = first or points
        prints.add(fingerprint(after))
        print("diagram", number, "OK: 7 curves, 21 points, 147 arcs, 128 regions, rigid")
    need(len(prints) == len(lines), "two diagrams are the same")
    print(len(lines), "diagrams, all different, even if all curves get the same colour")
    check_picture(HERE / "venn-7.svg", first)
    print("picture OK: 7 curves, 21 points, 128 regions, the same as diagram 1")
    print("ALL CHECKS PASSED")
