#!/usr/bin/env python3
"""
Plot DB size comparisons from the CSV produced by compute_db_sizes.py.

Generates two bar plots:
- num_unique_sequences.png
- total_aa.png

Usage:
    python3 plot_db_sizes.py --csv db_sizes.csv
"""

import os
import argparse
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--csv", default="db_sizes.csv")
    parser.add_argument("--outdir", default="plots")
    args = parser.parse_args()

    here = os.path.abspath(os.path.dirname(__file__))

    csv_path = os.path.join(here, args.csv)

    if not os.path.isfile(csv_path):
        raise SystemExit(
            f"CSV not found: {csv_path} — run compute_db_sizes.py first"
        )

    df = pd.read_csv(csv_path)

    required_columns = {"db_name", "num_unique_sequences", "total_aa"}
    missing_columns = required_columns - set(df.columns)

    if missing_columns:
        raise SystemExit(
            f"Missing columns in CSV: {missing_columns}"
        )

    outdir = os.path.join(here, args.outdir)
    os.makedirs(outdir, exist_ok=True)

    sns.set_theme(style="whitegrid")

    # Plot 1: number of unique sequences
    df_unique = df.sort_values("num_unique_sequences", ascending=False)

    plt.figure(figsize=(10, 6))

    ax = sns.barplot(
        x="db_name",
        y="num_unique_sequences",
        hue="db_name",
        data=df_unique,
        palette="viridis",
        legend=False,
    )

    plt.xticks(rotation=45, ha="right")
    ax.set_xlabel("Database")
    ax.set_ylabel("Number of unique sequences")
    ax.set_title("Number of Unique Sequences per Database")

    plt.tight_layout()

    out1 = os.path.join(outdir, "num_unique_sequences.png")
    plt.savefig(out1, dpi=150)
    plt.close()

    # Plot 2: total amino acids
    df_aa = df.sort_values("total_aa", ascending=False)

    plt.figure(figsize=(10, 6))

    ax = sns.barplot(
        x="db_name",
        y="total_aa",
        hue="db_name",
        data=df_aa,
        palette="magma",
        legend=False,
    )

    plt.xticks(rotation=45, ha="right")
    ax.set_xlabel("Database")
    ax.set_ylabel("Total amino acids")
    ax.set_title("Total Amino Acids per Database")

    plt.tight_layout()

    out2 = os.path.join(outdir, "total_aa.png")
    plt.savefig(out2, dpi=150)
    plt.close()

    print(f"Wrote plots to: {outdir}")


if __name__ == "__main__":
    main()