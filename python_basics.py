
# Python Problem Solving
# Author: Poojith Kumar

# 1. Variables
name = "Poojith Kumar"
print("Welcome", name)

# 2. Even or Odd
num = 10

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")

# 3. Factorial
n = 5
fact = 1

for i in range(1, n + 1):
    fact *= i

print("Factorial:", fact)

# 4. Reverse a String
text = "Python"
print("Reversed:", text[::-1])

# 5. Prime Number
number = 17
is_prime = number > 1

for i in range(2, int(number ** 0.5) + 1):
    if number % i == 0:
        is_prime = False
        break

print("Prime Number:", is_prime)

# 6. Fibonacci Series
a, b = 0, 1

for i in range(7):
    print(a, end=" ")
    a, b = b, a + b

# 7. Find Largest Number
numbers = [10, 25, 8, 40, 15]
print("\nLargest:", max(numbers))
