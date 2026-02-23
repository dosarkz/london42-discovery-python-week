#!/usr/bin/env python3

def greatings(name=None):
    if isinstance(name, type(None)):
        name = "noble stranger"

    if isinstance(name, str):
        print(f"Hello, {name}.")
    else:
        print("Error! It was not a name.")

greatings('Alexandra')
greatings('Will')
greatings()
greatings(42)