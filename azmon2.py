# -*- coding: utf-8 -*-
"""
Created on Wed Dec 30 17:01:30 2026

@author: PC123
"""

#سوال 1 : محاسبه مساحت مستطیل

def clculater_masahat(tool , arz):
    a= tool * arz
    return a
print(clculater_masahat(10, 20))

print("______________")

#سوال 2 عدد 7 سه برابر بشه
zarb = lambda x : x*3 
s = zarb(7)
print(s)
print("_______________")

#سوال3 لیست اعداد زوج

my_list = [1 ,2 , 3 , 4 , 5 , 6]
even_number =filter(lambda x: x%2==0  , my_list)
print(list(even_number))

print("_______________")

#سوال4 نمره های بالای 12 رو به علاوه 2 کن

score = [14 , 18 , 10 , 12 , 20 , 5 ,8]
p = map(lambda x : x+2, filter(lambda x : x>=12, score))
print(list(p))

print("_______________")

#سوال 5 دو عدد رو جمع کن

def argss (*args):
    print(f"args is :{args}")
    total = 0
    for a in args:
        total+=a
    return total
print(argss(10 ,5))

print("_______________")


def args(*args):
    print(f"args is :{args}")
    total =1
    for s in args:
        total *= s
    return total
print(args(5 , 7))

print("_______________")

#سوال6

def args(*args):
    total =0
    for m in args:
        total += m
    return total/len(args)
print(args(10 , 5))








