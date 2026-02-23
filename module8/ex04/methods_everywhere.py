#!/usr/bin/env python3
import sys

n = 8

def shrink(s):
    x = slice(n)
    print(s[x])

def enlarge(s):
    ch = "Z"
    l = len(s)
    if l < n:
        i = 0
        while i < (n - l): # fill char Z to to 8 lenght
            s += ch
            i += 1
    print(s)

args = sys.argv

if len(args) > 1 :
    for j in args[1:]:
        js = len(j)
        
        if js > n:
            shrink(j)
        elif js == n:
            print(j)
        else: 
            enlarge(j)
else:
    print("none")
