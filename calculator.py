# calculator.py

def calculate_total(marks):
    return sum(marks)


def calculate_percentage(marks):
    if len(marks) != 5:
        raise ValueError("Enter marks for exactly 5 subjects")

    for mark in marks:
        if not isinstance(mark, (int, float)) or isinstance(mark, bool):
            raise ValueError("Marks must be numbers")
        if mark < 0 or mark > 100:
            raise ValueError("Marks must be between 0 and 100")

    return calculate_total(marks) / 5


def calculate_grade(percentage):
    if percentage < 0 or percentage > 100:
        raise ValueError("Invalid percentage")

    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "F"


def check_result(marks):
    calculate_percentage(marks)

    if any(mark < 35 for mark in marks):
        return "Fail"

    return "Pass"
