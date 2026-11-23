#TO-DO: write purpose of this file
#--------------------------------
#!/usr/bin/env python3
# Author: Thien Hung Pham
# Date: Nov/25/2026
# Purpose: class Cylinder
#--------------------------------

# import the Cylinder class from cylinder file
from cylinder import Cylinder
def main():
    #TO-DO:
    # Create an object of the Cylinder class, pass appripate attributes values.
    cylinder = Cylinder(5, 10)
    # Call the 2 methods: surface_area and volume
    print(cylinder.surface_area())
    print(cylinder.volume())

if __name__ == "__main__":
    main()
