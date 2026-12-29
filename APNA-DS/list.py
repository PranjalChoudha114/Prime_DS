"""Input two lists of integers from the user. Merge them into one list and sort the
result.
Q3
Eg - list1 = [1, 2, 7] , list2 = [2, 4, 5]
result = [1, 2, 3, 54, 5, 7]
"""

l1=[int(x) for x in input("Enter the first list of integers separated by spaces: ").split()]
l2=[int(x) for x in input("Enter the second list of integers separated by spaces: ").split()]
l3=l1+l2
l3.sort()
print("The merged and sorted list is:", l3)
