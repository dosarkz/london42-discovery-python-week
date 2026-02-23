#!/usr/bin/env python3
fNum = input("Give me the first number: ")
sNum = input("Give me the second number: ")
fNum = int(fNum)
sNum = int(sNum)


def adding(a, b):
    return a + b

def substracting(a, b):
    return a - b

def dividing(a, b):
    return int(a / b)

def multiplying(a, b):
    return a * b

print("Thank you!")
print(f"{fNum} + {sNum} = {adding(fNum,sNum)}")
print(f"{fNum} - {sNum} = {substracting(fNum,sNum)}")
print(f"{fNum} / {sNum} = {dividing(fNum,sNum)}")
print(f"{fNum} * {sNum} = {multiplying(fNum,sNum)}")








