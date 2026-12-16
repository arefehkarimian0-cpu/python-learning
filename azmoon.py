# -*- coding: utf-8 -*-
"""
Created on Wed Dec 16 16:57:56 2026

@author: PC123
"""
#سوال 1
number = int(input("enter your number:"))

if number% 2 ==0:
    print("even")
else :
    print("odd")
    

   #سوال 2
   
nomre = int(input("enter your nomre:"))

if nomre <10:
    print("مردود")
elif nomre < 15 :
    print("قابل قبول")    
elif nomre <18 :
    print("خوب")    
else:
    nomre ==20 
    print("عالی")    
   #سوال 3

my_list =[]
for i in range(1 , 51):
    if i % 2 == 0:
        my_list.append(i)
print(my_list)        
        
   #سوال 4

count = 0    
for n in range(1 , 101):
    count += n
print(count)
    
   #سوال 5

for s in range(1 , 21):
    if s == 13:
        break
    print(s)
   #سوال 6

for s in range(1 , 31):
    if s % 3 ==0:
        continue
    print(s)

   #سوال 7
      
password = "12345678" 
  
for s in range(5):
    
    p = input("enter your password :")
    
    if p == password:
        break
    print("ورود موفق")
else :
  print("ورود ناموفق")    










