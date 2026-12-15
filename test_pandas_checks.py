from main import (
    read_csv, get_shape, count_missing, find_duplicates,
    find_invalid_ages, group_spellings, find_inconsistent,
)
from pandas_checks import (
    load_dataframe, get_shape_pd, count_missing_pd, find_duplicates_pd,
    find_invalid_ages_pd, find_inconsistent_pd,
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

print("Pandas version matches")