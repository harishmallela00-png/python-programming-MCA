"""Experiment 6: Functions, Exception Handling and File Handling."""
from pathlib import Path

# 1. Function to find sum of squares
def sum_squares(numbers):
    return sum(number ** 2 for number in numbers)
print("Sum of squares:", sum_squares([1, 2, 3, 4]))

# 2. Function with default arguments
def student(name, course="MCA"):
    print("Name:", name, "Course:", course)
student("Rahul")

# 3. Recursive factorial
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)
print("Recursive factorial:", factorial(5))

# 4-5. Lambda functions
square = lambda n: n * n
add = lambda a, b: a + b
print("Square:", square(6), "Sum:", add(10, 20))

# 6-8. Exception handling
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Division by Zero Not Possible")

try:
    value = int("abc")
except ValueError:
    print("Please enter a valid integer")
except Exception as error:
    print("Unexpected error:", error)

# 9-14. File operations (uses a file in this experiment folder)
file_path = Path(__file__).with_name("sample.txt")
file_path.write_text("Python programming lab\nFunctions and file handling\n", encoding="utf-8")
print("File contents:\n", file_path.read_text(encoding="utf-8"))
with file_path.open("a", encoding="utf-8") as file:
    file.write("Appended line\n")
lines = file_path.read_text(encoding="utf-8").splitlines()
print("Line count:", len(lines))
print("Search word found:", any("Python" in line for line in lines))
copy_path = file_path.with_name("sample_copy.txt")
copy_path.write_text(file_path.read_text(encoding="utf-8"), encoding="utf-8")
print("Copied file to:", copy_path.name)

# 15. Student marks using functions
def calculate(mark1, mark2, mark3):
    total = mark1 + mark2 + mark3
    return total, total / 3
print("Student result:", calculate(80, 90, 85))
