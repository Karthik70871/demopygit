# Arithmetic Operators
x = 2
y = 3
print(x + y)    # 5
print(x - y)    # -1
print(x * y)    # 6
print(x / y)    # 0.6666666666666666

# Assignment operators
x = x + 2
x += 2
print(x)        # 6
x *= 3
print(x)        # 18
a, b = 5, 6
print(a)        # 5
print(b)        # 6

# Unary Operator
n = 7
print(n)        # 7
print(-n)       # -7
n = -n
print(n)        # -7

# Relational operator
print(a > b)    # False
print(a == b)   # False
a = 6
print(a == b)   # True
print(a <= b)   # True
print(a >= b)   # False
print(a != b)   # True
b = 7
print(a != b)   # True

# Logical Operator
a = 5
b = 4
print(a < 8 and b < 5)   # True
print(a < 8 and b < 2)   # False
print(a < 8 or b < 2)    # True
x = True
print(x)                 # True
print(not x)             # False
