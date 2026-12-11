# Student Grade Calculator (PS 19)

A Python 3 command-line application that collects student marks across five subjects, computes grades and pass/fail statuses, stores records persistently in a CSV file, and generates visual performance analytics using `matplotlib`.

## Features

- **Interactive Data Entry:** Prompts for a student's name and marks for five subjects with built-in input validation (ensuring marks are numeric and between `0` and `100`).
- **Automated Grading:** Calculates total marks, overall percentage, letter grade (`A`, `B`, `C`, `D`, `F`), and `Pass`/`Fail` status.
- **Batch Processing:** Supports entering multiple students in a single session.
- **Persistent CSV Storage:** Appends each student's record to `students.csv`, automatically creating the file with headers if it does not already exist.
- **Class Summary Report:** Displays aggregate statistics in the console at the end of the session (total students, class average, highest/lowest performers, and pass/fail counts).
- **Visual Analytics:** Reads `students.csv` and generates four high-resolution PNG charts inside the `./graphs` directory.

## Grading Criteria

| Percentage Range | Grade | Result |
| :--- | :---: | :---: |
| $\ge 85\%$ | **A** | Pass |
| $70\% - 84.99\%$ | **B** | Pass |
| $55\% - 69.99\%$ | **C** | Pass |
| $40\% - 54.99\%$ | **D** | Pass |
| $< 40\%$ | **F** | Fail |

## Prerequisites

- **Python 3.x**
- **matplotlib** (for generating analysis graphs)

Install `matplotlib` using pip:

```bash
pip install matplotlib
```

*(Note: If `matplotlib` is not installed, the program will still calculate grades, save to CSV, and print the text summary without crashing.)*

## Usage

1. Save the Python script as `grade_calculator.py`.
2. Run the script from your terminal:

```bash
python grade_calculator.py
```

3. Follow the on-screen prompts to enter the student's name and marks for Subjects 1 through 5.
4. Enter `y` when prompted to add another student, or `n` to finish and generate the class summary and graphs.

## Output Files

- **`students.csv`**: Stores all recorded student entries with columns: `Name, Subject 1, Subject 2, Subject 3, Subject 4, Subject 5, Total, Percentage, Grade, Result`.
- **`graphs/` directory**:
  - `1_student_percentages.png` – Bar chart comparing each student's percentage against the $40\%$ passing threshold.
  - `2_grade_distribution.png` – Bar chart showing the count of students per letter grade.
  - `3_pass_fail.png` – Pie chart illustrating the overall Pass vs. Fail ratio.
  - `4_subject_averages.png` – Bar chart displaying the class average score for each of the five subjects.
