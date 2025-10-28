# Simple if statements
if True:
    print("Im right")          # Im right

if False:
    print("Im right")          
    print("Bye")               

# Nested if-else
x = 4
r = x % 2
if r == 0:
    print("Even")             # Even
    if x > 5:
        print("Great")        
    else:
        print("Not So great") # Not So great
else:
    print("Odd")              

print("Bye")                  # Bye

# if-elif-else ladder
x = 5
if x == 1:
    print("one")               
elif x == 2:
    print("two")               
elif x == 3:
    print("Three")             
elif x == 4:
    print("Four")              
else:
    print("Wrong Input")       # Wrong Input
