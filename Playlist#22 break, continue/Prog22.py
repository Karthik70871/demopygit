
av = 5
x = int(input("How many Candies you want? "))   #  enter 7

i = 1
while i <= x:
    if i > av:
        print("Out of stock")                     
        break
    print("Candy")                                # Candy printed 5 times for i=1 to 5
    i += 1

print("Bye")                                     # Bye


#  Skip numbers divisible by 3 and 5
for i in range(1, 21):                          
    if i % 3 == 0 and i % 5 == 0:
        continue
    print(i)                                     # Prints all numbers except 15

print("Bye")                                     # Bye


#  Print only even numbers using pass
for i in range(1, 11):                          
    if i % 2 != 0:
        pass                                    
    else:
        print(i)                                 # Prints even numbers: 2,4,6,8,10

print("Bye")                                     # Bye
