x = 1    # int
y = 2.8  # float
z = 1j   # complex

print(type(x))
print(type(y))
print(type(z))

#These are the python complex numbers

x = 3+5j
y = 5j
z = -5j

print(type(x))
print(type(y))
print(type(z))


#type conversion example 
x = 1    # int
y = 2.8  # float
z = 1j   # complex

#convert from int to float:
a = float(x)

#convert from float to int:
b = int(y)

#convert from int to complex:
c = complex(x)

print(a)
print(b)
print(c)

print(type(a))
print(type(b))
print(type(c))

import random

print(random.randrange(1,100))
print(random.randrange(1,100))
print(random.randrange(1,100))
print(random.randrange(0,100))

print(random.randint(1,90))
print(random.choice(["A", "B", "C"]))

#task
import random
guess=random.randint(1,3)
number=int(input("Guess the number between 1 and 3"))
if (number==guess):
    print("Congratulations")
else:    
    print("Try gain!")



#random data practise
import random
print(random.randint(0,30))

