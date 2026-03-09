"""
Profiler module – generates an HTML EDA report and a JSON dataset summary.
"""

import csv
from pathlib import Path

import pandas as pd
from ydata_profiling import ProfileReport

from utils import save_json


def _detect_separator(filepath: Path) -> str:
    """Auto-detect the CSV delimiter using csv.Sniffer."""
    with open(filepath, "r", encoding="utf-8") as f:
        sample = f.read(4096)
    try:
        dialect = csv.Sniffer().sniff(sample)
        return dialect.delimiter
    except csv.Error:
        return ","


def generate_report(input_path: Path, output_dir: Path) -> None:
    """
    Load a CSV dataset, generate an HTML profiling report, and save a
    JSON summary of key dataset statistics.

    Args:
        input_path: Path to the input CSV file.
        output_dir:  Directory where reports will be saved.
    """

    # ── Detect separator & load dataset ─────────────────────────────
    sep = _detect_separator(input_path)
    print(f"[*] Loading dataset: {input_path}  (separator: {repr(sep)})")
    df = pd.read_csv(input_path, sep=sep)
    print(f"[OK] Loaded {df.shape[0]} rows x {df.shape[1]} columns")

    # ── Generate HTML EDA report ────────────────────────────────────
    html_path = output_dir / "profile_report.html"
    print("[*] Generating EDA report (this may take a moment)...")

    profile = ProfileReport(
        df,
        title="Automated EDA Report",
        explorative=True,
    )
    profile.to_file(html_path)
    print(f"[OK] HTML report saved -> {html_path}")

    # ── Compute dataset statistics ──────────────────────────────────
    numeric_cols = df.select_dtypes(include="number").columns.tolist()
    categorical_cols = df.select_dtypes(include=["object", "category"]).columns.tolist()

    summary = {
        "dataset_shape": {"rows": df.shape[0], "columns": df.shape[1]},
        "column_names": df.columns.tolist(),
        "data_types": df.dtypes.astype(str).to_dict(),
        "missing_values_per_column": df.isnull().sum().to_dict(),
        "duplicate_rows": int(df.duplicated().sum()),
        "numeric_column_count": len(numeric_cols),
        "categorical_column_count": len(categorical_cols),
    }

    # ── Save JSON summary ───────────────────────────────────────────
    json_path = output_dir / "summary.json"
    save_json(summary, json_path)
