import csv 

def read_csv(file_path):
    with open(file_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        headers = next(reader)
        rows = []
        for row in reader:
            rows.append(row)
    return headers, rows


def count_missing(headers, rows):
    missing = {}
    for column in headers:
        missing[column] = 0
    for row in rows:
        for i in range(len(headers)):
            if row[i].strip() == "":
                column_name = headers[i]
                missing[column_name] += 1
    return missing


def get_shape(headers, rows):
    row_count = len(rows)
    column_count = len(headers)
    return row_count, column_count


def clean_row(row):
    cleaned = []
    for value in row:
        cleaned.append(value.strip().lower())
    return cleaned


def is_whole_number(text):
    try:
        int(text)
        return True
    except ValueError:
        return False


def find_invalid_ages(headers, rows):
    age_position = headers.index("age")
    problems = []
    for row in rows:
        age = row[age_position].strip()
        if age != "":
            if not is_whole_number(age):
                problems.append([row[0], age, "not a number"])
            elif int(age) < 0 or int(age) > 120:
                problems.append([row[0], age, "out of range"])
    return problems


def group_spellings(headers, rows, column):
    position = headers.index(column)
    groups = {}
    for row in rows:
        original = row[position]
        key = original.strip().lower()
        if key not in groups:
            groups[key] = []
        if original not in groups[key]:
            groups[key].append(original)
    return groups


def find_inconsistent(groups):
    inconsistent = {}
    for key in groups:
        if len(groups[key]) > 1:
            inconsistent[key] = groups[key]
    return inconsistent


def find_duplicates(rows):
    seen = []
    duplicates = []
    for row in rows:
        cleaned = clean_row(row)
        if cleaned in seen:
            duplicates.append(row)
        else:
            seen.append(cleaned)
    return duplicates


headers, rows = read_csv("sample_data/students.csv")
print("Column names:", headers)

row_count, column_count = get_shape(headers, rows)
print("Rows:", row_count)
print("Columns:", column_count)

result = count_missing(headers, rows)
print("Missing values:", result)

duplicates = find_duplicates(rows)
print("Duplicate rows:", duplicates)

problems = find_invalid_ages(headers, rows)
print("Invalid ages:", problems)

spellings = group_spellings(headers, rows, "city")
inconsistent = find_inconsistent(spellings)
print("Inconsistent cities:", inconsistent)