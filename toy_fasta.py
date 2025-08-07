with open("toy_genome.fa", "w") as f:
    f.write(">toy_chr1\n")
    f.write("ATGCGTACGTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGC" * 10)