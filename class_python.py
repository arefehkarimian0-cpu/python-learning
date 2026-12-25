# -*- coding: utf-8 -*-
"""
Created on Fri Dec 25 16:03:24 2026

@author: BabakMehr
"""

class_python={"fatemeh" ,"hossein" , "ali"}
class_web={"hassan" , "sara" ,"ali"}

print(class_python.difference(class_web))
print(class_web.intersection(class_python))
print(class_python.union(class_web))

class_python.add("reza")
print(class_python)

class_web.update(["arash" , "mohammad"])
print(class_web)