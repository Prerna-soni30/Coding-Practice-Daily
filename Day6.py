# 14. Find the GCD of two numbers without using a library function.
#GCD (greatest common divisor) - gcd is the largest number which is divide the both 2 numbers completely and gives the remainder is 0.

# factor of a
# factor of b
# common largest factor is our GCD
# GCD is not greater then the smallest number

n1 = int(input("Enter first number: "))
n2 = int(input("Enter second number: "))

small = min(n1,n2)

for i in range(small, 0, -1):
    if n1 % i == 0  and n2 % i == 0:
        print("GCD is : ", i)
        break
    