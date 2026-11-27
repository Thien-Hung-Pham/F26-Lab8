# Add comments before you do anything else.

#!/usr/bin/env python3
# Author: Thien Hung Pham
# Date: Nov/27/2026
# Purpose: models the cash register in super markets.

# TO DO 1: Complete the functions below according to given instructions. 

class CashRegister:
    def __init__(self):
        self._itemCount = 0
        self._totalPrice = 0.0
        #add an instance variable that you might need to implement undo() method
        self._history = [] # Store history 

    def addItem(self, price):
        self._itemCount = self._itemCount + 1
        self._totalPrice = self._totalPrice + price
        self._history.append(price)
        
    def getTotal(self):
        return self._totalPrice
    
    def getCount(self):
        return self._itemCount
    
    def clear(self):
        self._itemCount = 0
        self._totalPrice = 0.0
        
    #complete the following undo() method
    def undo(self):
        price = self._history.pop()
        self._itemCount -= 1
        self._totalPrice -= price
        

