import csv

file_name = input("Enter the CSV file name or path: ")
column_input = input("Enter column numbers to display (comma-separated, starting at 1): ")

try:
    column_numbers = [int(value.strip()) for value in column_input.split(",")]
    if not column_numbers or any(number < 1 for number in column_numbers):
        raise ValueError

    with open(file_name, "r", newline="", encoding="utf-8") as csv_file:
        rows = list(csv.reader(csv_file))

    if not rows:
        print("The CSV file is empty.")
    else:
        print("Selected column values:")
        for row in rows:
            selected_values = [
                row[number - 1] if number <= len(row) else ""
                for number in column_numbers
            ]
            print(selected_values)
except ValueError:
    print("Enter valid positive column numbers separated by commas.")
except FileNotFoundError:
    print("CSV file not found. Check the file name or path and try again.")
