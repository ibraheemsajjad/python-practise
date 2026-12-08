x=20
y="john here"
print(x)
print(y)

#datatpes testing
z=float(20)
print(z)
print(type(z))  #to check thw type of the data output should be float if number have the decimal point

#case sensitive concept 
A=20
a=10
print(A)
print(a)


#variable names 
'''Camel Case
Each word, except the first, starts with a capital letter:'''

myNameIs="Ibraheem"

'''Snake Case
Each word is separated by an underscore character:'''

Roll_num_ser=12

'''Pascal Case
Each word starts with a capital letter:'''

MyValue=20


#multiple values ot multiple variables

x,y,z = 1,2,4
print(x)
print(y)
print(z)

#One value to multiple variables
x=y=z="ibraheem sajjad is typing"
print(x)
print(y)
print(z)

x=y=z="Testing the concept of multiple variables"
print(x)
print(y)
print(z)


fruits= ["apple","banana","strwaberry"]
x, y, z = fruits
print(x)
print(y)
print(z)


#output module in variables for printing 
x=20
y="john here"
print(x,y)

t="i am"
y="learning"
u="pyhton at night"

print(t + y +u )

x=20
y=90
print(x+y)
print(x+y)

#Global variables


def test():
    global x
    x=30
    print("pyhton is",x)

test()
print(x)



x = "awesome"

def myfunc():
  global x
  x = "fantastic"

myfunc()

print("Python is " + x)