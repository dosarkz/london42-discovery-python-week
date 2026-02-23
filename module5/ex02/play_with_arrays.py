#!/usr/bin/env python3

origin = [2,8,9,48,8,22,-12,2]
new = []
for k in origin:
    if k > 5:
        new.append(k+2)
print("Original array: ", origin)
print("New array: ", new)

