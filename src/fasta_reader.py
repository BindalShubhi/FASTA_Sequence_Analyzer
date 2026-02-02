def read_fasta(file_path):
    sequences = {}
    header = None

    with open(file_path, "r") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            if line.startswith(">"):
                header = line[1:].split()[0]
                sequences[header] = ""
            else:
                sequences[header] += line

    return sequences
