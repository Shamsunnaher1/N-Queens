import random

def fitness(chromosome):
    n = len(chromosome)
    attacks = 0
    for i in range(n):
        for j in range(i + 1, n):
            if chromosome[i] == chromosome[j] or abs(chromosome[i] - chromosome[j]) == j - i:
                attacks += 1
    return 1 / (1 + attacks)

def create_chromosome(n):
    chromosome = list(range(n))
    random.shuffle(chromosome)
    return chromosome

def crossover(parent1, parent2):
    n = len(parent1)
    point = random.randint(0, n - 1)
    child = parent1[:point] + [x for x in parent2 if x not in parent1[:point]]
    return child

def mutate(chromosome):
    n = len(chromosome)
    i, j = random.sample(range(n), 2)
    chromosome[i], chromosome[j] = chromosome[j], chromosome[i]

def genetic_algorithm(n, population_size=100, generations=1000):
    population = [create_chromosome(n) for _ in range(population_size)]
    
    for gen in range(generations):
        population = sorted(population, key=fitness, reverse=True)
        if fitness(population[0]) == 1.0:
            print(f"Solution found in generation {gen}:")
            return population[0]
        
        next_gen = population[:10]
        while len(next_gen) < population_size:
            parent1, parent2 = random.choices(population[:50], k=2)
            child = crossover(parent1, parent2)
            if random.random() < 0.2:
                mutate(child)
            next_gen.append(child)
        population = next_gen
    print("No perfect solution found")
    return population[0]

def print_board(solution):
    n = len(solution)
    for row in range(n):
        line = ""
        for col in range(n):
            if solution[col] == row:
                line += " Q "
            else:
                line += " . "
        print(line)
        
n = int(input("Enter number of queens: "))
solution = genetic_algorithm(n)
print("\nBoard Configuration:")
print_board(solution)
