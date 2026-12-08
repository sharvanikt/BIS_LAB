import math
import random

random.seed(11)

VOLUME = 500          


def fitness(r):
    return 2 * math.pi * r * r + 2 * VOLUME / r


NESTS = 15
PA = 0.25             # probability of discovery
ITERATIONS = 200
LOW, HIGH = 1.0, 10.0

def clip(r):
    return max(LOW, min(HIGH, r))

def levy_flight(beta=1.5):
    
    sigma = (math.gamma(1 + beta) * math.sin(math.pi * beta / 2) /
             (math.gamma((1 + beta) / 2) * beta *
              2 ** ((beta - 1) / 2))) ** (1 / beta)
    u = random.gauss(0, sigma)
    v = random.gauss(0, 1)
    return u / abs(v) ** (1 / beta)

nests = [random.uniform(LOW, HIGH) for _ in range(NESTS)]
best = min(nests, key=fitness)

for iteration in range(1, ITERATIONS + 1):
    
    for i in range(NESTS):
        step = 0.1 * levy_flight() * (nests[i] - best)
        new = clip(nests[i] + step * random.gauss(0, 1))
        j = random.randrange(NESTS)
        if fitness(new) < fitness(nests[j]):
            nests[j] = new

    
    nests.sort(key=fitness)
    for i in range(NESTS - int(PA * NESTS), NESTS):
        nests[i] = random.uniform(LOW, HIGH)

    best = min(nests + [best], key=fitness)

    if iteration % 40 == 0:
        print(f"Iteration {iteration:3d}: area = {fitness(best):.4f} cm^2")

print(f"\nBest radius          : {best:.3f} cm")
print(f"Corresponding height : {VOLUME / (math.pi * best * best):.3f} cm")
print(f"Minimum surface area : {fitness(best):.3f} cm^2")
