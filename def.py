# -*- coding: utf-8 -*-
"""
Created on Tue Dec 15 14:33:14 2026

@author: BabakMehr
"""

def operator_number(a , b , operator):
    if operator == "+":
        g = a+b
        return g
    
    elif operator == "*":
         g = a*b
         return g
     
    elif operator == "-":
        g = a-b
        return g

    elif operator == "/":
        g = a/b
        return g
    else :
        print("dorost nist")
        
a = int(input("enter your a :"))
b = int(input("enter your b :"))
oprator = input("enter your operator :")


print(operator_number(a,b, oprator))