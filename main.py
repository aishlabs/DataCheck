import csv 

# print("Welcome to DataCheck!")
# print("Dataset Quality Inspector")

def read_csv(file_path):
    with open(file_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        headers = next(reader)
        rows = []
        for row in reader:
            rows.append(row)
    return headers, rows

headers, rows = read_csv("sample_data/students.csv")
print("Columns:", headers)
print("Total records:", len(rows))   

def count_missing(headers, rows):
    missing = {}
    for column in headers:
        missing[column] = 0
    for row in rows:
        for i in range(len(headers)):
            if row[i] == "":
                column_name = headers[i]
                missing[column_name] += 1
    return missing

result = count_missing(headers , rows)
print("Missing values:", result)

