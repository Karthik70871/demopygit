num=5
print(id(5)) #140731181491112

name='navin'
print(id(name)) #2153079210096

a=10
b=a
print(a) #10
print(b) #10

print(id(a)) #140731181491272
print(id(b)) #140731181491272

k=10
print(id(k)) #140731181491272

a=9
print(id(a))  #140731181491272

print(id(b))  #140731181491272

k=a
print(id(k)) #140731181491272

b=8
print(id(b)) #140731181491272

PI=3.14
print(PI)  #3.14
print(type(PI))  #<class 'float'>