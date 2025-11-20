'''Name:Harshita Keswani
Enrollment:0157AL231089
Batch:2027
Batch Time:10.30-12.10'''


#Write a program to check whether a number is positive, negative, or zero.
num=int(input("enter a no: "))
if num>0:
    print("Number is positive")
elif num<0:
    primt("Number is negative")
else:
    print("Number is zero")
print()

#Write a program to check whether a number is even or odd.
num=int(input("enter a no to check odd even: "))
if num%2==0:
    print("Number is even")
else:
    print("Number is odd")
print()

#Write a program to check if a given year is a leap year or not.
year=int(input("enter a year: "))
if year%4==0 and year%100!=0:
    print("Year is leap")
elif year%400==0:
    print("Year is leap")
else:
    print("Year is not leap")
print()

#Write a program to find the greatest of two numbers.
a=int(input("enter first no: "))
b=int(input("enter second no: "))
if a>b:
    print(a,"is greatest")
else:
    print(b,"is greatest")
print()

#Write a program to check whether a person is eligible to vote (age >= 18).
age=int(input("enter your age: "))
if age>=18:
    print("You are eligible to vote")
else:
    print("You are not eligible to vote")
print()

#Write a program to check whether a given character is a vowel or consonant.
char=input("Enter character: ").lower()
vowels=["a","e","i","o","u"]
if char.isalpha()==True:
    if char in vowels:
        print(char,"is vowel")
    else:
        print(char,"is consonant")
print()

#Write a program to check if a number is divisible by 5.
num=int(input("enter a no: "))
if num%5==0:
    print("Number is divisible by 5")
else:
    print("Number is not divisible by 5")
print()

#Write a program to determine whether a given number is a single-digit, two-digit, or more than two-digit number.
num=input("enter a no: ")
digit=len(num)
if digit==1:
    print("Single digit number")
elif digit==2:
    print("Two digit number")
else:
    print(digit,"digit number")
print()

#Write a program to check whether a student has passed or failed (passing marks = 40).
marks=int(input("enter student marks: "))
if marks>=40:
    print("Pass")
else:
    print("Fail")
print()

#Write a program to find whether the entered number is a multiple of both 3 and 7.
num=int(input("enter a no: "))
if num%3==0 and num%7==0:
    print("Number is divisible by 3 and 7 ")
else:
    print("Number is not divisible by 3 and 7")
print()

#Write a program to find the greatest among three numbers.
a=int(input("enter first no: "))
b=int(input("enter second no: "))
c=int(input("enter third no: "))
if a>b and b>c:
    print(a,"is greatest")
elif b>a and b>c:
    print(b,"is greatest")
else:
    print(c,"is greatest")
print()

#Write a program to classify a person based on age: Child (<13), Teenager (13-19), Adult (20-59), Senior (60+).
age=int(input("enter your age: "))
if age<13:
    print("You are a child")
elif age>=13 and age<19:
    print("You are a teenager")
elif age>19 and age<60:
    print("You are an adult")
else:
    print("You are a senior")
print()

'''Write a program to assign grades based on marks:

90-100: A,
75-89: B,
50-74: C,
35-49: D,
<35: Fail.'''
marks=int(input("enter student marks: "))
if marks>=90 and marks<=100:
    print("A")
elif marks>=75 and marks<=90:
    print("B")
elif marks>=50 and marks<=74:
    print("C")
elif marks>=35 and marks<49:
    print("D")
else:
    print("Fail")
print()

#Write a program to check the type of triangle (equilateral, isosceles, or scalene) based on sides.
a=int(input("Enter first side: "))
b=int(input("Enter second side: "))
c=int(input("Enter third side: "))
if a==b==c:
    print("Equilateral triangle")
elif a==b or b==c or c==a:
    print("Isosceles triangle")
else:
    print("Scalene triangle")
print()

#Write a program to check if a character is uppercase, lowercase, digit, or special symbol.
char=input("Enter character: ")
if char.isupper()==True:
    print("Uppercase")
elif char.islower()==True:
    print("Lowercase")
elif char.isdigit():
    print("Digit")
else:
    print("Special symbol")
print()

'''Write a program to calculate electricity bill based on units:

Up to 100 units: ₹5 per unit,
101–200 units: ₹7 per unit,
Above 200 units: ₹10 per unit.'''

units=int(input("Enter no of units: "))
if units<=100:
    bill=(units*5)
elif units>100 and units<=200:
    bill=(100*5)+((units-100)*7)
else:
    bill=(100*5)+(100*7)+((units-200)*10)
print(bill)
print()

#Write a program to determine the largest of four numbers using nested if.
a=int(input("enter first no: "))
b=int(input("enter second no: "))
c=int(input("enter third no: "))
d=int(input("enter fourth no: "))
if a>b:
    if a>c:
        if a>d:
            print(a,"is greatest")
        else:
            print(d,"is greatest")
    else:
        if c>d:
            print(c,"is greatest")
        else:
            print(d,"is greatest")
else:
    if b>c:
        if b>d:
            print(b,"is greatest")
        else:
            print(d,"is greatest")
    else:
        if c>d:
            print(c,"is greatest")
        else:
            print(d,"is greatest")
print()

#Write a program to check if a given year is a century year and also a leap year.
year=int(input("enter a year: "))
if year%100==0:
    print("It is a century year")
    if year%400==0:
        print("Year is leap")
    else:
        print("Year is not leap")
else:
    print("It is not a century year")
print()

#Write a program to classify BMI value: Underweight (<18.5), Normal (18.5-24.9), Overweight (25-29.9), Obese (30+).
bmi=float(input("Enter your weight: "))
if bmi<18.5:
    print("Underweight")
elif bmi>=18.5 and bmi<24.9:
    print("Normal")
elif bmi>=25 and bmi<29.9:
    print("Overweight")
else:
    print("Obese")
print()

#Write a program to display the smallest number among three using nested if.
a=int(input("enter first no: "))
b=int(input("enter second no: "))
c=int(input("enter third no: "))
if a>b:
    if a>c:
        print(a,"is greatest")
    else:
        print(c,"is greatest")
else:
    if b>c:
        print(b,"is greatest")
    else:
        print(c,"is greatest")
print()

'''Write a program using a for loop to print all Armstrong numbers between 100 and 999. (Armstrong number:
sum of cubes of digits equals the number itself. Example: 153 => 13+53+33 = 153).'''

for num in range(100, 1000):   
    order = len(str(num))     
    sum = 0
    for digit in str(num):     
        sum += int(digit) ** order

    if sum == num:
        print(num)
print()

#Write a program to generate and display the first n prime numbers using a for loop.
n = int(input("Enter how many prime numbers you want: "))
count = 0   
print("First prime numbers are:")
for num in range(2, n):   
    is_prime = True
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        print(num, end=" ")
print()
    
#Write a program to display all numbers from 1 to 500 that are divisible by 3, but the sum of their digits should not exceed 10.
for num in range(1,501):
    if num%3==0:
        sum=0
        for n in str(num):
            sum+=int(n)
        if sum<10:
            print(num)
print()

#Write a program using a for loop to print a pyramid of stars (*) of height n. :
n=int(input("enter height of pyramid: "))
for i in range(n+1):
    print("*"*((2*i)-1))
    print(" "*(n-i),end=" ")
print()

#Write a program to accept a string and check whether it is a pangram (contains all 26 alphabets at least once) using a for loop.
string = input("Enter a string: ").lower()
alphabets = "abcdefghijklmnopqrstuvwxyz"
found = set()
for ch in string:
    if ch in alphabets:
        found.add(ch)
if len(found) == 26:
    print("The string is a pangram.")
else:
    print("The string is not a pangram.")
print()

'''Write a program using a for loop to print all twin primes between 1 and 100. (Twin primes: pairs of prime
numbers with a difference of 2, e.g., (3,5), (11,13))'''
for num in range(2, 100):
    is_prime = True
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break
    
    if is_prime:
        next_prime = num + 2
        is_next_prime = True
        for j in range(2, next_prime):
            if next_prime % j == 0:
                is_next_prime = False
                break

        if is_next_prime and next_prime <= 100:
            print(f"({num}, {next_prime})")
print()

'''Write a program that accepts a number from the user and prints whether it is a Harshad number (number
divisible by the sum of its digits) using a for loop.'''
num=int(input("Enter a number: "))
sum=0
for n in str(num):
    sum+=int(n)
if num%sum==0:
    print("Harshad number")
else:
    print("Not a harshad number")
print()

#Write a program using a for loop to display the sum of the series:1^2 + 2^2 + 3^2 + ... + n^2
n = int(input("Enter number: "))
sum=0
for i in range(1,n+1):
    sum+=i**2
print(sum)
print()

#Write a program to generate Pascal’s Triangle up to n rows using a for loop.
n = int(input("Enter number of rows: "))
for i in range(n):
    print(" " * (n - i), end="")
    value = 1
    for j in range(i + 1):
        print(value, end=" ")
        value = value * (i - j) // (j + 1)
    print()
print()

'''Write a program that accepts a number from the user and prints whether it is a Strong number (sum of
factorials of digits = number itself) using a for loop. Example: 145 => 1! + 4! + 5! = 145.'''
num = int(input("Enter a number: "))
original = num
sum = 0

for digit in str(num):
    fact = 1
    d = int(digit)
    for i in range(1, d + 1):
        fact *= i
    sum += fact

if sum == original:
    print(f"{original} is a strong number.")
else:
    print(f"{original} is not a strong number.")
print()

'''Write a program using a while loop to find the reverse of a number and check if the reversed number is
prime. Example: Input = 73 → Reverse = 37 → Prime.'''
num = int(input("Enter a number: "))
original = num

rev = 0
while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num //= 10

print(f"Reverse of {original} is {rev}")

is_prime = True
if rev < 2:
    is_prime = False
else:
    for i in range(2, rev):
        if rev % i == 0:
            is_prime = False
            break

if is_prime:
    print(f"{rev} is a Prime number.")
else:
    print(f"{rev} is NOT a Prime number.")
print()

#Write a program that continues to accept numbers from the user until the sum of digits of all numbers entered becomes greater than 100.

sum=0
while sum<100:
    num = int(input("Enter a number: "))
    digit_sum = 0
    for digit in str(num):
        digit_sum += int(digit)
    
    sum += digit_sum
    print(f"Sum of digits = {digit_sum}, Total so far = {sum}")

print("Stopped! Total sum of digits is greater than 100.")
print()

'''Write a program using a while loop to check whether a number is a Duck number (a number containing zero
but not starting with zero, e.g., 202, 1203).'''
num = int(input("Enter a number: "))
if str(num)[0] == '0':
    print(f"{num} is NOT a Duck number (starts with zero).")
else:
    i = 0
    found_zero = False
    while i < len(str(num)):
        if str(num)[i] == '0':
            found_zero = True
            break
        i += 1

    if found_zero:
        print(f"{num} is a Duck number.")
    else:
        print(f"{num} is NOT a Duck number.")
print()

'''Write a program using a while loop to accept a number and check if it is a Happy number. (A number is
happy if repeatedly replacing it with the sum of squares of its digits eventually reaches 1). Example: 19 is a
happy number.'''
num = int(input("Enter a number: "))
original = num
seen = set()   

while num != 1 and num not in seen:
    seen.add(num)
    sum_sq = 0
    
    while num > 0:
        digit = num % 10
        sum_sq += digit * digit
        num //= 10
    
    num = sum_sq   

if num == 1:
    print(f"{original} is a Happy number.")
else:
    print(f"{original} is NOT a Happy number.")
print()

#Write a program using a while loop to find the largest prime factor of a given number.
num = int(input("Enter a number: "))
original = num
factor = 2
largest = 1

while num > 1:
    if num % factor == 0:   
        largest = factor
        num //= factor      
    else:
        factor += 1        

print(f"Largest prime factor of {original} is {largest}")
print()

#Write a program to repeatedly accept a string from the user until the string entered is a palindrome.
while True:
    s = input("Enter a string: ")
    if s == s[::-1]:
        print(f"'{s}' is a palindrome. Program ends.")
        break
    else:
        print(f"'{s}' is not a palindrome. Try again!\n")
print()

'''Write a program using a while loop to compute the sum of digits of a number until the result becomes a
single-digit number (Digital root). Example: 9875 => 9+8+7+5=29 => 2+9=11 => 1+1=2.'''
num = int(input("Enter a number: "))

while num >= 10:   
    sum_digits = 0
    temp = num
    
    while temp > 0:   
        sum_digits += temp % 10
        temp //= 10
    
    num = sum_digits  

print("Digital Root:", num)
print()

'''Write a program using a while loop to generate the Collatz sequence for a given number. (Rule: If n is even
=> n/2, if odd => 3n+1. Continue until n=1).'''
n = int(input("Enter a number: "))

print("Collatz sequence:")

while n != 1:
    print(n, end=" ")
    if n % 2 == 0:   
        n = n // 2
    else:            
        n = 3 * n + 1

print(1)  
print()

'''Write a program using a while loop to accept a number and check whether it is a Kaprekar number.
(Kaprekar number: if square of the number can be split into two parts whose sum equals the number.
Example: 452=2025 => 20+25=45).'''

num = int(input("Enter a number: "))
sq = num * num
sq_str = str(sq) 
d = len(str(num))  

# split into two parts (left and right)
right = int(sq_str[-d:]) if d <= len(sq_str) else 0
left = int(sq_str[:-d]) if sq_str[:-d] != "" else 0

if left + right == num:
    print(num, "is a Kaprekar number.")
else:
    print(num, "is not a Kaprekar number.")
print()

'''Write a program to simulate an ATM machine using a while loop where a user can:
• Check balance
• Deposit money
• Withdraw money (only if balance is sufficient)
• Exit
Continue until the user chooses to exit.'''
balance = 0  

while True:
    print("\n===== ATM Menu =====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")
    
    choice = int(input("Enter your choice (1-4): "))
    
    if choice == 1:   
        print("Your balance is:", balance)
    
    elif choice == 2:   
        amount = int(input("Enter amount to deposit: "))
        if amount > 0:
            balance += amount
            print("Deposited:", amount, "| New Balance:", balance)
        else:
            print("Invalid deposit amount!")
    
    elif choice == 3: 
        amount = int(input("Enter amount to withdraw: "))
        if amount <= balance and amount > 0:
            balance -= amount
            print("Withdrawn:", amount, "| New Balance:", balance)
        else:
            print("Insufficient balance or invalid amount!")
    
    elif choice == 4:   
        print("Thank you for using the ATM. Goodbye!")
        break
    
    else:
        print("Invalid choice! Please enter 1–4.")
        





