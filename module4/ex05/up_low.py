#!/usr/bin/env python3
im = input()

def changeVowelCase(a):
    if a.isupper():
        return a.lower()
    else:
        return a.upper()
str = ""
for i in im:
    str += changeVowelCase(i)

print(str)


