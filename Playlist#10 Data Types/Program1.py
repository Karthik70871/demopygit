

#float
num=2.5
print(type(num)) #<class 'float'>

#int
num=5
print(type(num)) #<class 'int'>

#Complex
num=6+9j
print(type(num)) #<class 'complex'>

a=5.6
b=int(a) #5

print(b) #5.0

k=float(b) 
print(k) #

k=6
c=complex(b,k) 
print(c)  #(5+6j)

#bool
bool=b<k
print(bool) #True

print(type(bool)) #<class 'bool'>

print(b>k) #False

print(int(True)) #1
print(int(False)) #0