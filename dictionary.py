# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 11:49:23 2026

@author: BabakMehr
"""

nomre ={"riyazi" :20,
        "farsi" :18 ,
        "shimi" :19   
        }
print(nomre ["shimi"] , nomre ["riyazi"])

nomre2 = {"ali" :
          {"riyazi" :18,
                  "farsi" :16 ,
                  "shimi" :19 },
    "fatemeh":
     {
     "adabiat" :14,
     "fizik" :20
     }
    }
        
print(nomre2 ["ali"] ["shimi"])

print( nomre2 ["fatemeh"] ["fizik"]) 
 
print("-------.-------")

print(nomre2.items())

print("-------.-------")


print(nomre2.keys())

print("-------.-------")


print(nomre2.values())

print("---.----.---.----")


name = input("enter your name :")

last_name = input("enter your last_name :")

age = input("enter your age :")

city = input("enter your city :")

persion ={"name" : name , "last_name" : last_name , "age " : age , "city" : city}

print(persion)
    