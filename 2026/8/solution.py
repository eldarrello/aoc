def char_at(seed, pos):
    m = len(seed)
    p = pos - 1

    while p >= m:
        # Find the smallest N where:
        # m + N*(N+1)//2 > p

        lo, hi = 1, 1

        # Find an upper bound
        while m + hi * (hi + 1) // 2 <= p:
            hi *= 2

        # Binary search
        while lo < hi:
            mid = (lo + hi) // 2

            if m + mid * (mid + 1) // 2 > p:
                hi = mid
            else:
                lo = mid + 1
        n = lo

        # Length before extension step n
        old_length = m + n * (n - 1) // 2

        # Trace the character back to its source
        p = 2 * n - 2 - (p - old_length)

    return seed[p]
def get_password(seed, start, length):
    return ''.join(
        char_at(seed, start + i)
        for i in range(length)
    )
s = open('input.txt').read().splitlines()
seed = s[0].split()[-1]
start = int(s[1].split()[-1])
length = int(s[2].split()[-1])
print("Part 1:", get_password(seed, start, length))
print("Part 2:", get_password(seed, 100000000000000 + start, length))

