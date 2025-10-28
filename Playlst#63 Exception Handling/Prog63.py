#In Python, exception handling is a way to handle errors in our program without stopping it suddenly.

a = 5
b = 2

try:
    print("resource Open")
    print(a/b)        #2.5
    k = int(input("Enter a number"))
    print(k)  #w

except ZeroDivisionError as e:
    print("Hey, You cannot divide a Number by Zero" , e)

except ValueError as e:
    print("Invalid Input")   #Invalid Input

except Exception as e:
    print("Something went Wrong...")

finally:
    print("resource Closed")  #resource Closed