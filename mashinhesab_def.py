# -*- coding: utf-8 -*-
"""
Created on Thu Dec 24 22:05:12 2026

@author: BabakMehr
"""
def add (a , b):
    result = a +b
    return result

def menha(a,b):
    return a-b

def zarb(a,b):
    return a*b

def taghsim(a,b):
    if b!=0:
       return a/b
    else: 
       return "adad sefr nabashe"
   
def clculeter(a , b):
    operator = input("enter your operator (+, -, *, /): ")
    if operator == "+" :
       return add(a, b)
 
    elif operator =="-" :
        return menha(a, b)
    
    elif operator == "*" :
        return zarb(a, b)
    
    elif operator =="/" :
       return taghsim(a, b)
    
    else :
       return "operator dorost nist"
    
a = int(input("enter your a :"))
b = int(input("enter your b :"))

result =clculeter(a, b)

print(f" result is :{result}")






