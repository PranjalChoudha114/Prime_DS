print("Hello Pranjal !") #Helo World

#Sum of two numbers
a = 12
b = 13
sum = a + b
print("The sum of a and b is:", sum)    

#Operators
# +, -, *, /, %, **, //
# >= , <= , ==, !=, >, < 
# and, or, not
# = . //= 

#Take two numbers as input from the user and print their sum,difference ,product ,and quotient
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
sum = a + b
difference = a - b
product = a * b
if b != 0:
    quotient = a / b
else:
    quotient = "undefined (division by zero)"   
    
print("The sum of a and b is:", sum)
print("The difference of a and b is:", difference)
print("The product of a and b is:", product)
print("The quotient of a and b is:", quotient)      


#User Input String Containing Number and you convert it in interger and float 
a=input("Enter a number: ")
a_int=int(a)
a_float=float(a)
print("The integer value of a is:", a_int)
print("The float value of a is:", a_float)  

#Swapping two numbers using a temporary variable
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("Before swapping: a =", a, "b =", b)
temp = a
a = b
b = temp
print("After swapping: a =", a, "b =", b)           

#Celsius to Fahrenheit conversion
c=int(input("Enter  Celsius number: "))
f=(9/5)*c+32
print("The Fahrenheit value of", c, "Celsius is:", f)

#Take the radius (r) as user input and print the area
r = float(input("Enter the radius of the circle: "))
area = 3.14 * r * r
print("The area of the circle with radius", r, "is:", area)

# Ask the user for: Principal (P), Rate (R), Time (T). Convert all to floats and compute simple interest:
P = float(input("Enter the principal amount: "))
R = float(input("Enter the rate of interest: "))
T = float(input("Enter the time period: "))
SI = (P * R * T) / 100
print("The simple interest is:", SI)

