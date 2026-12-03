# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 18:54:37 2026

@author: BabakMehr
"""
file = open("arefeh.text" , "w")

file.write("hello arefeh")

file.write("\n welcome")

file.close()

file = open("arefeh.text" , "r")

file1 = file.read()

print(file1)

file.close()

file = open("arefeh.text" , "a")

file.write("\n hello fatemeh")

file.close()

print("------------------------")

with open("test.text" ,"w") as file2:
    
    file2.write("hi ali")
    
with open("test.text" , "r") as file2:
    
    file3=file2.read()
    
    print(file3)
    
    
with open("test.text" ,"a") as file2:
    
    file2.write("\n how are you")
    
name = input("enter your name:")
last_name = input("enter your last_name:")

with open("text1.text" , "w") as file2:
    file2.write("name :" + name + "\n")
    file2.write("last_name :  " + last_name)












