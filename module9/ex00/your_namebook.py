#!/usr/bin/env python3

def array_of_names(dict):
    list = []
    for k, y in dict.items():
        list.append(k.capitalize() + " " + y.capitalize())
    
    return list

persons = {
    "jean": "valjean",
    "grace": "hopper",
    "xavier": "niel",
    "fifi": "brindacier"
}
print(array_of_names(persons))
