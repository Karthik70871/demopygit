# Input three numbers from user
num1 = int(input("Enter 1st number: "))   #  10
num2 = int(input("Enter 2nd number: "))   #  25
num3 = int(input("Enter 3rd number: "))   #  15

# Find the greatest number
if num1 >= num2 and num1 >= num3:
    greatest = num1
elif num2 >= num1 and num2 >= num3:
    greatest = num2
else:
    greatest = num3

print("The greatest number is:", greatest)  # The greatest number is: 25
