import csv
import os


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


def count_values(headers, rows, column):
    position = headers.index(column)
    counts = {}
    for row in rows:
        value = row[position]
        if value in counts:
            counts[value] += 1
        else:
            counts[value] = 1
    return counts


def suggest_fixes(inconsistent, counts):
    fixes = {}
    for key in inconsistent:
        best = None
        best_count = 0
        for spelling in inconsistent[key]:
            if counts[spelling] > best_count:
                best = spelling
                best_count = counts[spelling]
        fixes[key] = best
    return fixes


def preview_changes(headers, rows, column, fixes):
    position = headers.index(column)
    changes = []
    line_number = 2
    for row in rows:
        value = row[position]
        key = value.strip().lower()
        if key in fixes and value != fixes[key]:
            changes.append([line_number, value, fixes[key]])
        line_number += 1
    return changes


def apply_fixes(headers, rows, column, fixes):
    position = headers.index(column)
    fixed_rows = []
    for row in rows:
        new_row = row.copy()
        key = new_row[position].strip().lower()
        if key in fixes:
            new_row[position] = fixes[key]
        fixed_rows.append(new_row)
    return fixed_rows


def write_csv(file_path, headers, rows):
    folder = os.path.dirname(file_path)
    if folder != "":
        os.makedirs(folder, exist_ok=True)

    with open(file_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(headers)
        writer.writerows(rows)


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


def show_report(headers, rows, column):
    print("Column names:", headers)

    row_count, column_count = get_shape(headers, rows)
    print("Rows:", row_count)
    print("Columns:", column_count)

    result = count_missing(headers, rows)
    print("Missing values:", result)

    duplicates = find_duplicates(rows)
    print("Duplicate rows:", duplicates)

    if "age" in headers:
        problems = find_invalid_ages(headers, rows)
        print("Invalid ages:", problems)
    else:
        print("Invalid ages: skipped (no 'age' column)")

    spellings = group_spellings(headers, rows, column)
    inconsistent = find_inconsistent(spellings)
    print(f"Inconsistent values in '{column}':", inconsistent)


def get_fixes(headers, rows, column):
    spellings = group_spellings(headers, rows, column)
    inconsistent = find_inconsistent(spellings)
    counts = count_values(headers, rows, column)
    fixes = suggest_fixes(inconsistent, counts)
    return fixes


def show_preview(headers, rows, column):
    fixes = get_fixes(headers, rows, column)
    print("Suggested fixes:", fixes)
    changes = preview_changes(headers, rows, column, fixes)
    print("Preview of changes:")
    for change in changes:
        print(f"Line {change[0]}: '{change[1]}' -> '{change[2]}'")


def make_output_path(file_path):
    file_name = os.path.basename(file_path)
    name_only = os.path.splitext(file_name)[0]
    return "output/" + name_only + "_cleaned.csv"


def save_cleaned_copy(headers, rows, column, file_path):
    fixes = get_fixes(headers, rows, column)
    fixed_rows = apply_fixes(headers, rows, column, fixes)
    output_path = make_output_path(file_path)
    write_csv(output_path, headers, fixed_rows)
    print("Cleaned file saved to", output_path)


def show_menu():
    print()
    print("=== DataCheck ===")
    print("1. Show report")
    print("2. Preview suggested fixes")
    print("3. Save cleaned copy")
    print("4. Quit")


def choose_column(headers):
    print("Columns:")
    for i in range(len(headers)):
        print(f"{i + 1}. {headers[i]}")
    choice = input("Which column should be checked? Type its number: ").strip()
    if is_whole_number(choice) and 1 <= int(choice) <= len(headers):
        return headers[int(choice) - 1]
    return None


def main():
    file_path = input("Enter the CSV file path (press Enter for sample_data/students.csv): ").strip()
    if file_path == "":
        file_path = "sample_data/students.csv"
    try:
        headers, rows = read_csv(file_path)
    except FileNotFoundError:
        print("File not found:", file_path)
        exit()

    column = choose_column(headers)
    while column is None:
        print("Invalid choice, please try again")
        column = choose_column(headers)

    while True:
        show_menu()
        choice = input("Choose an option (1-4): ").strip()
        if choice == "1":
            show_report(headers, rows, column)
        elif choice == "2":
            show_preview(headers, rows, column)
        elif choice == "3":
            save_cleaned_copy(headers, rows, column, file_path)
        elif choice == "4":
            print("Goodbye")
            break
        else:
            print("Invalid choice, please type 1, 2, 3 or 4")


if __name__ == "__main__":
    main()