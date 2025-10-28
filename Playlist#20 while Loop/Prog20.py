
i = 1
while i <= 5:
    print("Telusko")  # Telusko (printed 5 times)
    i = i + 1

i = 5
while i >= 1:
    print("Telusko")  # Telusko (printed 5 times)
    i = i - 1

# While loop with value
i = 5
while i >= 1:
    print("Telusko", i)  # Telusko 5, Telusko 4, Telusko 3, Telusko 2, Telusko 1
    i = i - 1

# Nested while loop
i = 1
while i <= 5:
    print("Telusko", end="")  # Telusko Rocks Rocks Rocks Rocks ,prints 5 times
    j = 1
    while j <= 4:
        print("Rocks", end="")
        j = j + 1
    i = i + 1
    print() 
