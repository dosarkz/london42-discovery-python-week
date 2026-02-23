#!/usr/bin/env python3
i = 0
s = ""
while i <= 10:
    j = 0
    while j<=10:
      v = i * j
      s += str(v)
      if j != 10:
          s += " "
      j +=1
        
    print(f"Table of {i}: {s}")
    s = ""
    i +=1
