import csv


def save_to_csv(fasta_data, output_path, calculate_gc, calculate_at):
    with open(output_path, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Sequence_ID",
            "Length",
            "GC_Percent",
            "AT_Percent",
            "Category"
        ])

        for header, sequence in fasta_data.items():
            if len(sequence) == 0:
                continue

            length = len(sequence)
            gc = calculate_gc(sequence)
            at = calculate_at(sequence)

            category = "GC-rich" if gc > 50 else "AT-rich"

            writer.writerow([
                header,
                length,
                round(gc, 2),
                round(at, 2),
                category
            ])


def save_summary_to_csv(summary, output_path):
    with open(output_path, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Metric", "Value"])

        for key, value in summary.items():
            if isinstance(value, float):
                value = round(value, 2)
            writer.writerow([key, value])

def write_filtered_fasta(fasta_data, output_path, calculate_gc, threshold=50, reverse=False):
    """
    Writes filtered FASTA sequrnces based on a metric function
    reverse = False  - metric > threshold (e.g. GC-rich)
    reverse = True   - metric <= threshold (e.g. AT-rich)
    """

    with open(output_path, "w") as file:
        for header, sequence in fasta_data.items():
            if not sequence:
                continue

            value = calculate_gc(sequence)

            if (not reverse and value > threshold) or (reverse and value <= threshold):
                file.write(f">{header}\n")
                for i in range(0, len(sequence), 60):
                    file.write(sequence[i:i+60] + "\n")
                    
