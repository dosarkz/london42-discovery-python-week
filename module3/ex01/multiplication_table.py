#!/usr/bin/env python3
num = input("Enter a number\n")
num = int(num)

amount = 0
while amount < 10:
    sum = amount * num
    print(f"{amount} x {num} = {sum}")
    amount = amount + 1
