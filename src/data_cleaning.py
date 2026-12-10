import pandas as pd


def clean_dataset(df):

    df = df.copy()

    df = df.drop_duplicates()

    df = df.dropna()

    df["Date"] = pd.to_datetime(df["Date"])

    for column in ("Price", "Quantity"):
        df[column] = df[column].astype(float)

    df["Revenue"] = df["Price"] * df["Quantity"]

    df = df.sort_values("Date").reset_index(drop=True)

    return df
