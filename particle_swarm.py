import math
import random

random.seed(3)


stores = [(2, 3, 10), (8, 2, 6), (9, 8, 8), (3, 9, 5), (6, 5, 12)]


def fitness(p):
    return sum(w * math.hypot(p[0] - x, p[1] - y) for x, y, w in stores)


PARTICLES = 20
ITERATIONS = 100
W, C1, C2 = 0.7, 1.5, 1.5
LOW, HIGH = 0, 10

positions = [[random.uniform(LOW, HIGH) for _ in range(2)]
             for _ in range(PARTICLES)]
velocities = [[random.uniform(-1, 1) for _ in range(2)]
              for _ in range(PARTICLES)]
pbest = [p[:] for p in positions]
gbest = min(pbest, key=fitness)[:]

for iteration in range(1, ITERATIONS + 1):
    for i in range(PARTICLES):
        for d in range(2):
            r1, r2 = random.random(), random.random()
            velocities[i][d] = (W * velocities[i][d]
                                + C1 * r1 * (pbest[i][d] - positions[i][d])
                                + C2 * r2 * (gbest[d] - positions[i][d]))
            positions[i][d] += velocities[i][d]
            positions[i][d] = max(LOW, min(HIGH, positions[i][d]))

        if fitness(positions[i]) < fitness(pbest[i]):
            pbest[i] = positions[i][:]
            if fitness(pbest[i]) < fitness(gbest):
                gbest = pbest[i][:]

    if iteration % 20 == 0:
        print(f"Iteration {iteration:3d}: cost = {fitness(gbest):.4f}")

print(f"\nBest warehouse location : ({gbest[0]:.3f}, {gbest[1]:.3f})")
print(f"Minimum weighted distance : {fitness(gbest):.3f} km")
