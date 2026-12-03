s = open('input.txt').read().splitlines()
w = len(s[0])
h = len(s)
c1 = 0
c2 = 0
for y in range(h):
    for x in range(w):
        if s[y][x] == '#':
            for d in range(1, min(w - x, h - y)):
                if s[y][x + d] == s[y + d][x] == s[y + d][x + d] == s[y][x]:
                    c1 += 1
            for dy in range(1, min(x + 1, h - y)):
                for dx in range(1, min(w - x, h - y - dy)):
                    if s[y + dy][x + dx] == s[y + dy + dx][x + dx - dy] == s[y + dx][x - dy] == s[y][x]:
                        c2 += 1
print("Part 1:", c1)
print("Part 2:", c1 + c2)

