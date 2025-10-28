
# Name: Mya Davis
# Course Number: CIS261
# Lab Title: Iteration and Recursion

# Function 1: Iteration factorial using a for loop
def factorial_iterative(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

# Function 2: Recursive factorial
def factorial_recursive(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial_recursive(n - 1)

# Main program
print("This program calculates factorials using iteration and recursion.\n")

# Test numbers (as in your assignment screenshot, usually 1-5)
numbers = [1, 2, 3, 4, 5]

# Iterative results 
print("Using Iteration:")
for num in numbers:
    print(f"The factorial of {num} is {factorial_iterative(num)}")

print("\nUsing Recursion:")
for num in numbers:
    print(f"The factorial of {num} is {factorial_recursive(num)}")
