print('Welcome to Calculator')

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b != 0:
        return a / b
    else:
        return 'Error: division by zero'

def power(a, b):
    return a ** b

import math
def sqrt(a):
    if a >= 0:
        return math.sqrt(a)
    else:
        return 'Error: negative number'

def modulus(a, b):
    return a % b
