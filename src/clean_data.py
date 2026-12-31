
import pandas as pd
from pathlib import Path
from config import INPUT_FILE, OUTPUT_DIR, CLEANED_FILE, MINIMUM_SEQUENCE_LENGTH


def clean_data():
    Path(OUTPUT_DIR).mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(INPUT_FILE)

    df["dna_sequence"] = (
        df["dna_sequence"]
        .astype(str)
        .str.upper()
        .str.replace(" ", "", regex=False)
    )

    df = df[
        df["dna_sequence"].str.fullmatch("[ACGT]+", na=False)
    ]

    df["sequence_length"] = df["dna_sequence"].str.len()

    df = df[
        df["sequence_length"] >= MINIMUM_SEQUENCE_LENGTH
    ]

    df.to_csv(CLEANED_FILE, index=False)

    print("DNA data cleaned successfully!")
    print(f"Valid sequences: {len(df)}")


if __name__ == "__main__":
    clean_data()
