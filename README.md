# 🐍 20MCA131 - Programming Lab (Python)

This repository contains the Python programs implemented as part of the **20MCA131 Programming Lab** curriculum for the Master of Computer Applications (MCA) program at the **College of Engineering Chengannur (CEC)** (Managed by IHRD, Govt. of Kerala).

The repository is organized cycle-wise, covering Python fundamentals, data structures, control flow, functions, modules, object-oriented programming, and file handling.

---

## 📋 Table of Contents
- [Cycle I: Python Basics & Data Structures](#-cycle-i-python-basics--data-structures)
- [Cycle II: Control Flow, Strings & Functions](#-cycle-ii-control-flow-strings--functions)
- [Cycle III: Modules & Packages](#-cycle-iii-modules--packages)
- [Cycle IV: Object-Oriented Programming](#-cycle-iv-object-oriented-programming)
- [Cycle V: File Handling and CSV](#-cycle-v-file-handling-and-csv)
- [How to Run](#-how-to-run)

---

## 🔄 Cycle I: Python Basics & Data Structures
*Focus: Input/Output operations, conditional statements, loops, lists, strings, sets, and dictionaries.*

| Expt. No. | Experiment Title | Description |
| :--- | :--- | :--- |
| **1** | **Leap Year** | Display future leap years from the current year up to a user-specified year. |
| **2-a** | **Positive List of Numbers** | Generate a list of positive numbers from a given list of integers. |
| **2-b** | **Square of N Numbers** | Display the squares of the first $N$ numbers using list comprehension. |
| **2-c** | **Vowels in a Word** | Form a list of unique vowels selected from a user-entered word. |
| **2-d** | **Ordinal Values** | Display the ASCII/ordinal value (ord()) of each character in a word. |
| **3** | **Word Occurrence** | Count the occurrences of each word in a given line of text. |
| **4** | **Filtering Integers** | Prompt for a list of integers and replace all values greater than $100$ with 'OVER'. |
| **5** | **Occurrence of 'a'** | Store a list of first names and count the total occurrences of the letter 'a'. |
| **6** | **List Comparison** | Compare two integer lists for equal length, equal sum, and common elements. |
| **7** | **Character Replacement** | Replace all occurrences of the first character in a string with '$', except the first character itself. |
| **8** | **Character Exchange** | Create a new string from a given string with its first and last characters swapped. |
| **9** | **Area of a Circle** | Accept the radius from the user and compute the area of a circle. |
| **10** | **Biggest of Three Numbers** | Find the largest among three user-entered numbers. |
| **11** | **File Extension** | Accept a filename from the user and extract/print its extension. |
| **12** | **First and Last Color** | Create a list of colors from user input and display the first and last colors. |
| **13** | **Compute n + nn + nnn** | Accept an integer n and compute n + n² + n³. |
| **14** | **Color List Difference** | Print all colors from color-list1 that are not present in color-list2 using sets. |
| **15** | **Swap Characters** | Create a single space-separated string from two strings by swapping their first characters. |
| **16** | **Sort Dictionary** | Sort a dictionary in ascending and descending order by its values. |
| **17** | **Merge Dictionaries** | Merge two user-defined dictionaries into a single dictionary. |
| **18** | **GCD of Two Numbers** | Find the Greatest Common Divisor (GCD) of two numbers using the Euclidean algorithm. |
| **19** | **Remove Even Numbers** | Create a new list by removing all even numbers from a given list of integers. |

---

## 🔄 Cycle II: Control Flow, Strings & Functions
*Focus: Loops, pattern generation, string manipulation, and lambda functions.*

| Expt. No. | Experiment Title | Description |
| :--- | :--- | :--- |
| **20** | **Factorial of a Number** | Calculate the factorial (n!) of a given number using loops. |
| **21** | **Fibonacci Series** | Generate the Fibonacci series up to a specified limit N. |
| **22** | **Sum of List Items** | Calculate the sum of all numeric items in a user-entered list. |
| **23** | **Even-Digit Perfect Squares** | Generate a list of four-digit perfect squares within a range where all digits are even. |
| **24** | **Number Pyramid** | Display a multiplication step-pyramid pattern based on the number of steps entered. |
| **25** | **Character Frequency** | Count the frequency of each character in a given string using a dictionary. |
| **26** | **String Suffix Modification** | Append 'ing' to the end of a string; if it already ends with 'ing', append 'ly'. |
| **27** | **Longest Word** | Accept a comma-separated list of words and return the longest word along with its length. |
| **28** | **Star Pattern** | Construct a symmetric half-diamond star pattern using nested loops. |
| **29** | **Factors of a Number** | Generate and display all factors of a user-entered integer. |
| **30** | **Area Using Lambda** | Use anonymous lambda functions to calculate the area of a square, rectangle, and triangle. |

---

## 🔄 Cycle III: Modules & Packages
*Focus: Built-in standard libraries and custom package/sub-package architecture.*

| Expt. No. | Experiment Title | Description |
| :--- | :--- | :--- |
| **31** | **Built-in Packages** | Demonstrate the usage of Python's standard libraries (math, random, and datetime). |
| **32** | **Custom Graphics Package** | Create a graphics package (rectangle, circle) with a _3D_graphics sub-package (cuboid, sphere) to compute area, perimeter, surface area, and volume using selective imports. |

### 📁 Package Structure for Experiment 32
```text
graphics/
├── __init__.py
├── circle.py
├── rectangle.py
└── _3D_graphics/
    ├── __init__.py
    ├── cuboid.py
    └── sphere.py
Package.py
```

---

## 🔄 Cycle IV: Object-Oriented Programming
*Focus: Classes, constructors, private attributes, operator overloading, inheritance, and method overriding.*

| Expt. No. | Experiment Title | Description |
| :--- | :--- | :--- |
| **33** | [Rectangle Class](Cycle-4/Rectangle_Class.py) | Calculate area and perimeter, then compare two rectangles by area. |
| **34** | [Bank Account](Cycle-4/Bank_Acc.py) | Create an account and demonstrate deposits and withdrawals. |
| **35** | [Rectangle Operator Overloading](Cycle-4/Rectangle_Overload.py) | Compare rectangle areas by overloading the less-than operator. |
| **36** | [Time Addition](Cycle-4/Time_Overloading.py) | Add two times by overloading the addition operator. |
| **37** | [Publisher, Book, and Python](Cycle-4/Publisher_Book.py) | Demonstrate multilevel inheritance, base-class constructor calls, and method overriding. |

See the [Cycle-4 README](Cycle-4/README.md) for details.

---

## 🔄 Cycle V: File Handling and CSV
*Focus: Reading and writing text files and CSV files.*

| Expt. No. | Experiment Title | Description |
| :--- | :--- | :--- |
| **38** | [Read File into a List](Cycle-5/01_Read_File_to_List.py) | Read a text file line by line and store the lines in a list. |
| **39** | [Copy Odd-Numbered Lines](Cycle-5/02_Copy_Odd_Lines.py) | Copy odd-numbered lines from one file to another. |
| **40** | [Read CSV Rows](Cycle-5/03_Read_CSV_Rows.py) | Read each CSV row and display it as a list of strings. |
| **41** | [Read Selected CSV Columns](Cycle-5/04_Read_CSV_Columns.py) | Prompt for column numbers and display the selected values from each row. |
| **42** | [Write a Dictionary to CSV](Cycle-5/05_Dictionary_to_CSV.py) | Write user-entered key-value pairs to CSV, then read and display the file. |

The Cycle-5 programs prompt for file paths, column numbers, or data as needed. See the [Cycle-5 README](Cycle-5/README.md) for details.

---

## 🚀 How to Run

1. **Clone the repository:**
   ```bash
   git clone https://github.com/d3syn/Python_Lab.git
   cd Python_Lab
   ```

2. **Ensure Python 3 is installed:**
   ```bash
   python3 --version
   ```

3. **Run an experiment script:**
   ```bash
   python3 <filename>.py
   ```

Run each script from its cycle folder, or provide the path to the script. The Cycle-3 package experiment should be run from the Cycle-3 folder so its local imports resolve.
