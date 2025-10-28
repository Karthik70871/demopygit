a=10

def something():
    a=15
    print("in fun", a) #in fun 15
something()

print("Outside",a) #outside 10




a=10

def something():
    global a
    a=15
    print("in fun", a) #in fun 15
something()

print("Outside",a)  #Outside 15



a=10
print(id(a)) #140732274893896

def something():
    a=9
    x=globals()['a']
    print(id(x))      #140732274893896
    print("in fun", a) #in fun 9
    globals()['a']=15
something()

print("Outside",a) #outside 15



