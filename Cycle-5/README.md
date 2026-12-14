# Cycle 5 — File Handling and CSV

These programs practice reading and writing text files and CSV files. Each program asks for the file paths and other values it needs while running.

## Experiments

1. **Read a file into a list — [01_Read_File_to_List.py](01_Read_File_to_List.py)**  
   Reads a text file line by line and stores the lines in a list.
2. **Copy odd-numbered lines — [02_Copy_Odd_Lines.py](02_Copy_Odd_Lines.py)**  
   Copies lines 1, 3, 5, and so on from a source file to a destination file. The destination file is overwritten if it already exists.
3. **Read CSV rows — [03_Read_CSV_Rows.py](03_Read_CSV_Rows.py)**  
   Reads a CSV file and displays each row as a list of strings.
4. **Read selected CSV columns — [04_Read_CSV_Columns.py](04_Read_CSV_Columns.py)**  
   Prompts for one or more column numbers and displays those values from each row. Column numbers start at 1.
5. **Write a dictionary to CSV — [05_Dictionary_to_CSV.py](05_Dictionary_to_CSV.py)**  
   Prompts for key-value pairs, writes them to a CSV file, then reads and displays the file contents.

## Run a program

From this folder, run the experiment you want with Python 3. For example:

```bash
python3 03_Read_CSV_Rows.py
```

Enter file paths relative to the folder where you run the program, or provide a full path. These programs use Python's standard library and require no extra packages.
