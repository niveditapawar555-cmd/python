#1.Write a program to check whether a number is positive, negative, or zero.

"""a =int(input("enter the value:"))

if(a>0):
    print("number is positive")
else:
    print("number is negetive")    """

#2. Take a number from the user and check if it is even or odd.

"""a =int(input("enter the value:"))
if(a%2==0):
  print("number is even")
else:
    print("number is odd")"""

#3. Write a program to find the greatest of two numbers.

"""a =int(input("enter the 1st value:"))
b =int(input("enter the 2nd value:"))

if(a>b):
    print("1st value is greater")
else:
    print("2nd value is greater")"""

#4. Write a program to find the greatest of three numbers.

"""a =int(input("enter the 1st value:"))
b =int(input("enter the 2nd value:"))
c =int(input("enter the 3rd value:"))

if(a>b and a>c):
  print("1st element is greater")
elif(b>a and b>c):
   print("2nd element is greater")
else:
   print("3rd element is greater")"""

#5.Take the age of a person and check if they are eligible to vote (18 or above).

"""age=int(input("enter the age of person:"))

if(age >= 18):
    print("person is eligible to vote")
else:
    print("person is not eligible to vote")"""

#6. Write a program that asks marks of a student and prints their grade using this rule:

marks=int(input("enter the marks:"))
if(marks>=90 and marks<=100):
    print("you have secured A grade")
elif(marks>=75 and marks<=89):
    print("you have secured B grade")  
elif(marks>=50 and marks<=74):
    print("you have secured C grade")
else:
    print("you are fail")
