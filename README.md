Scripted Analysis Pipeline

Project Overview

This project is an automated Python-based bioinformatics pipeline designed to analyze DNA sequences.

It performs data cleaning, sequence analysis, and report generation automatically using a single command.

Features

- Loads DNA sequences from a CSV file.
- Converts DNA sequences to uppercase.
- Removes invalid DNA sequences.
- Filters sequences based on minimum length.
- Calculates total DNA sequences.
- Calculates average sequence length.
- Calculates average GC content.
- Generates an analysis report.
- Saves intermediate and final output files.

Project Structure

scripted-analysis-pipeline/
├── data/
│   └── input.csv
├── outputs/
├── src/
│   ├── clean_data.py
│   ├── analyze_data.py
│   └── generate_report.py
├── config.py
├── main.py
├── requirements.txt
└── README.md

Requirements

- Python 3.9 or above
- Pandas library

Installation

Install the required library:

pip install -r requirements.txt

How to Run

Run the complete pipeline using:

python main.py

Output Files

The pipeline generates:

- "cleaned_data.csv"
- "analysis_report.txt"

Both files are stored in the outputs folder.

Configuration

All important parameters are maintained in "config.py".

Dataset

A sample DNA sequence dataset is provided in "data/input.csv" for demonstration and testing.

Conclusion

This project demonstrates a reproducible, automated, multi-step bioinformatics analysis workflow using Python.
