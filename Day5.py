# # 12. Generate the Fibonacci series up to N terms.
# # 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, ...

n = int(input("Enter n : "))
a = 0
b = 1
count = 0
while count < n:
    print(a, end=" ")
    next_number = a + b
    a = b
    b = next_number
    count += 1

n = int(input("Enter an number n:"))
a = 0
b = 1
for i in range(n):
    print(a, end = " ")
    next_number = a + b
    a = b
    b = next_number


# 13. Check whether a number is an Armstrong number
n = int(input("Enter n: "))
count = 0
temp = n 
original = n
while n > 0:
    last_digit = n % 10
    count += 1
    n = n // 10
    
print(count)

total = 0
while temp > 0:
    last_digit = temp % 10

    result = last_digit ** count
    total += result
    temp = temp // 10

if total == original:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")