#!/usr/bin/env python3
num = input("Enter a number less than 25 \n")
num = int(num)

if num > 25:
    print("Error")

while num <= 25:
    print(f"inside the loop, my variable is {num}")
    num = num + 1
