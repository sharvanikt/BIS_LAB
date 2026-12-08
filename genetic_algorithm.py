import random

random.seed(7)


def fitness(x):
    return -x * x + 60 * x - 500


POP_SIZE = 20
CHROMOSOME_LENGTH = 6         
CROSSOVER_RATE = 0.8
MUTATION_RATE = 0.1
GENERATIONS = 50

def decode(chromosome):
    return int("".join(map(str, chromosome)), 2)

def score(chromosome):
    return fitness(decode(chromosome))

def selection(population):
    # Tournament selection
    return max(random.sample(population, 3), key=score)

def crossover(p1, p2):
    if random.random() < CROSSOVER_RATE:
        point = random.randint(1, CHROMOSOME_LENGTH - 1)
        return p1[:point] + p2[point:], p2[:point] + p1[point:]
    return p1[:], p2[:]

def mutate(chromosome):
    return [1 - bit if random.random() < MUTATION_RATE else bit
            for bit in chromosome]


population = [[random.randint(0, 1) for _ in range(CHROMOSOME_LENGTH)]
              for _ in range(POP_SIZE)]
best = max(population, key=score)

for generation in range(1, GENERATIONS + 1):
    new_population = [best[:]]                 
    while len(new_population) < POP_SIZE:
        c1, c2 = crossover(selection(population), selection(population))
        new_population += [mutate(c1), mutate(c2)]
    population = new_population[:POP_SIZE]
    best = max(population + [best], key=score)

    if generation % 10 == 0:
        print(f"Generation {generation:2d}: x = {decode(best):2d}, "
              f"profit = {score(best)}")

print("\nBest chromosome :", "".join(map(str, best)))
print("Cakes per day   :", decode(best))
print("Maximum profit  : Rs.", score(best))
