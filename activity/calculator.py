# <h1>Welcome to web dev class</h1>
# main

import math

"""
num1 = int(input("enter a first num? "))
num2 = int(input("enter a second number? "))
sign = input("enter an equation sign: + or - or * or / :  ")

if sign == "+":
    result = num1 + num2
elif sign == "-":
    result = num1 - num2
elif sign == "*":
    result = num1 * num2
elif sign == "+":
    result = num1 + num2



print(f"The answer is {result}")

"""


def add (a,b):
    return a+b
def subtract (a,b):
    return a-b
def multiply (a,b):
    return a*b
def div (a,b):
    return a/b
def sqrt(a):
    return math.sqrt(a)


num1 = int(input("enter a first num? "))
num2 = int(input("enter a second number? "))
sign = input("enter an equation sign: + or - or * or / :  ")

if sign == "+":
    result = add(num1, num2)
elif sign == "-":
    result = subtract(num1, num2)
elif sign == "*":
    result = multiply(num1, num2)
elif sign == "+":
    result = div(num1, num2)

print(f"The answer is {result}")



