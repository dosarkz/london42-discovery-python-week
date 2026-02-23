#!/usr/bin/env python3
import sys 

apx = "ism"

def appendToEnd(items):
    for param in items:
        match = param.find(apx)
        if match != -1:
            continue
        print(param + apx)
        
if len(sys.argv) > 1:
    appendToEnd(sys.argv[1:])
else:
    print("none") 