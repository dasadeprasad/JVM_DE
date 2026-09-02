# Funtions 

#Defining func
def area_square():
    #side = float(input("Enter the sides: "))
    area = side * side
    print("Area of Square:", area)

#Function call
area_square() 


#### Calculator ####

def calculator(): 

    num1=int(input("Enter the Number1: "))
    num2=int(input("Enter the Number2: "))
    operation=input("Enter the operation: ")

    if operation=="+":
         print(num1+num2)
    elif operation=="-":
        print(num1-num2)
    elif operation=="*":
        print(num1*num2)
    elif operation=="/":
        print(num1/num2)
    else:
        print("Invalid operation")
        
calculator() #Func call


#Area of Circle

def Area_of_circle(rad): #define
  pi=3.14
  cal=pi*rad*rad
  print("Area of circle:", cal)

#Function call
a=float(input("Enter the radius: "))
Area_of_circle(a)



#Area of square

#define func
def aos(l,b):
 
    cal=l*b
    print("Area of square: ", l*b)

#func call
a=float(input("Enter the length: "))
c=float(input("Enter the breadth: "))

aos(a,c)