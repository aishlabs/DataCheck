import pandas as pd


def load_dataframe(file_path):
    df = pd.read_csv(file_path, dtype=str, keep_default_na=False)
    return df.map(str.strip)


def get_shape_pd(df):
    return df.shape


def count_missing_pd(df):
    return (df == "").sum().to_dict()


def find_duplicates_pd(df):
    clean = df.map(str.lower)
    return df[clean.duplicated()]


def find_invalid_ages_pd(df):
    ages = df["age"]
    numbers = pd.to_numeric(ages, errors="coerce")
    not_numbers = df[(ages != "") & numbers.isna()]
    out_of_range = df[(numbers < 0) | (numbers > 120)]
    return not_numbers, out_of_range


def find_inconsistent_pd(df, column):
    values = df[column]
    spellings = values.groupby(values.str.lower()).nunique()
    return spellings[spellings > 1].to_dict()