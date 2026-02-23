#!/usr/bin/env python3
import sys 

def displayParams(items):
    print("parameters:",len(items))
    for i in items:
        print(f"{i}: {len(i)}")


if len(sys.argv) > 1 :
    displayParams(sys.argv[1:])
else:
    print("none")