def apply(v, c):
    if c == 'oct': return int(oct(v)[2:])
    if c == 'bksp': return v // 10
    if '->' in c: return int(str(v).replace(*c.split('->')))
    return v * int(c[1:]) if '*' in c else v // int(c[1:]) if '/' in c else int(f"{v}{c}")
def solve(n):
    combs = {0}
    for _ in range(n):
        nxt = {res for b in bs for v in combs if (res := apply(v, b)) < 10000}
        if combs == nxt: break
        combs = nxt
    return sum(combs)
bs = open('input.txt').read().translate(str.maketrans('', '', '[]')).split()
print(f"Part 1: {solve(3)}\nPart 2: {solve(50)}")