
import pandas as pd
from config import CLEANED_FILE


def analyze_data():
    df = pd.read_csv(CLEANED_FILE)

    total_sequences = len(df)

    average_length = df["sequence_length"].mean()

    gc_percentages = (
        df["dna_sequence"]
        .apply(lambda seq: (seq.count("G") + seq.count("C")) / len(seq) * 100)
    )

    average_gc = gc_percentages.mean()

    results = {
        "total_sequences": total_sequences,
        "average_length": round(average_length, 2),
        "average_gc_content": round(average_gc, 2)
    }

    print("Analysis completed!")
    print(results)

    return results


if __name__ == "__main__":
    analyze_data()
