def count(s):
    def period(l):
        return next((c for c in range(1, len(l))
            if all(len(set(l[i::c]) - {'?'}) <= 1 for i in range(c))), len(l))
    return sum(period(l) for l in s)
print("Part 1:", count(open('input.txt').read().splitlines()))
print("Part 2:", count([open('input.txt').read().replace('\n', '').replace('\r', '')]))

