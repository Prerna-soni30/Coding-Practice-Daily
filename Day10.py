# 18. Find all perfect numbers in a given range.

start = int(input("Enter an n: "))
end = int(input("Enter an n: "))

for num in range(start, end+1):
    total = 0
    for i in range(1, num):
        if num % i == 0:
            total += i
    if total == num:
        print(num)


# 19. Swap two numbers with using a third variable.
n1 = int(input("Enter n1: "))
n2 = int(input("Enter n2: "))

print("before swapping")
temp = n1
n1 = n2
n2 = temp
print("after swapping")
print(n1)
print(n2)
