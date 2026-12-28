# Exercise 3: Display a simple grade from a mark
mark = float(input("Enter mark (0 to 100): "))
if mark < 0 or mark > 100:
    print("Invalid mark")
elif mark >= 90:
    print("Grade: A")
elif mark >= 75:
    print("Grade: B")
elif mark >= 60:
    print("Grade: C")
else:
    print("Grade: Needs improvement")
