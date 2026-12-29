salary=int(input("Enter your salary: "))
tax=0
if salary<30000:
    tax=(salary*5/100)
    print("Your tax is:", tax)
elif salary>=30000 and salary<700000:    
    tax=(salary*15/100)
    print("Your tax is:", tax)
else :
    tax=(salary*25/100)
    print("Your tax is:", tax)     
    