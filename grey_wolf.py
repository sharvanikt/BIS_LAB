import random

random.seed(2)


area = [6, 8, 10, 12, 15, 18]
price = [35, 44, 56, 65, 80, 95]


def fitness(w):
    m, c = w
    return sum((m * x + c - y) ** 2 for x, y in zip(area, price)) / len(area)

# Parameters
WOLVES = 30
ITERATIONS = 200
LOW, HIGH = -20, 20

wolves = [[random.uniform(LOW, HIGH) for _ in range(2)]
          for _ in range(WOLVES)]
leaders = []

for iteration in range(ITERATIONS):
   
    leaders = sorted(leaders + [w[:] for w in wolves], key=fitness)[:3]
    a = 2 - 2 * iteration / ITERATIONS          

    for wolf in wolves:
        for d in range(2):
            estimates = []
            for leader in leaders:
                A = 2 * a * random.random() - a
                C = 2 * random.random()
                D = abs(C * leader[d] - wolf[d])
                estimates.append(leader[d] - A * D)
            wolf[d] = max(LOW, min(HIGH, sum(estimates) / 3))

    if (iteration + 1) % 40 == 0:
        print(f"Iteration {iteration + 1:3d}: MSE = {fitness(leaders[0]):.4f}")

m, c = leaders[0]
print(f"\nBest line : price = {m:.3f} * area + {c:.3f}")
print(f"Minimum MSE : {fitness(leaders[0]):.4f}")
print(f"Predicted price for 1400 sq.ft : Rs. {m * 14 + c:.2f} lakh")
