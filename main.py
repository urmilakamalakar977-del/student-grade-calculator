
from calculator import (
    calculate_total,
    calculate_percentage,
    calculate_grade,
    check_result
)

print("===== STUDENT GRADE CALCULATOR =====")

marks = []

for i in range(5):
    mark = float(input(f"Enter marks for subject {i + 1}: "))
    marks.append(mark)

try:
    total = calculate_total(marks)
    percentage = calculate_percentage(marks)
    grade = calculate_grade(percentage)
    result = check_result(marks)

    print("\n===== RESULT =====")
    print("Total Marks:", total, "/ 500")
    print("Percentage:", percentage, "%")
    print("Grade:", grade)
    print("Result:", result)

except ValueError as error:
    print("Error:", error)
