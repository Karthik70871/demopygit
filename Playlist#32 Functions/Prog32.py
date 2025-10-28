
def greet():
    print("Hello")
    print("Good Morning")

greet() # Hello
        # Good Morning



# Function with parameters and return value
def add(x, y):
    c = x + y
    return c

greet()  # Hello
# Good Morning



result = add(5, 4)
print(result)  # 9




# Function returning multiple values
def add_sub(x, y):
    c = x + y
    d = x - y
    return c, d

result1, result2 = add_sub(5, 4)
print(result1, result2)   # 9 1

