# -*- coding: utf-8 -*-
"""
Created on Thu Dec 24 20:35:06 2026

@author: BabakMehr
"""
def clculate_args_kwargs(*args , **kwargs):
    print(f"args is :{args}")
    print(f"kwargs is :{kwargs}")
    for i in args:
        if "args" in args:
            return args
        if "kwargs" in kwargs:
            return kwargs
clculate_args_kwargs(1 , 5 , 8 , 4 , num1="arefeh" , num2="ali")     
            