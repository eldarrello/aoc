cs = {}
for l in open('input.txt').read().splitlines():
    i = int(l)
    cs[i] = 0 if i not in cs else cs[i] + 1
x = sorted([(v, k) for k, v in cs.items()])
print("Part 1:", x[-1][1] * x[-2][1] * x[-3][1])
print("Part 2:", x[0][1] * x[1][1] * x[2][1])
