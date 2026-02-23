#!/usr/bin/env python3
import sys

def printArgs(items):
    for i in items[::-1]: 
        print(i)

if len(sys.argv) > 2 :
    printArgs(sys.argv)
else:
    print("none")

