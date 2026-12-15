from main import (
    read_csv, get_shape, count_missing, find_duplicates,
    find_invalid_ages, group_spellings, find_inconsistent,
    quality_score, get_fixes, apply_fixes, preview_changes
)
from pandas_checks import (
    load_dataframe, get_shape_pd, count_missing_pd, find_duplicates_pd,
    find_invalid_ages_pd, find_inconsistent_pd,quality_score_pd,
    suggest_fixes_pd, apply_fixes_pd, preview_changes_pd, save_cleaned_pd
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
    
print("Pandas version matches")