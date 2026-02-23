#!/usr/bin/env python3
firstNum = input("Enter the first number:")
secondNum = input("Enter the second number:")
mult = int(firstNum) * int(secondNum)
print(f"{firstNum} x {secondNum} = {mult}")

if mult > 0:
    result = "The result is positive."
elif mult < 0:
    result = "The result is negative."
elif mult == 0 :
    result = "The result is positive and negative."

print(result)
