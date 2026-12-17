#Create a generator that produces all even numbers between 1 and 30.
def numbers():
    for i in range(1,31):
        if i % 2 == 0:
            yield i
g = numbers()
for num in g:
    print(num)
#Write a Python generator that yields the squares of numbers from 1 to 10.
def square():
    for i in range(1,11):
        yield i*i
g = square()
for num in g:
    print(num)
    
        
