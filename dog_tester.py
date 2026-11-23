#TO-DO: write purpose of this file
#--------------------------------
#!/usr/bin/env python3
# Author: Thien Hung Pham
# Date: Nov/25/2026
# Purpose: class Dog
#--------------------------------

# import the Dog class from dog file
from dog import Dog
def main():
    #TO-DO:
    # Create an object of the Dog class, pass appripate attributes values.
    dog = Dog("My dog", "Shiba Inu")
    # Call the .bark() method
    print(dog.bark()) # print the output

if __name__ == "__main__":
    main()
