#Given a list of integers compute the average of all numbers in the list.

a = []
n = int(input("Enter the size of the array: "))
avg=0
for i in range(n):
    a.append(int(input("Enter a number: ")))
    avg+=a[i]
avg/=n  

for i in range(len(a)):
    print(a[i])
print("The average of the numbers is:", avg)