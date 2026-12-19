# -*- coding: utf-8 -*-
"""
Created on Sat Dec 19 11:26:00 2026

@author: BabakMehr
"""

my_list =[14 , 19 , 20 , 16 , 84 , 8 , 45]

def avg_of_number (number):
    total = 0
    for n in range(len(number)):
        total+=number[n]
        
    return total/len(number)
print(avg_of_number(my_list))

    
