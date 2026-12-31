
from pathlib import Path
import sys

# Add src folder to Python path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from clean_data import clean_data
from analyze_data import analyze_data
from generate_report import generate_report


def main():
    print("Starting Bioinformatics Pipeline...")

    # Step 1: Clean DNA data
    print("\nStep 1: Cleaning data")
    clean_data()

    # Step 2: Analyze DNA data
    print("\nStep 2: Analyzing data")
    results = analyze_data()

    # Step 3: Generate report
    print("\nStep 3: Generating report")
    generate_report(results)

    print("\nPipeline completed successfully!")


if __name__ == "__main__":
    main()
