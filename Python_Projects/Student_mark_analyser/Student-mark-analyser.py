# Student_mark_analyser

MIN_MARK = 0
MAX_MARK = 100
MARKS_PER_STUDENT = 5

n = int(input("Enter the number of students: "))
students = []

for i in range(n):
    name = input(f"Enter the name of student {i+1}: ")

    while True:
        raw_marks = input(f"Enter exactly {MARKS_PER_STUDENT} marks for student {i+1} (space-separated): ")
        try:
            marks = list(map(int, raw_marks.split()))
        except ValueError:
            print("Please enter only whole numbers separated by spaces.")
            continue

        if len(marks) != MARKS_PER_STUDENT:
            print(f"Please enter exactly {MARKS_PER_STUDENT} marks.")
            continue

        invalid_marks = [m for m in marks if m < MIN_MARK or m > MAX_MARK]
        if invalid_marks:
            print(f"Marks must be between {MIN_MARK} and {MAX_MARK}. Invalid marks: {invalid_marks}")
            continue

        break

    students.append((name, marks))

print("-" * 40)
print("\nStudent Marks Analysis\n")
print("-" * 40)
for name, marks in students:
    total_marks = sum(marks)
    average_marks = total_marks / len(marks)
    highest_marks = max(marks)
    lowest_marks = min(marks)
    print(
        f"Student: {name}\n"
        f"\tTotal Marks: {total_marks}\n"
        f"\tAverage Marks: {average_marks}\n"
        f"\tHighest Marks: {highest_marks}\n"
        f"\tLowest Marks: {lowest_marks}\n"
    )

topper = []
for name, marks in students:
    if max(marks) > 80:
        topper.append(name)
print(f"Number of students who scored more than 80: {len(topper)}")