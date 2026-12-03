# 1. Find whether a number is even or odd without using the modulo operator.
# n = int(input("Enter an number n:"))
# if n % 2 == 0:
#     print("even number")
# else:
#     print("odd number")


# using the bitwise operator
# if n & 1:
#     print("odd")
# else:
#     print("even")

# using the floor division
# if (n // 2) * 2 == n :
#     print("even")
# else:
#     print("odd")

# 2 2. Find the largest of three numbers without using max().
# n1 = int(input("Enter an number 1:"))
# n2 = int(input("Enter an number 2: "))
# n3 = int(input("Enter an number 3: "))
# if n1 > n2 and n1 > n3:
#     print("n1 is greatest")
# elif n2 > n3:
#     print("n2 is greatest")
# else:
#     print("n3 is greatest")


#3. Find the second-largest distinct number in a list.
# numbers = [10,50,50,20,30,40]

# largest = 0
# second_largest = 0
# for num in numbers:
#     if num > largest:
#         second_largest = largest
#         largest = num
#     elif num > second_largest and num != largest:
#         second_largest = num
# print(largest)
# print(second_largest)
