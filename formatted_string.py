# f string is introduced in python 3.6 before that we have format() function 
# It allow us to format string in place of placeholder
# f"hello {abc}" or "hello {}".format(abc)
# in placeholder we can pass variables, operations, modifiers, functions

x = 1
print(f'x is {x}')

print(f'1 plus 2 is {1+2}')

y = 2.3658

print(f'fixed point number with 2 decimals is {y:.2f}')

def getMultiply():
    return 5*10

print(f'function getMultiply returns {getMultiply()}')

# multiple values using format()

print("first is {}, second is {}, third is {}".format(1,2,3))

# with indexing
print("first is {1}, second is {0}, third is {2}".format(1,2,3))

# with named index
print("first is {b}, second is {c}, third is {a}".format(a= 1,b = 2,c = 3))