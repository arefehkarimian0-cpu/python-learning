# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 15:10:53 2026

@author: BabakMehr
"""

count = 0 
my_list1 =[1 , 2 , 3 , 4 , 5 , 6 , 7, 8 , 9, 10]

for i in my_list1 :
    if i %2 == 0 :
        count = count +1 
        print(f"{i} is even")

    elif i % 2 !=0 :
        print(f"{i} is odd")

print(f"we had {count} odd numbers")

print(f"we had {count} even numbers")


print("---------------------------")

persion= {"ali":(19,180),
          "fatemeh" :(30 , 178)}
    
for i in persion:
    
 print(i)
    
print(persion.keys())

print(persion.values())
    
print("---------------------------")

count1 = 0
count2 = 0
name = ["hossein", "ali", "ali", "hossein", "ali"]

for a in name:
    if a == "hossein":
        count1 = count1 + 1
    elif a == "ali":
        count2 = count2 + 1

for a in name:
    if a == "hossein":
        print(a)
        break

for a in name:
    if a == "ali":
        print(a)
        break

print(count1)
print(count2)
    
    


