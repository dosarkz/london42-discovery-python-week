#!/usr/bin/env python3

depont_family = {
    "florian": "red",
    "marie": "blond",
    "virginie": "brunette",
    "david": "red",
    "franck": "red"
}

def filter_func(pair):
    it = depont_family.get(pair)
    if (it == 'red'):
        return True
    else:
        return False
    
def find_the_redheads(dict):
    return list(filter(filter_func, dict.keys()))


print(find_the_redheads(depont_family))