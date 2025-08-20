import pandas as pd
from src.cleaner import clean_data

def test_clean_data(tmp_path):
    sample_file = tmp_path / "sample.csv"
    output_file = tmp_path / "cleaned.csv"

    # Create sample CSV
    df = pd.DataFrame({
        "Name ": ["Alice", "Bob", "Alice"],
        "Age": [25, None, 25]
    })
    df.to_csv(sample_file, index=False)

    # Run cleaner
    clean_data(str(sample_file), str(output_file))

    # Check results
    cleaned = pd.read_csv(output_file)
    assert "name" in cleaned.columns
    assert cleaned.shape[0] == 2  # duplicate removed
