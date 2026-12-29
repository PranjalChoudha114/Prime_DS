#Calculator using match case statement in python3

a=int(input("Enter a number: "))
b=int(input("Enter another number: "))
c=str(input("Enter a Operator: "))

match c:
    case "+":
        print("Sum of {} and {} is: ".format(a,b), end="")
        print(a+b)
    case "-":
        print("Difference of {} and {} is: ".format(a,b), end="")
        print(a-b)
    case "*":
        print("Product of {} and {} is: ".format(a,b), end="")
        print(a*b)  
    case "/":
        if b==0:
            print("Division by zero is not allowed")
        else:
            print("Quotient of {} and {} is: ".format(a,b), end="")
            print(a/b)      
    case _:
        print("Invalid operator") 
        print ("For Retry, Please run the program again and enter a valid operator (+, -, *, /)")


# palidrome string 
a=str(input("Enter a string: "))
for i in range(len(a)):
    if a[i]!=a[len(a)-1-i]:
        print("The string is not a palindrome")
        break
else:
    print("The string is a palindrome")        
        
        
  