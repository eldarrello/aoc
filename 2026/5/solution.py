def apply(value, command):
    if command == 'oct':
        return int(oct(value)[2:])
    if command == 'bksp':
        return 0 if value < 10 else int(str(value)[:-1])
    if '->' in command:
        a, b = command.split('->')
        return int(str(value).replace(a, b))
    if '*' in command:
        return value * int(command[1])
    if '/' in command:
        return value // int(command[1])
    else:
        return int(str(value) + command)
def eval(count):
    combs = set([0])
    for _ in range(count):
        next_combs = set()
        for button in bs:
            for value in combs:
                next_value = apply(value, button)
                if next_value < 10000:
                    next_combs.add(next_value)
        if len(combs) == len(next_combs):
            break
        combs = next_combs
    return sum(combs)
bs = open('input.txt').read().replace('[', '').replace(']', '').split()
print("Part 1:", eval(3))
print("Part 2:", eval(50))

