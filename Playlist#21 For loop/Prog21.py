# Iterating a list
x = ['navin', 65, 2, 5]
for i in x:
    print(i)
# Output:
# navin
# 65
# 2
# 5

# Iterating a string
x = 'NAVIN'
for i in x:
    print(i)
# Output:
# N
# A
# V
# I
# N

# Iterating a list
for i in [2, 6, 'Paul']:
    print(i)
# Output:
# 2
# 6
# Paul

# Iterating using range 10
for i in range(10):
    print(i)
# Output:
# 0
# 1
# 2
# 3
# 4
# 5
# 6
# 7
# 8
# 9

# Range with start, end, step
for i in range(11, 21, 5):
    print(i)
# Output:
# 11
# 16

# Range counting backwards
for i in range(20, 10, -1):
    print(i)
# Output:
# 20
# 19
# 18
# 17
# 16
# 15
# 14
# 13
# 12
# 11

# Printing numbers 1 to 20 not divisible by 5
for i in range(1, 21):
    if i % 5 != 0:
        print(i)
# Output:
# 1
# 2
# 3
# 4
# 6
# 7
# 8
# 9
# 11
# 12
# 13
# 14
# 16
# 17
# 18
# 19
