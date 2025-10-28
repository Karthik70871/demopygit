
#We can create a object of inner class inside the outer class
#we csn create a object of inner class outside the outer class provided outer class name to call it

class Student:

    def __init__(self,name,rollno):
        self.name = name
        self.rollno = rollno
        self.lap = self.Laptop()

    def show(self):
        print(self.name , self.rollno)  #Navin 2
        self.lap.show()

    class Laptop:

        def __init__(self):
            self.brand = "Hp"
            self.cpu = 'i5'
            self.ram = 8

        def show(self):
            print(self.brand,self.cpu,self.ram)  #Hp i5 8


s1 = Student('Navin',2)
s2 = Student('Jenny',3)

s1.show()

lap1 = Student.Laptop()

lap1 = s1.lap
lap2 = s2.lap

print(id(lap1))   #1671241201424
print(id(lap2))   #1671241201552