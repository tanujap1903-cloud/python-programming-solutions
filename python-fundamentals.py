# Q1. Find the data type of every value in a mixed list.

my_list = [10, 20.5, "Python", True, 5+2j]

for value in my_list:
    print(value, ":", type(value))


# Q2. Convert a nested list into a tuple of tuples.

my_list = [[10, 20], [30, 40], [50, 60]]

result = tuple(tuple(i) for i in my_list)

print(result)


# Q3. Remove all duplicate values from a mixed list while preserving the original order.

my_list = [10, "Python", 20, "Java", 10, "Python", 30, "Java"]

result = []

for value in my_list:
    if value not in result:
        result.append(value)

print(result)


# Q4. Check whether a number is a power of 2 using operators.

num = int(input("Enter a number: "))

if num > 0 and (num & (num - 1)) == 0:
    print(num, "is a power of 2")
else:
    print(num, "is not a power of 2")


# Q5. Swap two numbers using bitwise XOR.

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

a = a ^ b
b = a ^ b
a = a ^ b

print("After swapping:")
print("a =", a)
print("b =", b)


# Q6. Find whether a number is divisible by both 4 and 6 using logical operators.

num = int(input("Enter a number: "))

if num % 4 == 0 and num % 6 == 0:
    print(num, "is divisible by both 4 and 6")
else:
    print(num, "is not divisible by both 4 and 6")


# Q8. Check whether three sides can form a triangle.

a = int(input("Enter first side: "))
b = int(input("Enter second side: "))
c = int(input("Enter third side: "))

if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
    print("These sides can form a triangle")
else:
    print("These sides cannot form a triangle")


# Q9. Determine the type of triangle.

a = int(input("Enter first side: "))
b = int(input("Enter second side: "))
c = int(input("Enter third side: "))

if a <= 0 or b <= 0 or c <= 0 or a + b <= c or a + c <= b or b + c <= a:
    print("Invalid triangle")

elif a == b and b == c:
    print("Equilateral Triangle")

elif a == b or b == c or a == c:
    print("Isosceles Triangle")

else:
    print("Scalene Triangle")


# Q10. Create a simple ATM menu.

balance = 5000

print("----- ATM MENU -----")
print("1. Withdraw")
print("2. Deposit")
print("3. Balance")

choice = int(input("Enter your choice: "))

if choice == 1:
    amount = int(input("Enter withdrawal amount: "))

    if amount > 0 and amount <= balance:
        balance = balance - amount
        print("Withdrawal successful")
        print("Remaining balance:", balance)
    else:
        print("Invalid amount or insufficient balance")

elif choice == 2:
    amount = int(input("Enter deposit amount: "))

    if amount > 0:
        balance = balance + amount
        print("Deposit successful")
        print("Updated balance:", balance)
    else:
        print("Invalid deposit amount")

elif choice == 3:
    print("Your balance is:", balance)

else:
    print("Invalid choice")


# Q11. Calculate income tax based on different tax slabs.

income = float(input("Enter your annual income: "))

if income <= 300000:
    tax = 0

elif income <= 600000:
    tax = (income - 300000) * 0.05

elif income <= 900000:
    tax = 15000 + (income - 600000) * 0.10

elif income <= 1200000:
    tax = 45000 + (income - 900000) * 0.15

else:
    tax = 90000 + (income - 1200000) * 0.20

print("Annual Income:", income)
print("Income Tax:", tax)


# Q12. Create a menu-driven calculator using if-elif.

print("----- CALCULATOR -----")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = int(input("Enter your choice: "))

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

if choice == 1:
    print("Addition:", a + b)

elif choice == 2:
    print("Subtraction:", a - b)

elif choice == 3:
    print("Multiplication:", a * b)

elif choice == 4:
    if b != 0:
        print("Division:", a / b)
    else:
        print("Cannot divide by zero")

else:
    print("Invalid choice")


# Q13. Print all prime numbers between 1 and n.

n = int(input("Enter a number: "))

print("Prime numbers between 1 and", n, "are:")

for num in range(2, n + 1):
    count = 0

    for i in range(1, num + 1):
        if num % i == 0:
            count += 1

    if count == 2:
        print(num, end=" ")


# Q14. Find the factorial of a number using a loop.

num = int(input("Enter a number: "))

fact = 1

if num < 0:
    print("Factorial is not defined for negative numbers")
else:
    for i in range(1, num + 1):
        fact = fact * i

    print("Factorial of", num, "is:", fact)


# Q15. Print the Fibonacci series up to n terms.

n = int(input("Enter number of terms: "))

a = 0
b = 1

print("Fibonacci Series:")

for i in range(n):
    print(a, end=" ")
    a, b = b, a + b


# Q16. Check whether a number is an Armstrong number.

num = int(input("Enter a number: "))

temp = num
digits = len(str(num))
total = 0

if num < 0:
    print("Not an Armstrong number")
else:
    while temp > 0:
        digit = temp % 10
        total = total + digit ** digits
        temp = temp // 10

    if total == num:
        print(num, "is an Armstrong number")
    else:
        print(num, "is not an Armstrong number")


# Q17. Reverse a number and check if it is a palindrome.

num = int(input("Enter a number: "))

temp = num
reverse = 0

while temp > 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp = temp // 10

print("Reverse number:", reverse)

if num >= 0 and num == reverse:
    print(num, "is a palindrome")
else:
    print(num, "is not a palindrome")


# Q18. Find the Greatest Common Divisor (GCD) of two numbers.

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

x = abs(a)
y = abs(b)

while y != 0:
    x, y = y, x % y

print("GCD of", a, "and", b, "is:", x)


# Q19. Check if a string is a palindrome.

def palindrome():
    text = input("Enter a string: ")

    if text.lower() == text[::-1].lower():
        print(text, "is a palindrome")
    else:
        print(text, "is not a palindrome")


palindrome()


# Q20. Count vowels and consonants in a string.

def count_vowels_consonants():
    text = input("Enter a string: ")

    vowels = 0
    consonants = 0

    for ch in text.lower():
        if ch.isalpha():
            if ch in "aeiou":
                vowels += 1
            else:
                consonants += 1

    print("Vowels:", vowels)
    print("Consonants:", consonants)


count_vowels_consonants()


# Q21. Calculate Simple Interest and Compound Interest.

def calculate_interest():
    p = float(input("Enter principal amount: "))
    r = float(input("Enter rate of interest: "))
    t = float(input("Enter time in years: "))

    si = (p * r * t) / 100

    ci = p * (1 + r / 100) ** t - p

    print("Simple Interest:", si)
    print("Compound Interest:", round(ci, 2))


calculate_interest()


# Q22. Return all factors of a number.

def find_factors(num):
    factors = []

    for i in range(1, num + 1):
        if num % i == 0:
            factors.append(i)

    return factors


num = int(input("Enter a number: "))

if num > 0:
    print("Factors:", find_factors(num))
else:
    print("Enter a positive number")


# Q23. Find the second-largest number in a list.

def second_largest(numbers):
    unique_numbers = list(set(numbers))

    if len(unique_numbers) < 2:
        return None

    unique_numbers.sort()

    return unique_numbers[-2]


numbers = [10, 25, 5, 40, 30, 40]

result = second_largest(numbers)

if result is not None:
    print("Second largest number:", result)
else:
    print("Second largest number does not exist")


# Q24. Merge two lists without duplicates.

list1 = [10, 20, 30, 40]
list2 = [30, 40, 50, 60]

result = []

for num in list1 + list2:
    if num not in result:
        result.append(num)

print("Merged list:", result)


# Q25. Find the second-largest and second-smallest elements.

numbers = [10, 20, 5, 40, 30, 50]

unique_numbers = sorted(set(numbers))

if len(unique_numbers) >= 2:
    print("Second smallest:", unique_numbers[1])
    print("Second largest:", unique_numbers[-2])
else:
    print("Not enough unique elements")


# Q26. Rotate a list to the left by k positions.

numbers = [10, 20, 30, 40, 50]

k = int(input("Enter rotation positions: "))

k = k % len(numbers)

result = numbers[k:] + numbers[:k]

print("Original list:", numbers)
print("Rotated list:", result)


# Q27. Separate even and odd numbers into two lists.

numbers = [10, 15, 20, 25, 30, 35, 40]

even = []
odd = []

for num in numbers:
    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)

print("Even numbers:", even)
print("Odd numbers:", odd)


# Q28. Find the common elements between two lists.

list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 50, 60, 70]

common = []

for num in list1:
    if num in list2 and num not in common:
        common.append(num)

print("Common elements:", common)


# Q29. Count the frequency of each element in a tuple.

my_tuple = (10, 20, 10, 30, 20, 10, 40, 30)

for item in set(my_tuple):
    print(item, ":", my_tuple.count(item))


# Q30. Find union, intersection, and difference of two sets.

set1 = {10, 20, 30, 40, 50}
set2 = {30, 40, 50, 60, 70}

print("Union:", set1.union(set2))

print("Intersection:", set1.intersection(set2))

print("Difference:", set1.difference(set2))


# Q31. Check whether one set is a subset of another.

set1 = {10, 20, 30}
set2 = {10, 20, 30, 40, 50}

if set1.issubset(set2):
    print("Set1 is a subset of Set2")
else:
    print("Set1 is not a subset of Set2")


# Q32. Count the frequency of words in a sentence.

sentence = input("Enter a sentence: ")

words = sentence.lower().split()

frequency = {}

for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

print("Word Frequency:", frequency)


# Q33. Create a dictionary from two lists.

keys = ["name", "age", "city"]
values = ["Tanuja", 21, "Nashik"]

my_dict = dict(zip(keys, values))

print("Dictionary:", my_dict)


# Q34. Sort a dictionary by its values.

my_dict = {
    "Apple": 50,
    "Banana": 20,
    "Mango": 40,
    "Orange": 30
}

sorted_dict = dict(sorted(my_dict.items(), key=lambda x: x[1]))

print("Sorted Dictionary:", sorted_dict)


# Q35. Count lines, words and characters in a file.

file = open("sample.txt", "r")

content = file.read()

lines = content.splitlines()
words = content.split()
characters = len(content)

print("Number of lines:", len(lines))
print("Number of words:", len(words))
print("Number of characters:", characters)

file.close()


# Q36. Copy even-numbered lines into another file.

with open("input.txt", "r") as file:
    lines = file.readlines()

with open("output.txt", "w") as file:
    for i in range(len(lines)):
        if (i + 1) % 2 == 0:
            file.write(lines[i])

print("Even-numbered lines copied successfully!")


# Q37. Handle invalid integer input using try-except.

try:
    num = int(input("Enter an integer: "))
    print("Number:", num)

except ValueError:
    print("Invalid input! Please enter an integer.")


# Q38. Handle file-not-found errors.

try:
    file = open("sample.txt", "r")

    content = file.read()

    print(content)

    file.close()

except FileNotFoundError:
    print("Error: File not found!")


# Q39. Random password generator.

import random
import string

length = int(input("Enter password length: "))

characters = string.ascii_letters + string.digits + string.punctuation

password = ""

for i in range(length):
    password += random.choice(characters)

print("Generated Password:", password)


# Q40. Calculate days between two dates.

from datetime import datetime

date1 = input("Enter first date (DD-MM-YYYY): ")
date2 = input("Enter second date (DD-MM-YYYY): ")

d1 = datetime.strptime(date1, "%d-%m-%Y")
d2 = datetime.strptime(date2, "%d-%m-%Y")

difference = abs((d2 - d1).days)

print("Number of days:", difference)