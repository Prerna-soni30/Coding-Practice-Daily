# 15. Find the LCM of two numbers.

# LCM (Least Common Multiple) is the smallest positive number that is completely divisible by both given numbers.

# Multiples of 4:
# 4, 8, 12, 16, 20, 24, 28...

# Multiples of 6:
# 6, 12, 18, 24, 30...

# The common multiples are 12, 24, 36...

# The smallest common multiple is 12.

n1 = int(input("Enter an number a:"))
n2 = int(input("Enter an number b:"))

start = max(n1, n2)

for i in range(start, n1 * n2 + 1):
    if i % n1 == 0 and i % n2 == 0:
        print("LCM is:", i)
        break