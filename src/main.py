"""
Automated EDA Report Generator – CLI entry point.

Usage:
    python src/main.py --input data/winequality-red.csv --output reports/
"""

import argparse
import sys
from pathlib import Path

# Ensure the src directory is on the import path so sibling modules resolve.
sys.path.insert(0, str(Path(__file__).resolve().parent))

from profiler import generate_report
from utils import ensure_output_directory, validate_dataset


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Generate an automated EDA report for any CSV dataset."
    )
    parser.add_argument(
        "--input",
        required=True,
        help="Path to the input CSV file.",
    )
    parser.add_argument(
        "--output",
        required=True,
        help="Directory where reports will be saved.",
    )
    return parser.parse_args()


def main() -> None:
    """Main entry point."""
    args = parse_args()

    # Validate input & prepare output directory
    input_path = validate_dataset(args.input)
    output_dir = ensure_output_directory(args.output)

    print("=" * 50)
    print("  Automated EDA Report Generator")
    print("=" * 50)

    # Generate the reports
    generate_report(input_path, output_dir)

    print("=" * 50)
    print("  Done! Reports are in:", output_dir)
    print("=" * 50)


if __name__ == "__main__":
    main()
