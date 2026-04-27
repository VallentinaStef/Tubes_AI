import random
import math

# PARAMETER GA
POP_SIZE = 20
BIT_X1 = 8
BIT_X2 = 8
CHROM_LENGTH = BIT_X1 + BIT_X2

GENERATIONS = 50
Pc = 0.8   # Probabilitas crossover
Pm = 0.01  # Probabilitas mutasi

# DOMAIN
LOWER_BOUND = -10
UPPER_BOUND = 10


# ===============================
# FUNGSI MATEMATIKA (OBJECTIVE)
# ===============================
def objective_function(x1, x2):
    try:
        result = -(math.sin(x1) *
                   math.cos(x2) *
                   math.tan(x1 + x2) +
                   math.exp(1 - math.sqrt(x1**2 + x2**2)))
        return result
    except:
        return float('inf')


# ===============================
# INISIALISASI POPULASI
# ===============================
def generate_population():
    population = []
    for _ in range(POP_SIZE):
        chromosome = []
        for _ in range(CHROM_LENGTH):
            chromosome.append(random.randint(0, 1))
        population.append(chromosome)
    return population


# ===============================
# DECODE BINER → REAL
# ===============================
def decode(bits):
    decimal = 0
    for bit in bits:
        decimal = decimal * 2 + bit

    max_decimal = (2 ** len(bits)) - 1

    real_value = LOWER_BOUND + \
        (decimal / max_decimal) * \
        (UPPER_BOUND - LOWER_BOUND)

    return real_value


def decode_chromosome(chromosome):
    x1_bits = chromosome[:BIT_X1]
    x2_bits = chromosome[BIT_X1:]

    x1 = decode(x1_bits)
    x2 = decode(x2_bits)

    return x1, x2


# ===============================
# FITNESS FUNCTION
# ===============================
def fitness(chromosome):
    x1, x2 = decode_chromosome(chromosome)

    f = objective_function(x1, x2)

    return 1 / (1 + abs(f))


# ===============================
# ROULETTE SELECTION
# ===============================
def selection(population):

    fitness_values = [fitness(ch) for ch in population]

    total_fitness = sum(fitness_values)

    probabilities = [
        f / total_fitness
        for f in fitness_values
    ]

    cumulative = []
    total = 0

    for p in probabilities:
        total += p
        cumulative.append(total)

    new_population = []

    for _ in range(POP_SIZE):

        r = random.random()

        for i, c in enumerate(cumulative):
            if r <= c:
                new_population.append(
                    population[i][:]
                )
                break

    return new_population


# ===============================
# CROSSOVER
# ===============================
def crossover(parent1, parent2):

    if random.random() < Pc:

        point = random.randint(
            1,
            CHROM_LENGTH - 1
        )

        child1 = (
            parent1[:point] +
            parent2[point:]
        )

        child2 = (
            parent2[:point] +
            parent1[point:]
        )

        return child1, child2

    return parent1[:], parent2[:]


# ===============================
# MUTATION
# ===============================
def mutation(chromosome):

    for i in range(len(chromosome)):

        if random.random() < Pm:

            chromosome[i] = \
                1 - chromosome[i]

    return chromosome


# ===============================
# GA MAIN PROCESS
# ===============================
def genetic_algorithm():

    population = generate_population()

    best_chromosome = None
    best_fitness = -1

    for gen in range(GENERATIONS):

        # SELECTION
        population = selection(population)

        # CROSSOVER
        new_population = []

        for i in range(0, POP_SIZE, 2):

            parent1 = population[i]
            parent2 = population[i+1]

            child1, child2 = crossover(
                parent1,
                parent2
            )

            new_population.append(child1)
            new_population.append(child2)

        # MUTATION
        population = [
            mutation(ch)
            for ch in new_population
        ]

        # SAVE BEST
        for ch in population:

            fit = fitness(ch)

            if fit > best_fitness:

                best_fitness = fit
                best_chromosome = ch[:]

        print(
            "Generasi:",
            gen,
            "Fitness terbaik:",
            best_fitness
        )

    # FINAL RESULT
    x1, x2 = decode_chromosome(
        best_chromosome
    )

    print("\nHASIL TERBAIK:")
    print("Chromosome:", best_chromosome)
    print("x1:", x1)
    print("x2:", x2)
    print(
        "f(x1,x2):",
        objective_function(x1, x2)
    )


# ===============================
# RUN PROGRAM
# ===============================
genetic_algorithm()