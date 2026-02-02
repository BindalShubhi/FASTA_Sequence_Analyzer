# FASTA Sequence Analyzer
A Modular Bioinformatics Tool with CLI and GUI Interfaces.

## Project overview
The FASTA Sequence Analyzer is a Python-based bioinformatics tool designed to analyze nucleotide sequences stored in FASTA format.
The project focuses on:
  1. Clean FASTA parsing
  2. Reproducible sequence analysis
  3. Modular software design
  4. Accessibility through both command-line and graphical interfaces

It demonstrates how biological sequence data can be transformed into structured, interpretable results using well-organized computational workflows.

## Objectives
This project was developed to:
  - Work with real-world FASTA files
  - Compute biologically relevant sequence metrics
  - Practice modular and maintainable code design
  - Build a tool usable by both programmers and non-programmers

## Key Features

🧪FASTA Processing
   - Supports multi-sequence FASTA files
   - Handles long sequences and real biological headers
   - Ignores empty or malformed lines safely

📊 Sequence Analysis
   - Sequence length calculation
   - GC percentage calculation
   - AT percentage calculation
   - Automatic classification into GC-rich and AT-rich sequences

📁 Outputs
   - Per-sequence summary CSV
   - Dataset-level summary statistics CSV
   - Filtered FASTA files based on GC content threshold

## Interfaces
 1. Command Line Interface(CLI)
 Designed for reproducible and scriptable analysis.

python src/main.py \
  --input data/sample.fasta \
  --outdir results \
  --gc_threshold 50

Arguments:
   > --input : Path to input FASTA file(required)
   > --outdire : Output directory for results
   > --gc_threshold : GC percentage cutoff for classification

 2. Graphical User Interface
 A browser-based interface built using Streamlit.
   a. No command-line interaction required
   b. FASTA file upload via browser
   c. Interactive tables and plots
   d. Downloadable result files

Launch via:
 run_app.bat

## Project Structure

fasta-sequence-analyzer/
├── src/
│   ├── main.py              # CLI entry point
│   ├── fasta_reader.py      # FASTA parsing logic
│   ├── sequence_metrics.py  # GC and AT calculations
│   ├── writers.py           # Output writers (CSV / FASTA)
├── app.py                   # Graphical interface
├── data/                    # Example FASTA files
├── results/                 # Output directory
├── run_app.bat              # Double-click launcher
├── requirements.txt
└── README.md

## Output Files
| File                   | Description                  |
| ---------------------- | ---------------------------- |
| `sequence_summary.csv` | Per-sequence metrics         |
| `summary_stats.csv`    | Overall dataset statistics   |
| `gc_rich.fasta`        | Sequences above GC threshold |
| `at_rich.fasta`        | Sequences below GC threshold |


## Design Philosophy
   > Modular code organization
   > Clear separation of responsibilities
   > Explicit data flow from input to output
   > Reproducible results
   > Minimal and readable dependencies

The project is intentionally structured to reflect good scientific programming practices.

## Author
Shubhi Bindal 
M.Sc. Biochemistry
Interests: Computational Biology, Biological Data Analysis 

## Notes
This project is a standalone FASTA analysis tool.
Future projects may extend toward more advanced biological data types, but this repository is intentionally focused on FASTA-level analysis.

