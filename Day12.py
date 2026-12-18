# 21. Reverse a string without slicing and without using reversed().
name ="Alice"
its output should be ecilA
i = len(name)-1
while i>=0:
    print(name[i], end="")
    i = i - 1

for i in range(len(name)-1,-1,-1):
    print(name[i], end="")
