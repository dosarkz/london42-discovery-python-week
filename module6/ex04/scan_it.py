#!/usr/bin/env python3
import sys
import re

if len(sys.argv) > 2:
    firstArg = sys.argv[1]
    secondArg = sys.argv[2]

    pattern = r''+firstArg
    matches = re.findall(pattern, secondArg)
    if len(matches) == 0:
        print("none")
    else:
        print(len(matches))

else:
    print("none")


