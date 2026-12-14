import csv

file_name = input("Enter the CSV file name or path: ")

try:
    with open(file_name, "r", newline="", encoding="utf-8") as csv_file:
        rows = list(csv.reader(csv_file))

    if rows:
        print("Rows in the CSV file:")
        for row in rows:
            print(row)
    else:
        print("The CSV file is empty.")
except FileNotFoundError:
    print("CSV file not found. Check the file name or path and try again.")
