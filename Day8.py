# 15. Find the LCM of two numbers.
import math
print(math.lcm(4,6)) # inbuilt way

a = int(input("Enter a: "))
b = int(input("Enter b: "))
num = 1
while True:
    if num % a == 0 and num % b == 0:
        print("LCM", num)
        break
    num += 1

# gcd
a = int(input("Enter a: "))
b = int(input("Enter b: "))
large = max(a,b)
for i in range(large,0,-1):
    if a % i == 0 and b % i ==0:
        print("GCD", i)
        break

