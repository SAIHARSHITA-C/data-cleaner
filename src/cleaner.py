import pandas as pd
import argparse

def clean_data(input_file: str, output_file: str) -> None:
    """
    Cleans a CSV/Excel file:
    - Removes duplicates
    - Handles missing values
    - Standardizes column names
    """
    # Load file (CSV or Excel)
    if input_file.endswith(".csv"):
        df = pd.read_csv(input_file)
    else:
        df = pd.read_excel(input_file)

    # Standardize column names
    df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]

    # Remove duplicates
    df = df.drop_duplicates()

    # Fill missing values with forward fill
    df = df.fillna(method="ffill")

    # Save cleaned file
    if output_file.endswith(".csv"):
        df.to_csv(output_file, index=False)
    else:
        df.to_excel(output_file, index=False)

    print(f"Cleaned file saved at {output_file}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Clean CSV/Excel data")
    parser.add_argument("--input", required=True, help="Path to input file")
    parser.add_argument("--output", required=True, help="Path to output file")
    args = parser.parse_args()

    clean_data(args.input, args.output)
