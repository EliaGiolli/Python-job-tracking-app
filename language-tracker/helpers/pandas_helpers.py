from lib.pandas_const import seed_df
from helpers.path_const import csv_path
import pandas as pd

# functions for Pandas or CSV
def load_data():
    """
        If the CSV doesn't exist, create it from the seed. Then read it.
    """
    if not csv_path.exists():
        csv_path.parent.mkdir(exist_ok=True)
        seed_df.to_csv(csv_path, index=False, mode="x")
    return pd.read_csv(csv_path, keep_default_na=False)

def save_data(df):
    """Write the whole table to the CSV."""
    df.to_csv(csv_path, index=False)
