def count(s):
    c1 = 0
    for l in s:
        for c in range(1, len(l)):
            for i in range(c):
                d = set()
                for k in range(i, len(l), c):
                    if l[k] != '?':
                        d.add(l[k])
                if len(d) > 1:
                    break
            else:
                break
        else:
            c = len(l)
        c1 += c
    return c1
print("Part 1:", count(open('input.txt').read().splitlines()))
print("Part 2:", count([open('input.txt').read().replace('\n', '').replace('\r', '')]))

