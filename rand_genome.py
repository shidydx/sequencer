import random

bps = ['A', 'T', 'C', 'G']
genome_length = 1000
genome = []

for i in range(genome_length):
    genome.append(random.choice(bps))

with open("toy_genome.fa", "w") as f:
    f.write(">toy_chr1\n")
    f.write("".join(genome))