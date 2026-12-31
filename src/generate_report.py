
from pathlib import Path
from config import REPORT_FILE


def generate_report(results):
    Path(REPORT_FILE).parent.mkdir(parents=True, exist_ok=True)

    with open(REPORT_FILE, "w") as file:
        file.write("BIOINFORMATICS ANALYSIS REPORT\n")
        file.write("==============================\n\n")

        file.write(f"Total sequences: {results['total_sequences']}\n")
        file.write(f"Average sequence length: {results['average_length']}\n")
        file.write(f"Average GC content: {results['average_gc_content']}%\n")

    print("Report generated successfully!")


if __name__ == "__main__":
    print("Run main.py to generate the complete report.")
