
# def update(x):
#     print(id(x))    #140732291081288  
#     x = 8           
#     print(id(x))    #140732291081224
#     print("x", x)   # X 8

# a = 10
# print(id(a))     #140732291081288  
# update(a)        
# print("a ", a)     # a 10 



# def update(lst):
#     print(id(lst))   # 1874229822144  
#     lst[1] = 25         
#     print(id(lst))    # 1874229822144   
#     print("x ", lst)   # x  [10, 25, 30]

# lst = [10, 20, 30] 
# print(id(lst))      # 1874229822144
# update(lst)
# print("lst", lst)     #lst [10, 25, 30] 


#Call by Value
def modify(x):
    print("Inside function before:", x)    #10
    x = 20      # creates a new object
    print("Inside function after:", x)   #20

a = 10
modify(a)
print("Outside function:", a)  #10



#Call by Reference
def modify_list(lst):
    print("Inside function before:", lst) #[10,20,30]
    lst[1] = 99
    print("Inside function after:", lst) #[10,99,30]

numbers = [10, 20, 30]
modify_list(numbers)
print("Outside function:", numbers)  #[10,99,30]

