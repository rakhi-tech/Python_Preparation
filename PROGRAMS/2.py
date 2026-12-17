#Write a Python program to count the number of digits in a positive integer without converting it into a string.
num = int(input("Enter the number:"))
count=0
if num < 0:
    print ("Enter the positive integer")
while num > 0:
    digit = num % 10
    count+=1
    num//=10
print(count)