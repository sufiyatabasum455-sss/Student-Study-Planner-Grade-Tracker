def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


def add_student():
    name = input("Enter student name: ")

    subjects = ["English", "Mathematics", "Science", "Computer", "Social Science"]
    marks = []

    print("\nEnter marks out of 100:")
    for subject in subjects:
        while True:
            try:
                mark = float(input(f"{subject}: "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                print("Please enter a mark between 0 and 100.")
            except ValueError:
                print("Please enter a valid number.")

    total = sum(marks)
    percentage = total / len(subjects)
    grade = calculate_grade(percentage)
    result = "PASS" if percentage >= 35 else "FAIL"

    print("\n========== STUDENT REPORT ==========")
    print("Name:", name)
    print("Total:", total, "/ 500")
    print(f"Percentage: {percentage:.2f}%")
    print("Grade:", grade)
    print("Result:", result)

    if percentage < 60:
        print("Tip: Create a study timetable and spend extra time on weaker subjects.")
    else:
        print("Great work! Keep following your study plan.")

    print("====================================")


def main():
    print("STUDENT STUDY PLANNER & GRADE TRACKER")
    print("--------------------------------------")
    while True:
        add_student()
        again = input("\nDo you want to calculate another student? (yes/no): ").strip().lower()
        if again != "yes":
            print("Thank you for using the Grade Tracker!")
            break
        print()


if __name__ == "__main__":
    main()
