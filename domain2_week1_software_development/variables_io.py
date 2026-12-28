"""Practise variables, data types, input, conversion and output."""
name = input("Enter your name: ")
age_text = input("Enter your age: ")

try:
    age = int(age_text)
except ValueError:
    print("Age must be entered as a whole number.")
else:
    next_age = age + 1
    print(f"Hello, {name}!")
    print(f"Your age next year will be {next_age}.")
    print("Data types:", type(name).__name__, "and", type(age).__name__)
