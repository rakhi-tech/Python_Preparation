#Write a Python program to display numbers from 51 to 70, excluding multiples of 3 using continue.
for i in range(51,71):
    if i % 3==0 :
        continue
    print(i)
