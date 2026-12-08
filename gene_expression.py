import random

random.seed(4)


data = [(1, 3), (2, 14), (3, 39), (4, 84), (5, 155), (6, 258)]

FUNCTIONS = "+-*"
TERMINAL = "x"


POP_SIZE = 30
HEAD = 6
GENE_LENGTH = 2 * HEAD + 1         
CROSSOVER_RATE = 0.7
MUTATION_RATE = 0.08
GENERATIONS = 100

def random_gene():
    head = [random.choice(FUNCTIONS + TERMINAL) for _ in range(HEAD)]
    return head + [TERMINAL] * (GENE_LENGTH - HEAD)

def express(gene):
  
    nodes = [[gene[0]]]
    i, used = 0, 1
    while i < len(nodes):
        if nodes[i][0] in FUNCTIONS:
            for _ in range(2):
                child = [gene[used]]
                nodes[i].append(child)
                nodes.append(child)
                used += 1
        i += 1
    return nodes[0]

def to_formula(node):
    if node[0] == TERMINAL:
        return TERMINAL
    return f"({to_formula(node[1])} {node[0]} {to_formula(node[2])})"

def evaluate(node, x):
    if node[0] == TERMINAL:
        return x
    a, b = evaluate(node[1], x), evaluate(node[2], x)
    return a + b if node[0] == "+" else a - b if node[0] == "-" else a * b

def fitness(gene):
    tree = express(gene)
    error = sum(abs(evaluate(tree, x) - y) for x, y in data)
    return 1 / (1 + error)

def selection(population):
    return max(random.sample(population, 3), key=fitness)

def crossover(p1, p2):
    if random.random() < CROSSOVER_RATE:
        point = random.randint(1, GENE_LENGTH - 1)
        return p1[:point] + p2[point:]
    return p1[:]

def mutate(gene):
    for i in range(HEAD):          
        if random.random() < MUTATION_RATE:
            gene[i] = random.choice(FUNCTIONS + TERMINAL)
    return gene

population = [random_gene() for _ in range(POP_SIZE)]
best = max(population, key=fitness)

for generation in range(1, GENERATIONS + 1):
    population = [best[:]] + [
        mutate(crossover(selection(population), selection(population)))
        for _ in range(POP_SIZE - 1)]
    best = max(population, key=fitness)
    if generation % 10 == 0 or fitness(best) == 1:
        print(f"Generation {generation:3d}: fitness = {fitness(best):.4f}")
    if fitness(best) == 1:
        break

tree = express(best)
print("\nBest gene       :", "".join(best))
print("Expressed model : y =", to_formula(tree))
print("Prediction for x = 10 :", evaluate(tree, 10))
