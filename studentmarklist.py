"""Beginner example: student marks and basic Python functions."""

STUDENT_NAME = "Student"
COLLEGE = "College Name"
MARKS = [80, 75, 90, 85, 70]


def display_details():
    """Display the sample student's details."""
    print("\n--- STUDENT DETAILS ---")
    print("Name:", STUDENT_NAME)
    print("College:", COLLEGE)


def display_marks():
    """Display all subject marks."""
    print("\n--- STUDENT MARKS ---")
    for index, mark in enumerate(MARKS, start=1):
        print(f"Subject {index}: {mark}")


def calculate_total():
    """Return the sum of all marks."""
    return sum(MARKS)


def calculate_average():
    """Return the average mark, or zero for an empty list."""
    return calculate_total() / len(MARKS) if MARKS else 0


def highest_mark():
    """Return the highest mark, or None if no marks exist."""
    return max(MARKS) if MARKS else None


def lowest_mark():
    """Return the lowest mark, or None if no marks exist."""
    return min(MARKS) if MARKS else None


def check_result():
    """Print pass/fail using an average threshold of 50."""
    result = "PASS" if calculate_average() >= 50 else "FAIL"
    print("Result:", result)


def main():
    display_details()
    display_marks()
    print("\nTotal Marks:", calculate_total())
    print("Average Marks:", round(calculate_average(), 2))
    print("Highest Mark:", highest_mark())
    print("Lowest Mark:", lowest_mark())
    check_result()
    print("\nProgram completed successfully!")


if __name__ == "__main__":
    main()
