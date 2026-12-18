# Name: Pratik Karmakar
# Roll Number: RU-25-11000
# Unit: 1 | Question: 1.3
# Immutable Student Gradebook Analytics

def grade_for(percentage):
    if percentage >= 90:
        return "A"
    if percentage >= 75:
        return "B"
    if percentage >= 60:
        return "C"
    if percentage >= 40:
        return "D"
    return "F"

def main():
    try:
        n = int(input("Enter number of students: "))
        if n <= 0:
            raise ValueError
    except ValueError:
        print("Please enter a positive whole number.")
        return

    students = []
    for i in range(n):
        print(f"\nStudent {i + 1}")
        roll = input("Roll number: ").strip()
        name = input("Name: ").strip()
        marks = []
        for subject in range(1, 5):
            while True:
                try:
                    mark = float(input(f"Marks in subject {subject} (0-100): "))
                    if 0 <= mark <= 100:
                        marks.append(mark)
                        break
                    print("Marks must be between 0 and 100.")
                except ValueError:
                    print("Enter a valid number.")
        students.append((roll, name, tuple(marks)))

    print("\nSTUDENT GRADEBOOK")
    results = []
    for roll, name, marks in students:  # tuple unpacking
        total = sum(marks)
        percentage = total / 4
        grade = grade_for(percentage)
        results.append((name, percentage))
        print(f"{roll:<12} {name:<20} Total: {total:6.1f}/400  "
              f"Percentage: {percentage:6.2f}%  Grade: {grade}")

    topper = max(students, key=lambda s: sum(s[2]))
    lowest = min(students, key=lambda s: sum(s[2]))
    averages = [sum(student[2][i] for student in students) / n for i in range(4)]
    passed_all = sum(all(mark >= 40 for mark in student[2]) for student in students)
    ranking = tuple(name for name, _ in sorted(results, key=lambda item: item[1], reverse=True))

    print("\nClass topper:", topper[1], f"({sum(topper[2]) / 4:.2f}%)")
    print("Lowest scorer:", lowest[1], f"({sum(lowest[2]) / 4:.2f}%)")
    print("Subject-wise averages:", [round(avg, 2) for avg in averages])
    print("Students passing all subjects:", passed_all)
    print("Ranked tuple of names:", ranking)

if __name__ == "__main__":
    main()
