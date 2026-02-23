#!/usr/bin/env python3
origin = [2,8,9,48,8,22,-12,2]
s = set()
for k in origin:
    if k > 5:
        s.add(k+2)

print(origin)
print(sorted(s))