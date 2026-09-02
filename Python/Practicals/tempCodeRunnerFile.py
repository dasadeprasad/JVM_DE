def vol_cylinder(r,h): 

    pi=3.14
    volume=pi*r*r*h
    print("Volume of Cylinder: ",volume )

#Function call
r=float(input("Enter the Radius: "))
h=float(input("Enter the height: "))
vol_cylinder(r,h)