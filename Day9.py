# 16. Convert a decimal number to binary without using bin().
n = int(input("Enter an decimal number: "))
binary = ""
while n > 0:
    remainder = n % 2
    binary = str(remainder) + binary
    n = n // 2
print("binary is: ", binary)

# 17. Count how many times a particular digit appears in a number.
n = int(input("Enter an number: "))
digit = int(input("Enter a digit you want to count of : "))
count = 0
while n > 0:
    last_digit = n % 10
    if last_digit == digit:
        count += 1
    n = n // 10
print(count)