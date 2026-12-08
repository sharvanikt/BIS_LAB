import math
import random
from concurrent.futures import ProcessPoolExecutor


villages = [(1, 2), (2, 8), (5, 9), (9, 7), (8, 1), (4, 4)]


def fitness(p):
    return max(math.dist(p, v) for v in villages)


ROWS, COLS = 6, 6          
ITERATIONS = 100
LOW, HIGH = 0.0, 10.0

def neighbours(grid, i):
    
    r, c = divmod(i, COLS)
    return [grid[((r + dr) % ROWS) * COLS + (c + dc) % COLS]
            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1))]

def update_cell(task):
    cell, nbrs, iteration, index = task
    rng = random.Random(f"{iteration}-{index}")
    best = min(nbrs, key=fitness)
    noise = 1.0 * (1 - iteration / ITERATIONS) + 0.01
    new = tuple(
        max(LOW, min(HIGH, x + rng.random() * (b - x) + rng.gauss(0, noise)))
        for x, b in zip(cell, best))
    return new if fitness(new) < fitness(cell) else cell

def main():
    rng = random.Random(4)
    grid = [(rng.uniform(LOW, HIGH), rng.uniform(LOW, HIGH))
            for _ in range(ROWS * COLS)]

    with ProcessPoolExecutor() as pool:
        for t in range(1, ITERATIONS + 1):
            tasks = [(grid[i], neighbours(grid, i), t, i)
                     for i in range(len(grid))]
            
            grid = list(pool.map(update_cell, tasks, chunksize=9))
            if t % 20 == 0:
                radius = fitness(min(grid, key=fitness))
                print(f"Iteration {t:3d}: coverage radius = {radius:.4f} km")

    best = min(grid, key=fitness)
    print(f"\nBest tower location : ({best[0]:.3f}, {best[1]:.3f})")
    print(f"Minimum coverage radius : {fitness(best):.3f} km")

if __name__ == "__main__":
    main()
