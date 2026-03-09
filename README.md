# Automated EDA Report Generator

A Python CLI tool that generates a comprehensive **Exploratory Data Analysis (EDA)** report for any CSV dataset. It leverages **ydata-profiling** to produce a rich, interactive HTML report and exports a concise JSON summary of key dataset statistics.

---

## Features

- **Interactive HTML Report** – detailed profiling including distributions, correlations, missing values, and more.
- **JSON Dataset Summary** – shape, column names, data types, missing-value counts, duplicates, and column-type breakdown.
- **CLI Interface** – simple `--input` / `--output` arguments powered by `argparse`.
- **Validation & Safety** – input file checks, automatic output directory creation, and safe JSON writing.

---

## Project Structure

```
automated-eda-report-generator/
├── data/
│   └── winequality-red.csv      # Sample dataset
├── reports/                      # Generated reports (HTML + JSON)
├── src/
│   ├── main.py                  # CLI entry point
│   ├── profiler.py              # EDA report generation logic
│   └── utils.py                 # Helper / utility functions
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/Girijaesh/automated-eda-report-generator.git
   cd automated-eda-report-generator
   ```

2. **Create a virtual environment (recommended)**

   ```bash
   python -m venv venv
   source venv/bin/activate   # Linux / macOS
   venv\Scripts\activate      # Windows
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

---

## Usage

Run the tool from the project root:

```bash
python src/main.py --input data/winequality-red.csv --output reports/
```

### Arguments

| Flag       | Description                         | Required |
|------------|-------------------------------------|----------|
| `--input`  | Path to the input CSV file          | Yes      |
| `--output` | Directory where reports are saved   | Yes      |

### Output

After execution, the `reports/` directory will contain:

| File                  | Description                                  |
|-----------------------|----------------------------------------------|
| `profile_report.html` | Full interactive EDA report                  |
| `summary.json`        | JSON summary of dataset statistics           |

---

## License

This project is open-source and available under the [MIT License](LICENSE).
