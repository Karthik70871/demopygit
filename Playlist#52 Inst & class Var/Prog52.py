
class Car:

    wheels = 4   #Class Variable

    def __init__(self):
        self.mil = 10       #Instance Var
        self.com = "BMW"    #Instance Var


c1 = Car()
c2 = Car()

c1.mil = 8
Car.wheels = 5

print(c1.com , c1.mil , c1.wheels)   #BMW 8 5
print(c2.com , c2.mil , c2.wheels)   #BMW 10 5