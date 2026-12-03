# Assignment 1 - Question 15
# Run this file with Python 3.

marks = [float(input(f"Enter marks for subject {i}: ")) for i in range(1, 6)]
total = sum(marks)
print("Total =", total)
print("Average =", total / 5)
