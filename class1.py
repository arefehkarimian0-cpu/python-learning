# -*- coding: utf-8 -*-
"""
Created on Mon Dec 28 17:00:57 2026

@author: PC123
"""

class Book():
    def __init__(self , page):
        self.pages = page
my_book = Book(300)   
print(my_book.pages) 
yourbook = Book(150)
print(yourbook.pages)

print("---------------")    

class person():
    def __init__(self , name , age):
        self.name = name
        self.age = age
    def moarefi(self):
        print("my name is:", self.name)
        print("i am is", self.age ," old years")
        
p1 = person("arefeh", 19)
print(p1.name)
print(p1.age)
p1.moarefi()

print("---------------")    






























