# -*- coding: utf-8 -*-
"""
Created on Sun Dec 27 20:11:30 2026

@author: PC123
"""

tavan2 = lambda x : x**2
print(tavan2(4))

print("-----------------")

even = lambda a : a %2== 0
print(even(8))

print("------------------")

my_list =[1 ,8 ,4 ,6 ,2 ,9]
res = map(lambda x : x*2 , my_list)
print(list(res))

print("------------------")

numbers =["10" ,"20" ,"30" , "40"]
res =map(int, numbers)
print(list(res))

print("------------------")

list_number =[1 , 2, 4, 9, 6, 5, 3]
res_even =filter(lambda x : x%2 == 0 , list_number)
print(list(res_even))

print("------------------")

score =[4 , 15 ,10 , 9 , 17 ,20]
paased =filter(lambda x : x>= 10 , score)
print(list(paased))

print("------------------")











