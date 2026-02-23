#!/usr/bin/env python3
import sys 

def newArray(a, b):
    arr = []
    for i in range(a, b + 1):
        arr.append(a)
        a += 1
    return arr

if len(sys.argv) > 2:
    farg = int(sys.argv[1])
    sarg = int(sys.argv[2])
    if farg > sarg:
        print("none")
    else:
        print(newArray(farg, sarg))

else:
    print("none")