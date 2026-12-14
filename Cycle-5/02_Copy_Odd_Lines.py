from pathlib import Path

source_path = Path(input("Enter the source file name or path: "))
destination_path = Path(input("Enter the destination file name or path: "))

if source_path.resolve() == destination_path.resolve():
    print("Source and destination must be different files.")
else:
    try:
        with source_path.open("r", encoding="utf-8") as source_file:
            lines = source_file.readlines()

        with destination_path.open("w", encoding="utf-8") as destination_file:
            for line_number, line in enumerate(lines, start=1):
                if line_number % 2 == 1:
                    destination_file.write(line)

        print("Odd-numbered lines copied to", destination_path)
    except FileNotFoundError:
        print("The source file or destination folder was not found.")
    except OSError as error:
        print("Could not copy the file:", error)
