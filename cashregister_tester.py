#TO-DO: write purpose of this file
#--------------------------------
#!/usr/bin/env python3
# Author: Thien Hung Pham
# Date: Nov/25/2026
# Purpose: class Cash Register
#--------------------------------

# import the Cash Register class from cash register file
from cashregister import CashRegister
def main():
    #TO-DO:
    # Create an object of the Cash Register class, pass appripate attributes values.
    cashregister = CashRegister()

    cashregister.addItem(10)
    cashregister.addItem(20)
    cashregister.addItem(15)

    print(f"Count before undo: {cashregister.getCount()}")
    print(f"Total before undo: {cashregister.getTotal()}")

    # Undo the last item (item with price 15)
    cashregister.undo()
    print(f"Count after undo: {cashregister.getCount()}")
    print(f"Total after undo: {cashregister.getTotal()}")

 
if __name__ == "__main__":
    main()
