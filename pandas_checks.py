import os
import pandas as pd


def load_dataframe(file_path, strip=True):
    df = pd.read_csv(file_path, dtype=str, keep_default_na=False)
    if strip:
        df = df.map(str.strip)
    return df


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

def quality_score_pd(df):
    total_cells = df.shape[0] * df.shape[1]
    if total_cells == 0:
        return 100.0
    missing_cells = int((df == "").sum().sum())
    return round(100 * (total_cells - missing_cells) / total_cells, 1)

def suggest_fixes_pd(df, column):
    values = df[column]
    counts = values.value_counts()
    fixes = {}
    for key in find_inconsistent_pd(df, column):
        group = counts[counts.index.str.lower() == key]
        fixes[key] = group.idxmax()
    return fixes


def apply_fixes_pd(df, column, fixes):
    fixed = df.copy()
    keys = fixed[column].str.strip().str.lower()
    fixed[column] = keys.map(fixes).fillna(fixed[column])
    return fixed


def preview_changes_pd(df, column, fixes):
    fixed = apply_fixes_pd(df, column, fixes)
    changed = df[column] != fixed[column]
    changes = []
    for index in df[changed].index:
        changes.append([index + 2, df.loc[index, column], fixed.loc[index, column]])
    return changes


def save_cleaned_pd(df, column, fixes, output_path):
    fixed = apply_fixes_pd(df, column, fixes)
    folder = os.path.dirname(output_path)
    if folder != "":
        os.makedirs(folder, exist_ok=True)
    fixed.to_csv(output_path, index=False, encoding="utf-8")

def suggest_all_fixes_pd(df):
    all_fixes = {}
    for column in df.columns:
        fixes = suggest_fixes_pd(df, column)
        if fixes:
            all_fixes[column] = fixes
    return all_fixes


def apply_all_fixes_pd(df, all_fixes):
    fixed = df.copy()
    for column, fixes in all_fixes.items():
        fixed = apply_fixes_pd(fixed, column, fixes)
    return fixed


def preview_all_changes_pd(df, all_fixes):
    changes = []
    for column, fixes in all_fixes.items():
        for line, old, new in preview_changes_pd(df, column, fixes):
            changes.append([line, column, old, new])
    return changes


def add_line_numbers_pd(table):
    numbered = table.copy()
    numbered.insert(0, "Line in file", numbered.index + 2)
    return numbered


def spellings_table_pd(df):
    rows = []
    for column in df.columns:
        values = df[column]
        for key, group in values.groupby(values.str.lower()):
            spellings = list(group.unique())
            if len(spellings) > 1:
                rows.append([column, ", ".join(spellings)])
    return pd.DataFrame(rows, columns=["Column", "Spellings found"])