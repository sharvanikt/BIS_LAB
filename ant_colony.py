import math
import random

random.seed(5)


places = {
    "Depot": (0, 0), "Area A": (2, 6), "Area B": (5, 8), "Area C": (9, 7),
    "Area D": (10, 3), "Area E": (7, 1), "Area F": (4, 3), "Area G": (1, 3),
}
names = list(places)
n = len(names)
dist = [[math.dist(places[a], places[b]) for b in names] for a in names]


ANTS = 10
ITERATIONS = 50
ALPHA, BETA = 1.0, 3.0          
RHO, Q = 0.5, 100.0             
pheromone = [[1.0] * n for _ in range(n)]

def construct_tour():
    tour = [0]                                  
    unvisited = list(range(1, n))
    while unvisited:
        i = tour[-1]
        weights = [pheromone[i][j] ** ALPHA * (1 / dist[i][j]) ** BETA
                   for j in unvisited]
        nxt = random.choices(unvisited, weights=weights)[0]
        tour.append(nxt)
        unvisited.remove(nxt)
    return tour + [0]                           

def tour_length(tour):
    return sum(dist[a][b] for a, b in zip(tour, tour[1:]))

best_tour, best_length = None, float("inf")

for iteration in range(1, ITERATIONS + 1):
    tours = [construct_tour() for _ in range(ANTS)]

    # Evaporation
    pheromone = [[(1 - RHO) * t for t in row] for row in pheromone]

    # Deposit
    for tour in tours:
        length = tour_length(tour)
        for a, b in zip(tour, tour[1:]):
            pheromone[a][b] += Q / length
            pheromone[b][a] += Q / length
        if length < best_length:
            best_tour, best_length = tour, length

    if iteration % 10 == 0:
        print(f"Iteration {iteration:2d}: best length = {best_length:.2f} km")

print("\nShortest route:")
print(" -> ".join(names[i] for i in best_tour[:5]), "->")
print(" -> ".join(names[i] for i in best_tour[5:]))
print(f"Total distance: {best_length:.2f} km")
