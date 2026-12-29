# -*- coding: utf-8 -*-
"""
Created on Tue Dec 29 13:26:51 2026

@author: BabakMehr
"""

class Bankaccount():
    
    def __init__(self , malek , balance):
        self.malek = malek
        self.balance = balance
    def deposit(self ,amount):
        self.balance += amount
        print("واریز انجام شد")
    def withdrow(self , amount):
       
       if amount<= self.balance:
           self.balance -= amount
           print("برداشت انجام شد")
       else:
           print("موجودی کافی نیست")
    def show_balance(self):
        print("صاحب حساب:" , self.owner)
        print("موجودی :" , self.balance)

Bank = Bankaccount("arefeh", 5000000) 

Bank.show_balance()
Bank.deposit(2000000)   
Bank.withdrow(1000000)
Bank.show_balance()
      

