# Swap two numbers using 
# arithmetic

# x = int(input("Enter first number"))
# y = int(input("Enter second number"))
# print(f"Entered first and second number is {x} and {y}")
# x = x+y
# y = x - y
# x = x - y
# print(f"After swap first and second number is {x} and {y}")


# tuple unpacking
x = input("Enter first and second number saperated by ',': ")

(a,b) = tuple(x.split(','))

(b,a) = (a,b)

print(f"After swap first and second number is {a} and {b}")
