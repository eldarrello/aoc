p = 'roygbv'
cs = {}
d = -1
for r in open('input.txt').read():
    cs[r] = 0 if r not in cs else cs[r] + 1
    while p[d % 6] != r:
        d += 1
    d += 1
print("Part 1:", d)
d = 6
z = 0
for i in range(0, -6, -1):
    if p[i] in cs:
        d += cs[p[i]] * 6 + z
        z = 5
    else:
        if z > 0:
            z -= 1
print("Part 2:", d)

