import os
import csv

# -----------------------
# FASTA READER
# -----------------------
def read_fasta(file_path):
    sequences = {}
    header = None

    with open(file_path, "r") as file:
        for line in file:
            line = line.strip()
# IGNORE EMPTY LINES
            if not line:
                continue

            if line.startswith(">"):
# KEEP ONLY PRIMARY ID 
                header = line[1:].split()[0] #real-world header handling
                sequences[header] = ""
            else:
                sequences[header]+= line

    return sequences

# ------------------------
# SEQUENCE CALCULATIONS
# ------------------------
def calculate_gc(sequence):
    g = sequence.count("G")
    c = sequence.count("C")
    return ((g + c) / len(sequence)) * 100

def calculate_at(sequence):
    a = sequence.count("A")
    t = sequence.count("T")
    return ((a + t) / len(sequence)) * 100



# ----------------------
# CSV OUTPUT
# ----------------------

def save_to_csv(fasta_data, output_path):
    with open(output_path, "w", newline="") as file:
        writer = csv.writer(file)

# HEADER ROW

        writer.writerow([ "Sequence_ID", "Length", "GC_Percent", "AT_Percent", "Category"])

        for header, sequence in fasta_data.items():
            if len(sequence) == 0:
                continue

            length = len(sequence)
            gc = calculate_gc(sequence)
            at = calculate_at(sequence)

            if gc > 50:
                category = "GC-rich"
            else:
                category = "AT-rich"

            writer.writerow([header, length, round(gc, 2), round(at, 2), category ])
# ---------------
# SUMMARY STATISTICS
# ---------------

def calculate_summary_stats(fasta_data):
    gc_values = []
    at_values = []
    lengths = []

    gc_rich_count = 0
    at_rich_count = 0

    longest_seq = ("", 0)
    shortest_seq = ("",float("inf"))

    for header, sequence in fasta_data.items():
        if len(sequence) == 0:
            continue

        length = len(sequence)
        gc = calculate_gc(sequence)
        at = calculate_at(sequence)

        lengths.append(length)
        gc_values.append(gc)
        at_values.append(at)

        if gc > 50:
            gc_rich_count += 1
        else:
            at_rich_count += 1

        if length > longest_seq[1]:
            longest_seq = (header, length)

        if length < shortest_seq[1]:
            shortest_seq = (header, length)

    summary = {"total_sequences": len(lengths), "mean_gc": sum(gc_values) / len(gc_values), "mean_at": sum(at_values) / len(at_values), "longest_seq_id": longest_seq[0], "longest_seq_length": longest_seq[1], "shortest_seq_id": shortest_seq[0], "shortest_seq_length": shortest_seq[1], "gc_rich_count": gc_rich_count, "at_rich_count": at_rich_count,}
    return summary

def save_summary_to_csv(summary, output_path):
    with open(output_path, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Metric", "Value"])

        for key, value in summary.items():
            if isinstance(value, float):
                value = round(value, 2)
            writer.writerow([key, value])

# --------------------
# PATH HANDLING
# --------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_DIR = os.path.join(BASE_DIR, "data")
RESULTS_DIR = os.path.join(BASE_DIR, "results")

os.makedirs(RESULTS_DIR, exist_ok=True)

FASTA_PATH = os.path.join(DATA_DIR, "real_sample.fasta")
SEQUENCE_CSV = os.path.join(RESULTS_DIR, "sequence_summary.csv")
SUMMARY_CSV = os.path.join(RESULTS_DIR, "summary_stats.csv")

# ------------------
# MAIN EXECUTION
# ------------------

fasta_data = read_fasta(FASTA_PATH)

print("Total sequences:", len(fasta_data))
print("-" * 50)

for header, sequence in fasta_data.items():
    length = len(sequence)
    gc = calculate_gc(sequence)
    at = calculate_at(sequence)

    if gc > 50:
        category = "GC-rich sequence"
    else:
        category = "AT-rich sequence"

    print(f"{header} | Length: {length} | GC%: {gc:.2f} | AT%: {at:.2f} | {category}")

# SAVE OUTPUTS
save_to_csv(fasta_data, SEQUENCE_CSV)

summary = calculate_summary_stats(fasta_data)
save_summary_to_csv(summary, SUMMARY_CSV)

print("\n SUMMARY STATISTICS")
print("-" * 50)
for key, value in summary.items():
    if isinstance(value, float):
        value = round(value, 2)
    print(f"{key}: {value}")


print("\n FASTA analysis complete")
print(f" Per-sequence results: {SEQUENCE_CSV}")
print(f" Summary statistics: {SUMMARY_CSV}")

