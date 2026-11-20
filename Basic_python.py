# 1. Check if a number is positive, negative, or zero.

num = int(input("Enter a number: "))

if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")


# 2. Check whether a number is even or odd.

num = int(input("Enter  number : "))

if num % 2 == 0:
    print("number is even")
else: 
    print ("number is odd")


# 3. Find the greater of two numbers.

n1 = int(input("enter 1st number: "))
n2 = int(input("enter 2nd number: "))

if n1>n2:
    print( "grater : " , n1)
else:
    print("grater : ", n2)


# 4. Find the greatest of three numbers.

n1 = int(input("enter 1st number: "))
n2 = int(input("enter 2nd number: "))
n3 = int(input("enter 3rd number: "))

if n1>n2:
    print( "grater : " , n1)
elif n3>n2:
    print("grate : ", n3)
else:
    print("grater : ", n2)


# 5. Check if a person is eligible to vote (age ≥ 18).

age = int (input("enter the age: "))

if age >= 18:
    print("person can vote..")
else:
    print("person cannot vote..")


# 6. Check whether a year is a leap year.

yr = int(input("Enter the year here : "))

if yr % 400 == 0 or (yr % 4 == 0 and yr % 100 != 0):
    print("year is leap year")
else:
    print("year is not leap year")


# 7. Check if a character is a vowel or consonant.

ch = input("Enter a character: ")

if ch == "a" or ch == "e" or ch == "i" or ch == "o" or ch == "u":
    print("character is vowel")
else:
    print("character is consonant")


# 8. Check whether a number is divisible by 5 and 11.

num = int(input("Enter a number: "))

if num % 5 == 0 and num % 11 == 0:
    print("number is divisible by 5 and 11")
else:
    print("number is not divisible by 5 and 11")


# 9. Check if a number is a multiple of both 3 and 7.

num = int(input("Enter a number: "))

if num % 3 == 0 and num % 7 == 0:
    print("number is multiple of 3 and 7")
else:
    print("number is not multiple of 3 and 7")


# 10. Assign grades based on marks.

marks = int(input("Enter marks: "))

if marks >= 90 and marks <= 100:
    print("Grade A")
elif marks >= 80:
    print("Grade B")
elif marks >= 70:
    print("Grade C")
elif marks >= 60:
    print("Grade D")
else:
    print("Grade F")


# 11. Check if a character is uppercase or lowercase.

ch = input("Enter a character: ")

if ch >= "A" and ch <= "Z":
    print("character is uppercase")
else:
    print("character is lowercase")


# 12. Find whether the entered alphabet is a vowel using if-elif.

ch = input("Enter an alphabet: ")

if ch == "a":
    print("vowel")
elif ch == "e":
    print("vowel")
elif ch == "i":
    print("vowel")
elif ch == "o":
    print("vowel")
elif ch == "u":
    print("vowel")
else:
    print("consonant")


# 13. Check if three sides can form a triangle.

a = int(input("enter 1st side: "))
b = int(input("enter 2nd side: "))
c = int(input("enter 3rd side: "))

if a + b > c and b + c > a and a + c > b:
    print("sides can form a triangle")
else:
    print("sides cannot form a triangle")


# 14. Determine the type of triangle.

a = int(input("enter 1st side: "))
b = int(input("enter 2nd side: "))
c = int(input("enter 3rd side: "))

if a == b and b == c:
    print("Equilateral triangle")
elif a == b or b == c or a == c:
    print("Isosceles triangle")
else:
    print("Scalene triangle")


# 15. Find the largest among four numbers.

n1 = int(input("enter 1st number: "))
n2 = int(input("enter 2nd number: "))
n3 = int(input("enter 3rd number: "))
n4 = int(input("enter 4th number: "))

if n1 > n2 and n1 > n3 and n1 > n4:
    print("largest : ", n1)
elif n2 > n3 and n2 > n4:
    print("largest : ", n2)
elif n3 > n4:
    print("largest : ", n3)
else:
    print("largest : ", n4)


# 16. Check whether a number is a three-digit number.

num = int(input("Enter a number: "))

if num >= 100 and num <= 999:
    print("number is three digit")
else:
    print("number is not three digit")


# 17. Calculate electricity bill using slab rates.

units = int(input("Enter electricity units: "))

if units <= 100:
    bill = units * 5
elif units <= 200:
    bill = units * 7
else:
    bill = units * 10

print("electricity bill : ", bill)


# 18. Calculate income tax based on income slabs.

income = int(input("Enter your income: "))

if income <= 250000:
    tax = 0
elif income <= 500000:
    tax = income * 0.05
elif income <= 1000000:
    tax = income * 0.20
else:
    tax = income * 0.30

print("income tax : ", tax)


# 19. Check if a student passes.

m1 = int(input("Enter marks of subject 1: "))
m2 = int(input("Enter marks of subject 2: "))
m3 = int(input("Enter marks of subject 3: "))

if m1 >= 35 and m2 >= 35 and m3 >= 35:
    print("student passes")
else:
    print("student fails")


# 20. Find whether a number is within a given range.

num = int(input("Enter a number: "))
start = int(input("Enter starting range: "))
end = int(input("Enter ending range: "))

if num >= start and num <= end:
    print("number is within range")
else:
    print("number is not within range")


# 21. Build a simple calculator using if-elif-else.

n1 = int(input("Enter 1st number: "))
n2 = int(input("Enter 2nd number: "))
op = input("Enter operator (+, -, *, /): ")

if op == "+":
    print("addition : ", n1 + n2)
elif op == "-":
    print("subtraction : ", n1 - n2)
elif op == "*":
    print("multiplication : ", n1 * n2)
elif op == "/":
    print("division : ", n1 / n2)
else:
    print("invalid operator")
# 22. Check if a year is a century leap year.

yr = int(input("Enter the year: "))

if yr % 100 == 0 and yr % 400 == 0:
    print("year is a century leap year")
else:
    print("year is not a century leap year")


# 23. Determine the season based on the month number.

month = int(input("Enter month number: "))

if month >= 3 and month <= 5:
    print("Spring")
elif month >= 6 and month <= 8:
    print("Summer")
elif month >= 9 and month <= 11:
    print("Autumn")
elif month == 12 or month == 1 or month == 2:
    print("Winter")
else:
    print("invalid month")


# 24. Find the number of days in a month.

month = int(input("Enter month number: "))

if month == 2:
    print("28 or 29 days")
elif month == 4 or month == 6 or month == 9 or month == 11:
    print("30 days")
elif month >= 1 and month <= 12:
    print("31 days")
else:
    print("invalid month")


# 25. Check if a password meets minimum conditions.

password = input("Enter password: ")

has_digit = False
has_upper = False

for ch in password:
    if ch >= "0" and ch <= "9":
        has_digit = True
    if ch >= "A" and ch <= "Z":
        has_upper = True

if len(password) >= 8 and has_digit and has_upper:
    print("password is valid")
else:
    print("password is invalid")


# 26. Determine ticket price based on age category.

age = int(input("Enter age: "))

if age < 5:
    print("ticket price : 0")
elif age <= 12:
    print("ticket price : 50")
elif age < 60:
    print("ticket price : 100")
else:
    print("ticket price : 60")


# 27. Calculate discount based on purchase amount.

amount = int(input("Enter purchase amount: "))

if amount >= 5000:
    discount = amount * 0.20
elif amount >= 3000:
    discount = amount * 0.10
elif amount >= 1000:
    discount = amount * 0.05
else:
    discount = 0

print("discount : ", discount)


# 28. Check if a person is eligible for a driving license.

age = int(input("Enter age: "))
eyesight = input("Is eyesight normal? (yes/no): ")

if age >= 18 and eyesight == "yes":
    print("person is eligible for driving license")
else:
    print("person is not eligible for driving license")


# 29. Create a login system with username and password validation.

username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin" and password == "1234":
    print("login successful")
else:
    print("invalid username or password")


# 30. Create a menu-driven program.

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Exit")

choice = int(input("Enter your choice: "))

if choice == 1:
    n1 = int(input("Enter 1st number: "))
    n2 = int(input("Enter 2nd number: "))
    print("addition : ", n1 + n2)

elif choice == 2:
    n1 = int(input("Enter 1st number: "))
    n2 = int(input("Enter 2nd number: "))
    print("subtraction : ", n1 - n2)

elif choice == 3:
    n1 = int(input("Enter 1st number: "))
    n2 = int(input("Enter 2nd number: "))
    print("multiplication : ", n1 * n2)

elif choice == 4:
    n1 = int(input("Enter 1st number: "))
    n2 = int(input("Enter 2nd number: "))
    print("division : ", n1 / n2)

elif choice == 5:
    print("Exit")

else:
    print("invalid choice")
