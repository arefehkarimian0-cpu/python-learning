# -*- coding: utf-8 -*-
"""
Created on Sat Dec 19 17:03:55 2026

@author: PC123
"""

def is_even(n):
    return n%2 == 0
def number_of_evans(numbers):
    count = 0
    for i in numbers :
        if is_even(i):
            count += 1
    return count
count = number_of_evans([1 , 9, 7 ,2 , 6 ,4 ,3 , 8 , 10])
print(count)        

print("-------------------------")

def any_even_in_list(number1):
    for a in number1:
        if is_even(a):
            return True
    return False
numbers1 =[1 , 2]    
print(any_even_in_list(numbers1))

print("-------------------------")

def get_odd(nums):
    odd =[]
    count = 0
    for num in nums:
        if not is_even(num):
            odd.append(num)
            count+=1
    return odd,count

my_num =[1 ,2 ,3 ,4 , 5, 6, 7 ,8 , 9]
count , odd = get_odd(my_num)
print(odd , count)

print("-----------------------------------")

def add1(*args):
    print(f" args is {args}")
    total = 1
    for i in args:
        total *= i
    return total
print(add1(4 , 2))    
print(add1(12 ,14))    

print("-------------------------")

def clculeter_masahat(**kwargs):
    print(f"kwargs is :{kwargs}")
    if "total" in kwargs:
        return kwargs["total"] * kwargs["ertefa"]
    if "shoa" in kwargs:
        return kwargs["shoa"] * 3.14 * kwargs ["shoa"]

print(clculeter_masahat(total=10 , ertefa =5))
print(clculeter_masahat(shoa=4))

print("-------------------------")























