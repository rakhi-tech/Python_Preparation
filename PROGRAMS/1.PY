#Write a Python program that searches for a number in a list and terminates the loop using break once the number is found.
numbers=[20,30,50,45,60,78]
key = int(input("Enter the numbers:"))
for num in numbers:
    if num == key:
        print("number is found")
        break
else:
    print("number not found")