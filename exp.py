#build a python calcualtor

import sys

def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def mul(a,b):
    return a*b

def div(a,b):
    return a/b

def exp(a,b):
    return a**b

if len(sys.argv) != 3:
    print("Usage: exp.py <operator> <operand>")
    sys.exit(1)

operator = sys.argv[1]
operand = sys.argv[2]

if operator == "+": 
    print(add(int(operand),int(operand)))
elif operator == "-":
    print(sub(int(operand),int(operand)))
elif operator == "*":
    print(mul(int(operand),int(operand)))
elif operator == "/":
    print(div(int(operand),int(operand)))
elif operator == "**":
    print(exp(int(operand),int(operand)))
else:                                               
    print("stupid")                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              
    print("Usage: exp.py <operator> <operand>")
    sys.exit(1)         
