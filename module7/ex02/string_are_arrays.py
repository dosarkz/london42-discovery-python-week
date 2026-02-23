#!/usr/bin/env python3
import sys 
import re

if len(sys.argv) > 1:
    fArgs = sys.argv[1]
    matches = re.findall("z", fArgs)
    if len(matches) > 0:
        print("".join(matches))
    else:
        print("none")
else:
    print("none")