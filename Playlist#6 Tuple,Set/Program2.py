tup = (21, 36, 14, 25)
print(tup)          # (21, 36, 14, 25)

# Access elements
print(tup[0])       # 21
print(tup[2])       # 14
print(tup[-1])      # 25

# Slicing
print(tup[1:3])     # (36, 14)
print(tup[:2])      # (21, 36)
print(tup[2:])      # (14, 25)

# Tuple with mixed data types
tup2 = (1, "navin", 3.5, True)
print(tup2)         # (1, 'navin', 3.5, True)

# Single element tuple (note the comma)
single = (5,)
print(single)       # (5,)

# Concatenation
tup3 = tup + tup2
print(tup3)         # (21, 36, 14, 25, 1, 'navin', 3.5, True)

# Repetition
print(tup * 2)      # (21, 36, 14, 25, 21, 36, 14, 25)