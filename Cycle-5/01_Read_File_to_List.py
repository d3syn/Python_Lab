file_name = input("Enter the file name or path: ")

try:
    with open(file_name, "r", encoding="utf-8") as file:
        lines = [line.rstrip("\r\n") for line in file.readlines()]

    print("Lines stored in a list:")
    print(lines)
except FileNotFoundError:
    print("File not found. Check the file name or path and try again.")
