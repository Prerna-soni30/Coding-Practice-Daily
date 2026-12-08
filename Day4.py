# 9. Check whether a number is prime.
# n = int(input('Enter an number n:'))
# if n <= 1:
#     print("not prime")
# elif n == 2:
#     print("prime number")
# else:
#     for i in range(2,n):
#         if n % i == 0:
#             print("not prime")
#             break
#     else:
#         print("prime number")


# 10. Print all prime numbers between 1 and N.
# n = int(input("Enter an number n: "))
# for num in range(1, n+1):
#     if num <= 1:
#         continue
#     for i in range(2, num):
#         if num % i == 0:
#             break
#     else:
#         print(num)


# 11. Find the factorial of a number using a loop.

# n = int(input("Enter an number n:"))
# if n < 0:
#     print("factorial is not defined for the negative numbers:")
# else:
#     fact = 1
#     for i in range(2, n+1):
#         fact *= i
#     print(fact)