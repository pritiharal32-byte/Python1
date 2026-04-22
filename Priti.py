# Greatest number
a = int(input("enter the value of a:"))
b = int(input("enter the value of b:"))
c = int(input("enter the value of c:"))

if a > b and a > c:
    print("greatest number is:", a)
elif b > a and b > c:
    print("greatest number is:", b)
else:
    print("greatest number is:", c)


#  odd or even
a = int(input("enter the value of a"))

if a % 2 == 0:
    print("a is even")
else:
    print("a is odd")


# whether the char is uppercase or lowercase
char = input("enter your character")
if char.isupper():
    print(f"{char} is uppercase")
else:
    print(f"{char} is lowercase")


# given input is number or character
A = input("enter value of a:")
if A.isdigit():
    print("A is numbers")
else:
    print("A is characters")
