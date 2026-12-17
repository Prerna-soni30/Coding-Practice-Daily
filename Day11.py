# 19. Swap two numbers without using a third variable.
# n1 = int(input("Enter n1: "))
# n2 = int(input("Enter n2: "))
# #using first way
# print("Before swapping")
# print(n1)
# print(n2)

# n1 = n1 + n2
# n2 = n1 - n2
# n1 = n1 - n2
# print("After swapping")
# print(n1)
# print(n2)

# 2nd way
# a = int(input("Enter a: "))
# b = int(input("Enter b: "))
# print("before swapping")
# print(a)
# print(b)
# a = a*b
# b = a // b
# a = a // b
# print("after swapping")
# print(a)
# print(b)

#using third way
# a = int(input("Enter a :"))
# b = int(input("Enter b : "))
# print("Before swapping")
# print(a)
# print(b)
# a,b = b,a
# print("after swapping")
# print(a)
# print(b)

# 20. Print a right-angled number triangle for a given number of rows.
n = int(input("Enter n : "))
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j, end="")
    print()
