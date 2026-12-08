def point(name):
    return (Real(name + "_x"), Real(name + "_y"))

from z3.z3 import *
solver = Solver()
s = open('input.txt').read().splitlines()
for l in s:
    ws = l.split()
    if len(ws) == 4:
        px, py = map(int, ws[3].split(','))
        x, y = point(ws[0])
        solver.add(x == px)
        solver.add(y == py)
    elif len(ws) == 5:
        dx, dy = map(int, ws[2].split(','))
        ax, ay = point(ws[0])
        bx, by = point(ws[4])
        solver.add(ax == bx + dx)
        solver.add(ay == by + dy)
    elif len(ws) == 6:
        ax, ay = point(ws[0])
        bx, by = point(ws[3])
        cx, cy = point(ws[5])
        solver.add(2 * ax == bx + cx)
        solver.add(2 * ay == by + cy)

solver.check()
model = solver.model()
print("Part 1:", model.eval(Real("SHOVEL_x")), model.eval(Real("SHOVEL_y")))
print("Part 2:", model.eval(Real("X_x")), model.eval(Real("X_y")))
