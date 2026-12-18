# Name: Pratik Karmakar
# Roll Number: RU-25-11000
# Unit: 5 | Question: 5.2
# Multi-Chart Student Performance Report

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
DATA_FILE = HERE / "student_marks.csv"
CHART_DIR = HERE / "charts"
SUBJECTS = ["English", "Mathematics", "Science", "Computer", "Economics"]

def create_sample_data():
    names = [
        "Aarav", "Diya", "Kabir", "Meera", "Rohan",
        "Anaya", "Ishaan", "Sara", "Vivaan", "Tara",
        "Arjun", "Nisha", "Reyansh", "Kiara", "Dev",
        "Ira", "Aditya", "Myra", "Neil", "Zoya"
    ]
    scores = [
        [78, 88, 82, 91, 75], [92, 95, 89, 96, 90],
        [65, 70, 68, 72, 66], [55, 61, 58, 64, 60],
        [42, 48, 45, 50, 44], [85, 80, 87, 90, 83],
        [73, 76, 71, 79, 75], [96, 92, 94, 98, 93],
        [35, 40, 38, 42, 36], [68, 72, 70, 74, 69],
        [81, 84, 79, 86, 82], [59, 63, 61, 65, 60],
        [88, 86, 90, 92, 87], [47, 52, 49, 55, 50],
        [76, 79, 74, 81, 77], [91, 89, 93, 95, 90],
        [62, 66, 64, 70, 65], [83, 87, 85, 89, 84],
        [54, 57, 56, 60, 55], [98, 96, 97, 99, 95],
    ]
    data = {"Name": names}
    for index, subject in enumerate(SUBJECTS):
        data[subject] = [row[index] for row in scores]
    pd.DataFrame(data).to_csv(DATA_FILE, index=False)

def grade(percentage):
    if percentage >= 90: return "A"
    if percentage >= 75: return "B"
    if percentage >= 60: return "C"
    if percentage >= 40: return "D"
    return "F"

def main():
    CHART_DIR.mkdir(exist_ok=True)
    create_sample_data()
    df = pd.read_csv(DATA_FILE)
    df["Total"] = df[SUBJECTS].sum(axis=1)
    df["Percentage"] = df["Total"] / len(SUBJECTS)
    df["Grade"] = df["Percentage"].apply(grade)

    averages = df[SUBJECTS].mean()
    print("Subject averages:")
    print(averages.round(2))
    print("\nStudent totals and grades:")
    print(df[["Name", "Total", "Percentage", "Grade"]].to_string(index=False))

    # (a) Grouped/colored bar chart with value labels
    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.bar(averages.index, averages.values, label="Average marks")
    ax.bar_label(bars, fmt="%.1f", padding=3)
    ax.set_title("Average Marks per Subject")
    ax.set_ylabel("Average marks (out of 100)")
    ax.set_ylim(0, 110)
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    fig.savefig(CHART_DIR / "subject_average_bar.png", dpi=300)
    plt.close(fig)

    # (b) Pie chart with the largest slice exploded
    grade_counts = df["Grade"].value_counts().sort_index()
    largest_index = grade_counts.values.argmax()
    explode = [0.10 if i == largest_index else 0 for i in range(len(grade_counts))]
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%",
           explode=explode, startangle=90)
    ax.set_title("Grade Distribution")
    ax.legend(title="Grades", loc="best")
    fig.tight_layout()
    fig.savefig(CHART_DIR / "grade_distribution_pie.png", dpi=300)
    plt.close(fig)

    # (c) Histogram of overall percentages
    fig, ax = plt.subplots(figsize=(9, 6))
    ax.hist(df["Percentage"], bins=8, edgecolor="black", label="Students")
    ax.set_title("Distribution of Overall Percentages")
    ax.set_xlabel("Overall percentage")
    ax.set_ylabel("Number of students")
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    fig.savefig(CHART_DIR / "percentage_histogram.png", dpi=300)
    plt.close(fig)

    print("\nSaved three 300-DPI charts in:", CHART_DIR)

if __name__ == "__main__":
    main()
