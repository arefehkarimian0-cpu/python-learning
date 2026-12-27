# -*- coding: utf-8 -*-
"""
Created on Sun Dec  6 17:15:11 2026

@author: PC123
"""
age = int(input("enter your age :"))

if age < 5:
    print("child")
    
elif age < 13:
    print("kid")

elif age < 18:
    print("teenager")
    
elif age < 30:
    print("young")
    
else :
    print("eror 404")
for i in range(4):
    print("hello world")
    
for a in range(10 , 0 , -1):
    print(a)

text ="arefeh" 
count =0

for char in text :
    if char=="e" :
        count+=1

print(count)


count =0

my_list =["arefeh" , "ali" ,"sara" ,"arefeh"]

for i in my_list:
    if i == "arefeh" :
        
        count = count+1
        print(i)
print(count)
count = 0
my_list =[1 , 2 , 3 , 4 , 5 , 6 , 7 , 8 , 9 , 12]
for a in my_list :
    if a%2 ==0:
        print(a)
        count = count+1
    else:
         print(f"{a} is odd")
print(f"we had {count} even numbers")
persion = {"hossein" :(29 , 180),
           "ali" :(25 , 179),
           "arash" :(19 , 190)}

for i in persion:
    print(i , persion[i] [0])




