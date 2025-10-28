numbers = {1, 2, 3, 4, 5}
print(numbers)          # {1, 2, 3, 4, 5}

nums = {1, 2, 2, 3, 3, 3, 4}
print(nums)             # {1, 2, 3, 4}  

# Adding elements
fruits = {"apple", "banana"}
fruits.add("mango")
print(fruits)           # {'apple', 'banana', 'mango'}

# Removing elements
fruits = {"apple", "banana", "mango"}
fruits.remove("banana")
print(fruits)           # {'apple', 'mango'}

s = {22, 25, 14, 21, 5}
print(s)                # {5, 14, 21, 22, 25}  

s = {25, 14, 98, 63, 75, 98}
print(s)                # {98, 75, 14, 25, 63}  
