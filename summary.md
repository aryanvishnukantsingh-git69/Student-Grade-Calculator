# Project Summary: Student Grade Calculator

## Overview
The **Student Grade Calculator** is a modular Python 3 script designed to automate academic grading and class performance analysis. It demonstrates core programming concepts—variables, conditional logic, loops, and functions—combined with file I/O (`csv`, `os`) and data visualization (`matplotlib`).

## Architecture & Code Breakdown

The codebase is organized into four logical sections:

### 1. Core Calculation Functions
- `calculate_total(marks)`: Iterates through a list of marks to compute the sum.
- `calculate_percentage(total, num_subjects=5)`: Computes the percentage assuming a maximum of 100 marks per subject.
- `find_grade(percentage)`: Uses conditional branching (`if-elif-else`) to assign grades from `A` ($\ge 85\%$) down to `F` ($< 40\%$).
- `find_result(percentage)`: Evaluates whether the student meets the `PASS_PERCENTAGE` threshold ($40\%$).

### 2. Input & Formatting Functions
- `get_valid_mark(subject_no)`: Uses a `while True` loop and `try-except` error handling to reject non-numeric inputs or numbers outside the $[0, 100]$ range. Whole numbers are returned as integers for cleaner formatting.
- `get_student_data()`: Ensures a non-empty student name is provided and collects five validated subject marks.
- `format_number(value)` & `print_report(...)`: Formats numerical output cleanly (stripping `.0` from whole numbers) and prints an individual student's result card to the console.

### 3. CSV Data Persistence
- `save_to_csv(...)`: Appends student records to `students.csv`. It checks whether the file exists and is non-empty before writing the `CSV_HEADER` row, preventing duplicate headers across multiple runs.
- `load_from_csv()`: Uses `csv.DictReader` to load all historical records from `students.csv` as a list of dictionaries for class-wide analysis.

### 4. Analysis & Visualization
- `print_summary(records)`: Computes and prints aggregate metrics across all records in `students.csv`, including total student count, class average percentage, top scorer, lowest scorer, and pass/fail tally.
- `create_graphs(records)`: Configures `matplotlib` with the non-interactive `"Agg"` backend to save four charts directly to disk inside `./graphs`:
  1. **Student Percentages:** Color-coded green (Pass) or red (Fail) with a dashed $40\%$ reference line.
  2. **Grade Distribution:** Frequency distribution across grades `A` through `F`.
  3. **Pass vs. Fail:** Proportional pie chart of passing and failing students.
  4. **Subject-wise Averages:** Mean score comparison across all five subjects.

## Execution Flow
The `main()` function drives an interactive loop that gathers data, computes grades, displays an instant report, and saves each entry to `students.csv`. Once the user exits the loop, the program reloads the full dataset from the CSV to generate the cumulative class summary and visual charts.
