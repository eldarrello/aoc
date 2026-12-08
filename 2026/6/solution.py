s = open('input.txt').read().splitlines()
m = {}
for l in s:
    a, b = l.split('-')
    bs = b.split(',')
    if a not in m:
        m[a] = set(bs)
    else:
        m[a] |= set(bs)
    for b in bs:
        if b not in m:
            m[b] = set([a])
        else:
            m[b].add(a)
corners = []
for k, v in m.items():
    if len(v) == 2:
        corners.append(k)
cur = corners[0]
xy = {}
xy[(0, 0)] = cur
visited = set([cur])
for x in range(1, 41):  # insight #41x41 grid
    for p in m[cur]:
        if len(m[p]) < 4 and p not in visited:
            xy[(x, 0)] = p
            cur = p
            visited.add(p)
            break
cur = corners[0]
for y in range(1, 41):
    for p in m[cur]:
        if len(m[p]) < 4 and p not in visited:
            xy[(0, y)] = p
            cur = p
            visited.add(p)
            break
src = [0,0,0]
for y in range(1, 41):
    cur = xy[0, y]
    for x in range(1, 41):
        for p in m[cur]:
            if xy[(x, y - 1)] in m[p] and xy[(x - 1, y)] in m[p] and p not in visited:
                xy[(x, y)] = p
                if p in ['1', '2', '3']:
                    src[int(p) - 1] = (x, y)
                if p == '2026':
                    target = (x, y)
                cur = p
                visited.add(p)
                break
print("Part 1:", xy[(20, 20)])

ORIENTATIONS = [
    lambda x, y: (x, y),    # 0° rotation
    lambda x, y: (-y, x),   # 90° CCW rotation
    lambda x, y: (-x, -y),  # 180° rotation
    lambda x, y: (y, -x),   # 270° CCW rotation
    lambda x, y: (-x, y),   # Horizontal flip
    lambda x, y: (x, -y),   # Vertical flip
]

dst = [(47, 30), (29, 59), (56, 35)]
x0, y0 = src[0]
u0, v0 = dst[0]

for orient in ORIENTATIONS:
    rx0, ry0 = orient(x0, y0)
    tx, ty = u0 - rx0, v0 - ry0

    if all((orient(x, y)[0] + tx, orient(x, y)[1] + ty) == (u, v)
           for (x, y), (u, v) in zip(src[1:], dst[1:])):
        rx, ry = orient(*target)
        print("Part 2: {},{}".format(rx + tx, ry + ty))
        break
