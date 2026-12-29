#Write a function to return the count the number of digits in a number, n .
n=int(input("Enter a number: "))
def digit_count(n):
    count = 0
    while n > 0:
        n = n // 10
        count += 1
    return count

print(digit_count(n))