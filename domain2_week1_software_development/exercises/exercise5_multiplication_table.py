# Exercise 5: Print a multiplication table using a loop
number = int(input("Enter a number: "))
for multiplier in range(1, 11):
    print(f"{number} x {multiplier} = {number * multiplier}")
