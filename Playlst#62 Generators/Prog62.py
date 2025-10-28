#A generator in Python is a special type of function that returns values one at a time,
#  instead of returning them all at once like a normal function.

def topten():

    yield 1
    yield 2
    yield 3
    yield 4

values =  topten()

print(values.__next__()) #1
print(values.__next__())  #2
  


# #Perfect Square Numbers
# def topten():

#     n = 1

#     while n <= 10:
#         sq = n*n
#         yield sq
#         n += 1


# values =  topten()

# for i in values:
#     print(i)        #1 4 9 16 25 36 49 64 81 100 
