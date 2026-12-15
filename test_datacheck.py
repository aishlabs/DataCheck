from main import is_whole_number, find_duplicates, count_missing, find_invalid_ages, group_spellings, suggest_fixes, get_fixes, make_output_path, quality_score, build_report, make_report_path, get_shape, count_values, preview_changes, apply_fixes 

assert is_whole_number("22") == True
assert is_whole_number("-5") == True
assert is_whole_number("abc") == False
assert is_whole_number("") == False

rows = [
    ["Asha", "21", "Mumbai"],
    ["Riya", "22", "Pune"],
    ["asha ", "21", "MUMBAI"],
]
result = find_duplicates(rows)
assert len(result) == 1
assert result[0][0] == "asha "

assert find_duplicates([["Asha", "21"], ["Riya", "22"]]) == []

headers = ["name", "age", "city"]
rows = [
    ["Asha", "21", "Mumbai"],
    ["Riya", "", "Panvel"],
    ["Zoya", " ", "Delhi"],
]
assert count_missing(headers, rows) == {"name": 0, "age": 2, "city": 0}

headers = ["name", "age", "city"]
rows = [
    ["Asha", "21", "Mumbai"],
    ["Dev", "-5", "Pune"],
    ["Meera", "abc", "Thane"],
    ["Riya", "", "Panvel"],
]
result = find_invalid_ages(headers, rows)
assert len(result) == 2
assert result[0] == ["Dev", "-5", "out of range"]
assert result[1] == ["Meera", "abc", "not a number"]

headers = ["name", "city"]
rows = [
    ["Asha", "Mumbai"],
    ["Neha", "MUMBAI"],
    ["Arjun", "Pune"],
]
groups = group_spellings(headers, rows, "city")
assert groups == {"mumbai": ["Mumbai", "MUMBAI"], "pune": ["Pune"]}

inconsistent = {"mumbai": ["Mumbai", "MUMBAI"]}

counts = {"Mumbai": 3, "MUMBAI": 1}
assert suggest_fixes(inconsistent, counts) == {"mumbai": "Mumbai"}

counts = {"Mumbai": 1, "MUMBAI": 4}
assert suggest_fixes(inconsistent, counts) == {"mumbai": "MUMBAI"}

headers = ["name", "city"]
rows = [
    ["Asha", "Mumbai"],
    ["Neha", "Mumbai"],
    ["Arjun", "MUMBAI"],
]

assert get_fixes(headers, rows, "city") == {"mumbai": "Mumbai"}

assert make_output_path("sample_data/products.csv") == "output/products_cleaned.csv"
assert make_output_path("students.csv") == "output/students_cleaned.csv"

assert quality_score(["a", "b"], [["1", ""], ["2", "3"]]) == 75.0
assert quality_score(["a", "b"], []) == 100.0

headers = ["name", "city"]
rows = [
    ["Asha", "Mumbai"],
    ["Neha", "Mumbai"],
    ["Arjun", "MUMBAI"],
]
lines = build_report("test.csv", headers, rows, "city")
assert "Rows: 3" in lines
assert "Cells changed: 1" in lines
assert "Inconsistent values in 'city': 1 before, 0 after" in lines

assert make_report_path("sample_data/products.csv") == "output/products_report.txt"

headers = ["name", "city"]
rows = [
    ["Asha", "Mumbai"],
    ["Neha", "Mumbai"],
    ["Arjun", "Pune"],
]
assert get_shape(headers, rows) == (3, 2)
assert count_values(headers, rows, "city") == {"Mumbai": 2, "Pune": 1}

headers = ["name", "city"]
rows = [
    ["Asha", "Mumbai"],
    ["Neha", "MUMBAI"],
    ["Arjun", "Pune"],
]
fixes = {"mumbai": "Mumbai"}

assert preview_changes(headers, rows, "city", fixes) == [[3, "MUMBAI", "Mumbai"]]

fixed = apply_fixes(headers, rows, "city", fixes)
assert fixed[1] == ["Neha", "Mumbai"]
assert rows[1] == ["Neha", "MUMBAI"]

print("All tests passed")