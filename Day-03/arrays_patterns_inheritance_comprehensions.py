"""Day 03 Python practice: arrays, patterns, inheritance and comprehensions.

Run this file with:
    python arrays_patterns_inheritance_comprehensions.py

The examples use sample data so the complete file can run without asking
for input. Input-based versions are included near the end as functions.
"""

from datetime import datetime


# ---------------------------------------------------------------------------
# 1. LIST / ARRAY PRACTICE
# ---------------------------------------------------------------------------

def find_min_max(numbers):
    """Return the minimum and maximum values in a non-empty list."""
    if not numbers:
        raise ValueError("The list must not be empty.")

    smallest = largest = numbers[0]
    for number in numbers:
        if number < smallest:
            smallest = number
        if number > largest:
            largest = number
    return smallest, largest


def second_largest(numbers):
    """Return the second-largest distinct value, or None if it doesn't exist."""
    unique_numbers = sorted(set(numbers))
    if len(unique_numbers) < 2:
        return None
    return unique_numbers[-2]


def remove_duplicates(numbers):
    """Remove duplicates while preserving the original order."""
    result = []
    for number in numbers:
        if number not in result:
            result.append(number)
    return result


def count_positive_negative(numbers):
    """Count positive, negative and zero values separately."""
    positive = negative = zero = 0
    for number in numbers:
        if number > 0:
            positive += 1
        elif number < 0:
            negative += 1
        else:
            zero += 1
    return positive, negative, zero


def count_duplicates(numbers):
    """Return a dictionary containing the frequency of each value."""
    frequency = {}
    for number in numbers:
        frequency[number] = frequency.get(number, 0) + 1
    return {number: count for number, count in frequency.items() if count > 1}


def sum_adjacent_differences(numbers):
    """Add the absolute differences between neighbouring list elements."""
    total = 0
    for index in range(1, len(numbers)):
        total += abs(numbers[index] - numbers[index - 1])
    return total


def demonstrate_lists():
    print("\n1. LIST / ARRAY PRACTICE")
    numbers = [7, 3, 9, 2, 8, 2, 5]
    print("List:", numbers)
    print("Maximum and minimum:", find_min_max(numbers))
    print("Second-largest distinct value:", second_largest(numbers))
    print("Without duplicates:", remove_duplicates(numbers))

    values = [1, 2, 3, -4, 0, 5, -3, 7]
    print("Positive, negative and zero counts:", count_positive_negative(values))
    print("Duplicate frequencies:", count_duplicates(numbers))
    print("Sum of adjacent absolute differences:", sum_adjacent_differences(numbers))

    sample = [1, 2, 3, 5, 5, 5, 1, 2, 4, 4, 4, 6, 6, 6]
    print("First index of 5:", sample.index(5))


# ---------------------------------------------------------------------------
# 2. PATTERN PRINTING
# ---------------------------------------------------------------------------

def print_number_square(size):
    for row in range(1, size + 1):
        for _ in range(size):
            print(row, end=" ")
        print()


def print_alphabet_square(size):
    """Print A, B, C... in rows. This example supports sizes 1 through 26."""
    if not 1 <= size <= 26:
        raise ValueError("Size must be between 1 and 26.")
    for row in range(1, size + 1):
        for _ in range(size):
            print(chr(64 + row), end=" ")
        print()


def print_lowercase_square(size):
    if not 1 <= size <= 26:
        raise ValueError("Size must be between 1 and 26.")
    for row in range(1, size + 1):
        for _ in range(size):
            print(chr(96 + row), end=" ")
        print()


def print_inverted_number_square(size):
    for row in range(size, 0, -1):
        for _ in range(size):
            print(row, end=" ")
        print()


def print_star_triangle(size):
    for row in range(1, size + 1):
        print("* " * row)


def print_alphabet_triangle(size):
    if not 1 <= size <= 26:
        raise ValueError("Size must be between 1 and 26.")
    for row in range(1, size + 1):
        print((chr(64 + row) + " ") * row)


def print_reverse_alphabet_triangle(size):
    if not 1 <= size <= 26:
        raise ValueError("Size must be between 1 and 26.")
    for row in range(1, size + 1):
        letter = chr(64 + size - row + 1)
        print((letter + " ") * (size - row + 1))


def print_centered_number_triangle(size):
    for row in range(1, size + 1):
        print(" " * (size - row) + (str(row) + " ") * row)


def demonstrate_patterns():
    print("\n2. PATTERN PRINTING (size = 3)")
    print("Number square:")
    print_number_square(3)
    print("Alphabet square:")
    print_alphabet_square(3)
    print("Lowercase square:")
    print_lowercase_square(3)
    print("Inverted number square:")
    print_inverted_number_square(3)
    print("Star triangle:")
    print_star_triangle(3)
    print("Alphabet triangle:")
    print_alphabet_triangle(3)
    print("Reverse alphabet triangle:")
    print_reverse_alphabet_triangle(3)
    print("Centered number triangle:")
    print_centered_number_triangle(3)


# ---------------------------------------------------------------------------
# 3. INHERITANCE
# ---------------------------------------------------------------------------

class College:
    def college_name(self):
        print("College: Example College")


class Student(College):
    def student_info(self):
        print("Student: Python learner")
        print("Branch: AI and Data Science")


class Exam(Student):
    def subjects(self):
        print("Subjects: Design Engineering, Mathematics, C Language")


class SubjectMarks:
    def __init__(self, math, design_engineering, c_language, english):
        self.math = math
        self.design_engineering = design_engineering
        self.c_language = c_language
        self.english = english


class PracticalMarks:
    def __init__(self, c_practical):
        self.c_practical = c_practical


class ClassTestMarks:
    def __init__(self, class_test):
        self.class_test = class_test


class Result(SubjectMarks, PracticalMarks, ClassTestMarks):
    """Multiple inheritance: Result receives data from three parent classes."""

    def __init__(self, math, design_engineering, c_language, english,
                 c_practical, class_test):
        SubjectMarks.__init__(self, math, design_engineering, c_language, english)
        PracticalMarks.__init__(self, c_practical)
        ClassTestMarks.__init__(self, class_test)

    def total(self):
        return (self.math + self.design_engineering + self.c_language
                + self.english + self.c_practical + self.class_test)

    def check_result(self):
        passed = (
            self.math >= 40
            and self.design_engineering >= 40
            and self.c_language >= 40
            and self.english >= 40
            and self.c_practical >= 20
            and self.class_test >= 30
        )
        print("Result:", "Pass" if passed else "Fail")
        print("Total marks:", self.total())


def demonstrate_inheritance():
    print("\n3. INHERITANCE")
    print("Single-level and multilevel inheritance:")
    student = Exam()
    student.college_name()
    student.student_info()
    student.subjects()

    print("Multiple inheritance:")
    result = Result(75, 68, 82, 71, 25, 35)
    result.check_result()


# ---------------------------------------------------------------------------
# 4. DATE, TIME AND COMPREHENSIONS
# ---------------------------------------------------------------------------

def demonstrate_date_and_comprehensions():
    print("\n4. DATE, TIME AND COMPREHENSIONS")
    current_time = datetime.now()
    print("Current date and time:", current_time.strftime("%d/%m/%y %H:%M:%S"))

    squares = [number * number for number in range(1, 11)]
    powers_of_two = [2 ** number for number in range(1, 6)]
    even_powers = [number for number in powers_of_two if number % 2 == 0]
    print("Squares:", squares)
    print("Powers of 2:", powers_of_two)
    print("Even powers:", even_powers)

    square_dictionary = {number: number * number for number in range(1, 6)}
    double_dictionary = {number: 2 * number for number in range(1, 6)}
    print("Square dictionary:", square_dictionary)
    print("Double dictionary:", double_dictionary)


# ---------------------------------------------------------------------------
# 5. INPUT CONVERSION AND STRING REPLACEMENT
# ---------------------------------------------------------------------------

def multiply_two_numbers_from_input():
    """Read two space-separated integers and print their product."""
    first, second = map(int, input("Enter two integers separated by a space: ").split())
    print("Product:", first * second)


def add_three_float_numbers_from_input():
    """Read three comma-separated decimal numbers and print their sum."""
    first, second, third = map(float, input("Enter three numbers separated by commas: ").split(","))
    print("Sum:", first + second + third)


def demonstrate_string_replace():
    text = "Python is difficult at first, but practice makes it easier."
    print("Original string:", text)
    print("After replacement:", text.replace("difficult", "interesting"))

    repeated_text = "abababab"
    print("Replace every 'a' with 'b':", repeated_text.replace("a", "b"))


# ---------------------------------------------------------------------------
# MAIN: RUN THE EXAMPLES
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    demonstrate_lists()
    demonstrate_patterns()
    demonstrate_inheritance()
    demonstrate_date_and_comprehensions()
    demonstrate_string_replace()

    # Uncomment either function call below when you want to practise input:
    # multiply_two_numbers_from_input()
    # add_three_float_numbers_from_input()
