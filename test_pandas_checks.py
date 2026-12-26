from main import (
    read_csv, get_shape, count_missing, find_duplicates,
    find_invalid_ages, group_spellings, find_inconsistent,
    quality_score, get_fixes, apply_fixes, preview_changes
)
from pandas_checks import (
    load_dataframe, get_shape_pd, count_missing_pd, find_duplicates_pd,
    find_invalid_ages_pd, find_inconsistent_pd,quality_score_pd,
    suggest_fixes_pd, apply_fixes_pd, preview_changes_pd, save_cleaned_pd,
    suggest_all_fixes_pd, apply_all_fixes_pd, preview_all_changes_pd,
    add_line_numbers_pd, spellings_table_pd
)

path = "sample_data/students.csv"
headers, rows = read_csv(path)
df = load_dataframe(path)

assert get_shape_pd(df) == get_shape(headers, rows)
assert count_missing_pd(df) == count_missing(headers, rows)
assert len(find_duplicates_pd(df)) == len(find_duplicates(rows))

not_numbers, out_of_range = find_invalid_ages_pd(df)
assert len(not_numbers) + len(out_of_range) == len(find_invalid_ages(headers, rows))

old_keys = set(find_inconsistent(group_spellings(headers, rows, "city")))
new_keys = set(find_inconsistent_pd(df, "city"))
assert old_keys == new_keys

for path in ["sample_data/students.csv", "sample_data/products.csv"]:
    headers, rows = read_csv(path)
    df = load_dataframe(path)
    assert quality_score_pd(df) == quality_score(headers, rows)


for path, column in [("sample_data/students.csv", "city"), ("sample_data/products.csv", "category")]:
    headers, rows = read_csv(path)
    df = load_dataframe(path)

    old_fixes = get_fixes(headers, rows, column)
    new_fixes = suggest_fixes_pd(df, column)
    assert new_fixes == old_fixes

    position = headers.index(column)
    old_fixed = apply_fixes(headers, rows, column, old_fixes)
    old_values = [row[position].strip() for row in old_fixed]
    assert apply_fixes_pd(df, column, new_fixes)[column].tolist() == old_values


for path, column in [("sample_data/students.csv", "city"), ("sample_data/products.csv", "category")]:
    headers, rows = read_csv(path)
    df = load_dataframe(path)
    fixes = suggest_fixes_pd(df, column)

    assert preview_changes_pd(df, column, fixes) == preview_changes(headers, rows, column, fixes)

    save_cleaned_pd(df, column, fixes, "output/test_pd.csv")
    saved_headers, saved_rows = read_csv("output/test_pd.csv")
    assert saved_headers == headers
    assert len(saved_rows) == len(rows)

import pandas as pd

raw = pd.DataFrame({"age": [" ", "5", "6"], "city": ["Mumbai", "MUMBAI", " Pune "]})
fixed = apply_fixes_pd(raw, "city", {"mumbai": "Mumbai"})
assert fixed["age"].tolist() == [" ", "5", "6"]
assert fixed["city"].tolist() == ["Mumbai", "Mumbai", " Pune "]
assert raw["city"].tolist() == ["Mumbai", "MUMBAI", " Pune "]

raw = pd.DataFrame({
    "name": ["Asha", "Asha", "asha "],
    "age": ["1", " ", "3"],
    "city": ["Mumbai", "Mumbai", "MUMBAI"],
})
stripped = raw.map(str.strip)
all_fixes = suggest_all_fixes_pd(stripped)
assert all_fixes == {"name": {"asha": "Asha"}, "city": {"mumbai": "Mumbai"}}

fixed = apply_all_fixes_pd(raw, all_fixes)
assert fixed["name"].tolist() == ["Asha", "Asha", "Asha"]
assert fixed["city"].tolist() == ["Mumbai", "Mumbai", "Mumbai"]
assert fixed["age"].tolist() == ["1", " ", "3"]

assert preview_all_changes_pd(raw, all_fixes) == [[4, "name", "asha ", "Asha"], [4, "city", "MUMBAI", "Mumbai"]]

table = pd.DataFrame({"a": ["x", "y", "z"]})
numbered = add_line_numbers_pd(table)
assert numbered.columns.tolist() == ["Line in file", "a"]
assert numbered["Line in file"].tolist() == [2, 3, 4]
assert numbered[numbered["a"] == "z"]["Line in file"].tolist() == [4]
assert "Line in file" not in table.columns

table = spellings_table_pd(pd.DataFrame({"name": ["Asha", "asha"], "city": ["Pune", "Pune"]}))
assert table["Column"].tolist() == ["name"]
assert table["Spellings found"].tolist() == ["Asha, asha"]
assert len(spellings_table_pd(pd.DataFrame({"a": ["x", "y"]}))) == 0

print("Pandas version matches")