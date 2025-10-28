import sys

sys.setrecursionlimit(2000)
print(sys.getrecursionlimit())

i=0

def greet():
    global i
    i+=1
    print("Hello",i)   #Prints Hello Upto 1997
    greet()

greet()