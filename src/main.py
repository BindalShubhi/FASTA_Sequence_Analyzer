import os
import argparse

from fasta_reader import read_fasta
from sequence_metrics import calculate_gc, calculate_at
from writers import save_to_csv, save_summary_to_csv, write_filtered_fasta


def calculate_summary_stats(fasta_data):
    gc_values = []
    at_values = []
    lengths = []

    gc_rich = 0
    at_rich = 0

    longest = ("", 0)
    shortest = ("", float("inf"))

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
            gc_rich += 1
        else:
            at_rich += 1

        if length > longest[1]:
            longest = (header, length)

        if length < shortest[1]:
            shortest = (header, length)

    return {
        "total_sequences": len(lengths),
        "mean_gc": sum(gc_values) / len(gc_values),
        "mean_at": sum(at_values) / len(at_values),
        "longest_seq_id": longest[0],
        "longest_seq_length": longest[1],
        "shortest_seq_id": shortest[0],
        "shortest_seq_length": shortest[1],
        "gc_rich_count": gc_rich,
        "at_rich_count": at_rich
    }
def parse_arguments():
    parser = argparse.ArgumentParser(description="FASTA Sequence Analyzer and Filter")

    parser.add_argument("--input", required=True, help="Path to input FASTA file")
    parser.add_argument("--outdir", default="results", help="Directory to save output files")
    parser.add_argument("--gc-threshold", type=float, default=50, help="GC percentage threshold for filtering")

    return parser.parse_args()

# -------------------------
# PATHS
# -------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

args = parse_arguments()

FASTA_PATH = os.path.abspath(args.input)
RESULTS_DIR = os.path.abspath(args.outdir)

os.makedirs(RESULTS_DIR, exist_ok=True)

SEQUENCE_CSV = os.path.join(RESULTS_DIR, "sequence_summary.csv")
SUMMARY_CSV = os.path.join(RESULTS_DIR, "summary_stats.csv")
GC_FASTA = os.path.join(RESULTS_DIR, "gc_rich.fasta")
AT_FASTA = os.path.join(RESULTS_DIR, "at_rich.fasta")


# -------------------------
# PIPELINE
# -------------------------
fasta_data = read_fasta(FASTA_PATH)

print("Total sequences:", len(fasta_data))
print("-" * 50)

for header, seq in fasta_data.items():
    gc = calculate_gc(seq)
    at = calculate_at(seq)
    category = "GC-rich" if gc > 50 else "AT-rich"

    print(f"{header} | Length: {len(seq)} | GC%: {gc:.2f} | AT%: {at:.2f} | {category}")

save_to_csv(fasta_data, SEQUENCE_CSV, calculate_gc, calculate_at)

summary = calculate_summary_stats(fasta_data)
save_summary_to_csv(summary, SUMMARY_CSV)

# WRITE GC-RICH SEQUENCES
write_filtered_fasta(fasta_data, GC_FASTA, calculate_gc, threshold=args.gc_threshold)

# WRITE AT-RICH SEQUENCES
with open(AT_FASTA, "w") as file:
    for header, sequence in fasta_data.items():
        if len(sequence) == 0:
            continue

        gc = calculate_gc(sequence)

        if gc <= 50:
            file.write(f">{header}\n")
            for i in range(0, len(sequence), 60):
                file.write(sequence[i:i+60] + "\n")

print("\n Analysis complete")
print(" Results saved in:", RESULTS_DIR)
