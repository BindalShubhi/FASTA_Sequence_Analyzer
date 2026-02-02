import streamlit as st
import tempfile
import os
import matplotlib.pyplot as plt
import pandas as pd

from src.fasta_reader import read_fasta
from src.sequence_metrics import calculate_gc, calculate_at
from src.writers import save_to_csv, write_filtered_fasta

# ------------
# PAGE CONFIG
# ------------

st.set_page_config(page_title="FASTA Sequence Analyzer", layout="centered")
st.title("FASTA Sequence Analyzer")
st.write("Upload a FASTA file and get sequences statistics instantly")

# -----------------
# USER INPUT
# -----------------

uploaded_file = st.file_uploader("Upload FASTA file", type=["fasta", "fa", "fna"])

gc_threshold = st.slider("GC% threshold for GC-rich sequences", min_value=0, max_value=100, value=50)

analyze_btn = st.button("Analyze Sequences")

# -----------------
# ANALYSIS
# -----------------
if analyze_btn and uploaded_file is not None:
    with st.spinner("Analyzing FASTA file..."):

        #SAVE UPLOADED FILE TEMPORARILY
        with tempfile.NamedTemporaryFile(delete=False) as tmp:
            tmp.write(uploaded_file.read())
            fasta_path = tmp.name

        fasta_data = read_fasta(fasta_path)

    st.success("Analysis complete!")

    # -----------------
    # DISPLAY RESULTS
    # -----------------

    st.subheader("Sequence Summary")

    total = len(fasta_data)
    gc_rich = 0
    at_rich = 0

    for seq in fasta_data.values():
        if calculate_gc(seq) > gc_threshold:
            gc_rich += 1
        else:
            at_rich += 1

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Sequences", total)
    col2.metric("GC-rich", gc_rich)
    col3.metric("AT-rich", at_rich)

    # -------------------
    # TABLE VIEW
    # -------------------

    st.subheader("Sequence Details")

    table_data = []

    for header, seq in fasta_data.items():
        table_data.append({"Sequence ID": header, "Length": len(seq), "GC%": round(calculate_gc(seq),2), "AT%": round(calculate_at(seq),2)})

    st.dataframe(table_data)
    df = pd.DataFrame(table_data)

    st.subheader("Visual Analysis")
    # -------------
    # CREATE OUTPUT FOLDER
    # -------------
    plot_dir = "plots"
    os.makedirs(plot_dir, exist_ok=True)

    # ----------------
    # GC DISTRIBUTION
    # ----------------
    gc_values = df["GC%"]

    fig1, ax1 = plt.subplots(figsize=(6,4))
    ax1.hist(gc_values, bins=15, alpha=0.75)
    mean_gc = gc_values.mean()
    median_gc = gc_values.median()

    ax1.axvline(mean_gc, linestyle="--", linewidth=2, label=f"Mean: {mean_gc:.2f}%")
    ax1.axvline(median_gc, linestyle=":", linewidth=2, label=f"Median: {median_gc:.2f}%")
    ax1.set_title("GC Percentage Distribution", fontsize=12)
    ax1.set_xlabel("GC %")
    ax1.set_ylabel("Number of Sequences")
    ax1.legend()
    ax1.grid(True, linestyle="--", alpha=0.4)

    plt.tight_layout()
    st.pyplot(fig1)

    fig1.savefig(os.path.join(plot_dir, "gc_distribution.png"), dpi=300)


    # ------------------
    # LENGTH DISTRIBUTION
    # ------------------
    length_values = df["Length"]

    fig2, ax2 = plt.subplots(figsize=(6,4))
    ax2.hist(length_values, bins=15, alpha=0.75)

    mean_len = length_values.mean()
    median_len = length_values.median()

    ax2.axvline(mean_len, linestyle="--", linewidth=2, label=f"Mean: {mean_len:.0f}")
    ax2.axvline(median_len, linestyle=":", linewidth=2, label=f"Median: {median_len:.0f}")
    ax2.set_title("Sequence Length Distribution", fontsize=12)
    ax2.set_xlabel("Sequence Length (bp)")
    ax2.set_ylabel("Number of Sequences")
    ax2.legend()
    ax2.grid(True, linestyle="--", alpha=0.4)

    plt.tight_layout()
    st.pyplot(fig2)

    fig2.savefig(os.path.join(plot_dir, "length_distribution.png"), dpi=300)


    # -----------------
    # DOWNLOAD FILES
    # -----------------

    st.subheader("Download Results")

    output_dir = tempfile.mkdtemp()

    csv_path = os.path.join(output_dir, "sequence_summary.csv")
    gc_fasta = os.path.join(output_dir, "gc_rich.fasta")
    at_fasta = os.path.join(output_dir, "at_rich.fasta")

    save_to_csv(fasta_data, csv_path, calculate_gc, calculate_at)
    write_filtered_fasta(fasta_data, gc_fasta, calculate_gc, gc_threshold)
    write_filtered_fasta(fasta_data, at_fasta, calculate_gc, gc_threshold, reverse= True)

    with open(csv_path, "rb") as f:
        st.download_button("Download CSV", f, "sequence_summary.csv")

    with open(gc_fasta, "rb") as f:
        st.download_button("Download GC-rich FASTA", f, "gc_rich.fasta")

    with open(at_fasta, "rb") as f:
        st.download_button("Download AT-rich FASTA", f, "at_rich.fasta")

    with open("plots/gc_distribution.png", "rb") as f:
        st.download_button("Download GC Distribution Plot",f, "gc_distribution.png")

    with open("plots/length_distribution.png", "rb") as f:
        st.download_button("Download Length Distribution Plot", f, "length_distribution.png")

elif analyze_btn:
    st.warning("Please upload a FASTA file first.")




