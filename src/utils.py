"""
Utility functions for the Automated EDA Report Generator.
"""

import json
from pathlib import Path


def validate_dataset(filepath: str) -> Path:
    """
    Validate that the dataset file exists and is a CSV.

    Args:
        filepath: Path to the dataset file.

    Returns:
        Resolved Path object.

    Raises:
        FileNotFoundError: If the file does not exist.
        ValueError: If the file is not a CSV.
    """
    path = Path(filepath).resolve()

    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")

    if path.suffix.lower() != ".csv":
        raise ValueError(f"Expected a CSV file, got: {path.suffix}")

    return path


def ensure_output_directory(dirpath: str) -> Path:
    """
    Create the output directory if it does not already exist.

    Args:
        dirpath: Path to the output directory.

    Returns:
        Resolved Path object.
    """
    path = Path(dirpath).resolve()
    path.mkdir(parents=True, exist_ok=True)
    return path


def save_json(data: dict, filepath: Path) -> None:
    """
    Safely write a dictionary to a JSON file.

    Args:
        data: Dictionary to serialize.
        filepath: Destination file path.
    """
    try:
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, default=str)
        print(f"[OK] JSON summary saved -> {filepath}")
    except (OSError, TypeError) as exc:
        print(f"[FAIL] Failed to write JSON: {exc}")
        raise
