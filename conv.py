
# info location
code_path = '/Users/shileykane/coding/sequencer/codon_to_aa.txt'
genome_path = '/Users/shileykane/coding/sequencer/toy_genome.fa'
output_path = '/Users/shileykane/coding/sequencer/codons.txt'
converted_path = '/Users/shileykane/coding/sequencer/converted.txt'


genome = []

def get_codons(genome_path, output_path):
    with open(genome_path, "r") as f:
        genome_sequence = f.read().strip()
        while len(genome_sequence) % 3 != 0:
            genome_sequence = genome_sequence[:-1] # Ensure length is a multiple of 3
        for i in range(0, len(genome_sequence), 3):
            codon = genome_sequence[i:i+3]
            genome.append(codon)
    with open(output_path, "w") as f:
        for codon in genome:
            f.write(codon + "\n")

def convert_codons_to_aa(code_path, converted_path):
    codon_to_aa = {}
    
    # Read the codon to amino acid mapping (tab-separated, use 3-letter code)
    with open(code_path, "r") as f:
        for line in f:
            parts = line.strip().split('\t')
            if len(parts) >= 4:  # Ensure we have all parts
                codon_to_aa[parts[0]] = parts[1]  # Use 3-letter amino acid code
    
    # Read the codons from codons.txt
    genome = []
    with open('codons.txt', 'r') as f:
        for line in f:
            codon = line.strip()
            if codon:  # Skip empty lines
                genome.append(codon)
    
    # Convert codons to amino acids and write to output
    with open(converted_path, "w") as f:
        for codon in genome:
            aa = codon_to_aa.get(codon, "X")
            f.write(aa + "\n")

convert_codons_to_aa(code_path, converted_path)