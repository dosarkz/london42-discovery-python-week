#!/usr/bin/env python3
import sys

if len(sys.argv) > 1 :
    fParam = str(sys.argv[1])
    print(fParam.upper())
else:
    print("none")