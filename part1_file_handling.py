import csv

print("=== Preview of the first 10 lines ===")
with open("data/data.csv", "r") as f:
    for i in range(10):
        print(f.readline().strip()) #strip() removes extra whitespace and newline characters.

print("\n=== Searching for the word 'chief' ===")
chief_count = 0
with open("data/data.csv", "r", encoding="utf-8") as f: #widely used character encoding that can represent every character in the Unicode standard
    reader = csv.reader(f) # read the file
    header = next(reader)   # skip header row
    for row in reader: # read each row
        # Check every cell in the row
        for cell in row: # read each cell in the row
            if "chief" in cell.lower():
                chief_count += 1
                break   # avoid counting the same row twice
print("Number of rows containing 'chief':", chief_count)


print("\n=== Extracting 2 columns into extracted_cols.csv ===")
with open("data/data.csv", "r", encoding="utf-8") as f:
    reader = csv.reader(f) # read the file
    header = next(reader) # skip header row

    col1 = "EmployeeName"   
    col2 = "JobTitle"

    i1 = header.index(col1)
    i2 = header.index(col2)

    with open("data/extracted_cols.csv", "w", newline="", encoding="utf-8") as out:
        writer = csv.writer(out)
        writer.writerow([col1, col2])

        for row in reader:
            writer.writerow([row[i1], row[i2]])
print("File 'extracted_cols.csv' created successfully.")