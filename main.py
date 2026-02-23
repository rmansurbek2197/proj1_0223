# 1
a = int(input())
b = int(input())
for i in range(a, b + 1):
    print(i * i)

# 2
a = int(input())
b = int(input())
s = 0
for i in range(a, b + 1):
    s += i * i
print(s)

# 3
a = int(input())
b = int(input())
for i in range(a, b + 1):
    if i % 5 == 0:
        print(i)

# 4
a = int(input())
b = int(input())
c = 0
for i in range(a, b + 1):
    if i % 2 == 0:
        c += i
print(c)

# 5
a = int(input())
b = int(input())
for i in range(a, b + 1):
    print(i + 10)
