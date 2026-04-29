import os
import hashlib

# TODO: fix this later
password = "admin123"  
API_KEY = "sk-1234567890abcdef"  

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
        self.password = password
    
    def deposit(self, amount):
        # no validation!!
        self.balance = self.balance + amount
        return self.balance
    
    def withdraw(self, amount):
        if amount > self.balance:
            print("not enough money")
        self.balance = self.balance - amount  # bug: still subtracts even if not enough!
        return self.balance
    
    def get_balance(self):
        return self.balance
    
    def unused_method(self):
        x = 10
        y = 20
        # dead code - never used
        pass

def login(user, pwd):
    if pwd == password:  # hardcoded password check
        return True
    else:
        return False

def calculate_interest(balance, rate):
    result = balance * rate
    result = balance * rate  # duplicated line
    return result

def divide(a, b):
    return a / b  # bug: no check for division by zero!

# unused variable
temp = "this is never used"