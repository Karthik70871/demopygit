def person(name, age):
    print(name)  #navin
    print(age)  #28

person(age=28,name='navin')  


def person(name, age=18):
    print(name) #navin
    print(age)  #28

person('navin',28)  

def sum(*b):

    c=0
    for i in b:
        c=c+i
    print(c)  #123

sum(5,6,34,78) 


