"""
PS 19 - Student Grade Calculator
Language : Python 3
Concepts : Variables, Conditions, Functions (+ CSV storage and graph analysis)

Features
--------
1. Takes a student's name and marks in five subjects.
2. Calculates total, percentage, grade and pass/fail result.
3. Validates marks (number between 0 and 100) and loops for more students.
4. Saves every student's record to students.csv.
5. Reads the CSV and creates analysis graphs (saved as PNG files in ./graphs).
"""

import csv
import os

CSV_FILE = "students.csv"
GRAPH_DIR = "graphs"
SUBJECTS = ["Subject 1", "Subject 2", "Subject 3", "Subject 4", "Subject 5"]
CSV_HEADER = ["Name"] + SUBJECTS + ["Total", "Percentage", "Grade", "Result"]
PASS_PERCENTAGE = 40


# --------------------------------------------------------------------------
# Core calculation functions
# --------------------------------------------------------------------------
def calculate_total(marks):
    """Return the sum of all marks."""
    total = 0
    for m in marks:
        total += m
    return total


def calculate_percentage(total, num_subjects=5):
    """Marks are out of 100 per subject, so percentage = total / (n * 100) * 100."""
    return total / num_subjects


def find_grade(percentage):
    """A >=85, B >=70, C >=55, D >=40, else F."""
    if percentage >= 85:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 55:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "F"


def find_result(percentage):
    """A student passes with 40% or more."""
    if percentage >= PASS_PERCENTAGE:
        return "Pass"
    return "Fail"


# --------------------------------------------------------------------------
# Input functions
# --------------------------------------------------------------------------
def get_valid_mark(subject_no):
    """Keep asking until a number between 0 and 100 is entered."""
    while True:
        raw = input(f"Enter marks for subject {subject_no}: ").strip()
        try:
            mark = float(raw)
        except ValueError:
            print("Invalid marks. Enter a number between 0 and 100.")
            continue
        if 0 <= mark <= 100:
            return int(mark) if mark == int(mark) else mark
        print("Invalid marks. Enter a number between 0 and 100.")


def get_student_data():
    """Read the name and five valid marks for one student."""
    name = input("Enter student name: ").strip()
    while name == "":
        print("Name cannot be empty.")
        name = input("Enter student name: ").strip()
    marks = [get_valid_mark(i) for i in range(1, 6)]
    return name, marks


def format_number(value):
    """Show 350 instead of 350.0 for whole numbers."""
    return str(int(value)) if value == int(value) else f"{value:.2f}"


def print_report(name, total, percentage, grade, result):
    print(
        f"{name} | Total: {format_number(total)} | "
        f"Percentage: {percentage:.2f}% | Grade: {grade} |\n"
        f"Result: {result}\n"
    )


# --------------------------------------------------------------------------
# CSV functions
# --------------------------------------------------------------------------
def save_to_csv(name, marks, total, percentage, grade, result):
    """Append one student's record to the CSV (header written once)."""
    file_exists = os.path.isfile(CSV_FILE) and os.path.getsize(CSV_FILE) > 0
    with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(CSV_HEADER)
        writer.writerow([name] + marks + [total, f"{percentage:.2f}", grade, result])


def load_from_csv():
    """Read all records back from the CSV as a list of dictionaries."""
    if not os.path.isfile(CSV_FILE):
        return []
    with open(CSV_FILE, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# --------------------------------------------------------------------------
# Analysis and graphs
# --------------------------------------------------------------------------
def print_summary(records):
    """Text summary of the class."""
    percentages = [float(r["Percentage"]) for r in records]
    passed = sum(1 for r in records if r["Result"] == "Pass")
    best = max(records, key=lambda r: float(r["Percentage"]))
    worst = min(records, key=lambda r: float(r["Percentage"]))

    print("=" * 50)
    print("CLASS SUMMARY")
    print("=" * 50)
    print(f"Students recorded : {len(records)}")
    print(f"Average percentage: {sum(percentages) / len(percentages):.2f}%")
    print(f"Highest           : {best['Name']} ({float(best['Percentage']):.2f}%)")
    print(f"Lowest            : {worst['Name']} ({float(worst['Percentage']):.2f}%)")
    print(f"Pass / Fail       : {passed} / {len(records) - passed}")
    print("=" * 50)


def create_graphs(records):
    """Create four analysis graphs from the CSV data and save them as PNGs."""
    try:
        import matplotlib
        matplotlib.use("Agg")  # works without a display; files are saved to disk
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib is not installed. Run: pip install matplotlib")
        return

    os.makedirs(GRAPH_DIR, exist_ok=True)
    names = [r["Name"] for r in records]
    percentages = [float(r["Percentage"]) for r in records]

    # 1. Percentage of each student (bar chart with pass-mark line)
    colors = ["#2e7d32" if p >= PASS_PERCENTAGE else "#c62828" for p in percentages]
    plt.figure(figsize=(max(6, len(names) * 0.8), 5))
    bars = plt.bar(names, percentages, color=colors)
    plt.axhline(PASS_PERCENTAGE, color="gray", linestyle="--", label="Pass mark (40%)")
    for bar, p in zip(bars, percentages):
        plt.text(bar.get_x() + bar.get_width() / 2, p + 1, f"{p:.1f}",
                 ha="center", fontsize=8)
    plt.title("Percentage of Each Student")
    plt.ylabel("Percentage")
    plt.ylim(0, 110)
    plt.xticks(rotation=45, ha="right")
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(GRAPH_DIR, "1_student_percentages.png"), dpi=150)
    plt.close()

    # 2. Grade distribution
    grade_order = ["A", "B", "C", "D", "F"]
    grade_counts = [sum(1 for r in records if r["Grade"] == g) for g in grade_order]
    plt.figure(figsize=(6, 5))
    plt.bar(grade_order, grade_counts,
            color=["#1b5e20", "#43a047", "#fbc02d", "#fb8c00", "#c62828"])
    plt.title("Grade Distribution")
    plt.xlabel("Grade")
    plt.ylabel("Number of Students")
    plt.yticks(range(0, max(grade_counts) + 2))
    plt.tight_layout()
    plt.savefig(os.path.join(GRAPH_DIR, "2_grade_distribution.png"), dpi=150)
    plt.close()

    # 3. Pass vs Fail pie chart
    passed = sum(1 for r in records if r["Result"] == "Pass")
    failed = len(records) - passed
    plt.figure(figsize=(5, 5))
    sizes, labels, pie_colors = [], [], []
    if passed:
        sizes.append(passed); labels.append(f"Pass ({passed})"); pie_colors.append("#2e7d32")
    if failed:
        sizes.append(failed); labels.append(f"Fail ({failed})"); pie_colors.append("#c62828")
    plt.pie(sizes, labels=labels, colors=pie_colors, autopct="%1.1f%%", startangle=90)
    plt.title("Pass vs Fail")
    plt.tight_layout()
    plt.savefig(os.path.join(GRAPH_DIR, "3_pass_fail.png"), dpi=150)
    plt.close()

    # 4. Subject-wise average marks
    averages = [sum(float(r[s]) for r in records) / len(records) for s in SUBJECTS]
    plt.figure(figsize=(7, 5))
    bars = plt.bar(SUBJECTS, averages, color="#1565c0")
    for bar, a in zip(bars, averages):
        plt.text(bar.get_x() + bar.get_width() / 2, a + 1, f"{a:.1f}",
                 ha="center", fontsize=9)
    plt.title("Subject-wise Average Marks")
    plt.ylabel("Average Marks")
    plt.ylim(0, 110)
    plt.tight_layout()
    plt.savefig(os.path.join(GRAPH_DIR, "4_subject_averages.png"), dpi=150)
    plt.close()

    print(f"Graphs saved in the '{GRAPH_DIR}' folder.")


# --------------------------------------------------------------------------
# Main program
# --------------------------------------------------------------------------
def main():
    print("===== STUDENT GRADE CALCULATOR =====\n")

    while True:
        name, marks = get_student_data()

        total = calculate_total(marks)
        percentage = calculate_percentage(total)
        grade = find_grade(percentage)
        result = find_result(percentage)

        print()
        print_report(name, total, percentage, grade, result)
        save_to_csv(name, marks, total, percentage, grade, result)

        again = input("Another student? (y/n): ").strip().lower()
        if again != "y":
            break
        print()

    records = load_from_csv()
    if records:
        print()
        print_summary(records)
        create_graphs(records)
    print(f"\nAll records are saved in '{CSV_FILE}'.")


if __name__ == "__main__":
    main()
