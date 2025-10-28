# Lists and their operations

names = ["karthik", "virat", "Dhoni"]
nums = [23, 34, 56]
fruits = ["apple", "banana", "mango", "apple"]

fruits.append(4)       # Add element 4 to the list
print(fruits)          # ['apple', 'banana', 'mango', 'apple', 4]

fruits.remove(4)       # Remove element 4 from the list
print(fruits)          # ['apple', 'banana', 'mango', 'apple']

print([names], [nums], [fruits])  # [['karthik', 'virat', 'Dhoni']] [['23', 34, 56]] [['apple', 'banana', 'mango', 'apple']]
print(fruits[1:3])     # ['banana', 'mango'] 

# Working with nums list
nums = [25, 12, 36, 95, 14]
print(nums)            # [25, 12, 36, 95, 14]

print(nums[0])         # 25 → first element
print(nums[4])         # 14 → fifth element

print(nums[2:])        # [36, 95, 14]

print(nums[-1])        # 14 
print(nums[-5])        # 25 

# Working with names list
names = ['navin', 'kiran', 'john']
print(names)           # ['navin', 'kiran', 'john']

# Extend nums list
nums.extend([29, 12, 14, 36])
print(nums)            # [25, 12, 36, 95, 14, 29, 12, 14, 36]

# Minimum and maximum
print(min(nums))       # 12 
print(max(nums))       # 95 

# Sorting
print(nums.sort())     # None 
print(nums)            # [12, 12, 14, 14, 25, 29, 36, 36, 95] → sorted list
