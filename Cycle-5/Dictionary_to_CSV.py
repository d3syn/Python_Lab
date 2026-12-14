import csv

file_name = input("Enter the CSV output file name or path: ")

dictionary = {}

try:
    number_of_items = int(input("How many key-value pairs do you want to enter? "))
    if number_of_items < 0:
        raise ValueError

    for item_number in range(1, number_of_items + 1):
        key = input(f"Enter key {item_number}: ")
        value = input(f"Enter value {item_number}: ")
        dictionary[key] = value

    with open(file_name, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["Key", "Value"])
        writer.writerows(dictionary.items())

    print("Dictionary written to", file_name)
    print("Contents of the CSV file:")

    with open(file_name, "r", newline="", encoding="utf-8") as csv_file:
        for row in csv.reader(csv_file):
            print(row)
except ValueError:
    print("Enter a valid non-negative number of items.")
except OSError as error:
    print("Could not write or read the CSV file:", error)
