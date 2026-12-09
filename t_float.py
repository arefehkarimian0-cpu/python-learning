# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 17:18:17 2026

@author: BabakMehr
"""

my_list = [2 , 4 , 6 , 8 , 2.4 , 5.5 , 6.8 , 4.92]

float_number = []

for i in my_list:
    if type(i) != int:
      float_number.append(i)
print(float_number)