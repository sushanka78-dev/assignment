# Q no 1
number = int(input("enter a number"))

if number > 1 and number < 100:
   print("Given number is between 1 and 100")
else
   print("Given number is not between 1 and 100")

# Q 2 even or odd

number = int(input("Enter any random number"))

 if number % 2 == 0:
    print("Your number is even")
else:
    print("Your number is odd")

# Qn3 
number = int(input('enter a number:'))
month = {1:'jan', 2:'feb',3:'mar',4:'apr',5:'may',6:'jun',7:'jul',8:'aug',9:'sep',10:'oct',11:'nov',12:'dec' }
if number in month 12<:
   print(month[number])
else:
   print('invalid number')


# Qn 3

marks = int(input("Enter your marks: "))

if marks < 25:
    print("Grade: F")
elif marks >= 25 and marks < 45:
    print("Grade: E")
elif marks >= 45 and marks < 50:
    print("Grade: D")
elif marks >= 50 and marks < 60:
    print("Grade: C")
elif marks >= 60 and marks < 80:
    print("Grade: B")
elif marks >= 80:
    print("Grade: A")
else:
    print("Invalid marks")


#Qn 4
 
number = int(input("Enter a number: "))

if number % 7 == 0:
    print("The number is divisible by 7")
else:
    print("The number is not divisible by 7")

# Qn 5
number = int(input("Enter a number: "))

if number % 7 == 0:
    print("The number is divisible by 7")
else:
    print("The number is not divisible by 7")


# Qn 6
num1 = int(input("Enter First Number: "))
num2 = int(input("Enter Second Number: "))
operator = input("Enter operator (+, -, *, /): ")

if operator == "+":
    print("Answer is:", num1 + num2)
elif operator == "-":
    print("The Answer is:", num1 - num2)
elif operator == "*":
    print("The Answer is:", num1 * num2)
elif operator == "/":
    if num2 != 0:
        print("The Answer is:", num1 / num2)
    else:
        print("Error: Division by zero is not allowed")
else:
    print("Invalid operator")



# Qn7

salary = int(input(" Enter a salary: "))
credit_score = int(input(" Enter a credit score: "))

if salary >= 50000 and credit_score >= 700:
    print("Eligible")
else:
    print("Not Eligible")

# Qn8

n = int(input(" Enter a number: "))

if n % 3 == 0 and n % 5 == 0:
    print("FizzBuzz")
elif n % 5 == 0:
    print("Buzz")
elif n % 3 == 0:
    print("Fizz")
else:
    print(n)

# Qn9
chr = input("Enter a character: ").lower()

if chr in ('a', 'e', 'i', 'o', 'u'):
    print("It is a vowel")
else:
    print("It is a consonant")


#Q no 10

marks = int(input("Enter your marks: "))

if marks > 100 or marks < 0:
    print("Invalid marks")
elif marks >= 90:
    print("Grade: A")
elif marks >= 80:
    print("Grade: B")
elif marks >= 70:
    print("Grade: C")
else:
    print("Result: Fail")

#Q no 11

age = int(input("Enter your age: "))

if age < 13:
    print("Child")
elif age <= 19:
    print("Teenager")
else:
    print("Adult")


# Qn 12

ch = input("Enter a character: ")

if ch.isupper():
    print("Uppercase letter")
elif ch.islower():
    print("Lowercase letter")
elif ch.isdigit():
    print("digit")
else:
    print("Special character")

# Qn 13
color = input("Enter a color (Red, Yellow, Green): ").lower()

if color == "red":
    print("Stop")
elif color == "yellow":
    print("Get Ready")
elif color == "green":
    print("Go")
else:
    print("Invalid color")


#Qn 14

age = int(input("Enter your age: "))
experience = int(input("Enter your experience (in years): "))

if age > 18 and experience >= 2:
    print("Eligible")
else:
    print("Not Eligible")

# Qn 15

temperature = float(input("Enter temperature in °C: "))

if temperature > 30:
    print("It's hot, stay hydrated!")
elif temperature >= 15 and temperature <= 30:
    print("Enjoy the weather!")
else:
    print("It's cold, wear warm clothes!")

#Qn 16

item = input("Enter menu option (Pizza, Burger, Pasta): ").lower()

if item == "pizza":
    print("Price: $10")
elif item == "burger":
    print("Price: $7")
elif item == "pasta":
    print("Price: $8")
else:
    print("Invalid menu option")

#Qn 17

height = float(input("Enter height in feet: "))

if height >= 6:
    print("Selected")
else:
    print("Not Selected")

#Qn 18
age = int(input("Enter your age: "))

if age >= 18:
    print("Allowed")
else:
    print("Not Allowed")

#Qn 19 
username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin" and password == "password123":
    print("Access Granted")
else:
    print("Access Denied")

#Qn 20

month = int(input("Enter month number (1-12): "))

if month in (12, 1, 2):
    print("Winter")
elif month in (3, 4, 5):
    print("Spring")
elif month in (6, 7, 8):
    print("Summer")
elif month in (9, 10, 11):
    print("Autumn")
else:
    print("Invalid month number")