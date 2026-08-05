import pandas as pd
import os


def load_dataset(file_name):
    """
    Load dataset from the data/raw folder.
    """

    file_path = os.path.join("data", "raw", file_name)

    try:
        df = pd.read_csv(file_path)
        print("✅ Dataset Loaded Successfully!")
        return df

    except FileNotFoundError:
        print("❌ Dataset not found.")
        return None