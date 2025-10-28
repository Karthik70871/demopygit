
class Student:

    school = 'Telusko'  #class Variable

    def __init__(self,m1,m2,m3):
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3

    def avg(self):  #Instance method
        return (self.m1 + self.m2 + self.m3)/3

    @classmethod            #class method
    def getSchool(cls):
        return cls.school

    @staticmethod          #Static method
    def info():
        print("This is Student class.. in abc module")    #This is Student class.. in abc module

    # def get_m1(self):
    #     return self.m1
    #
    # def set_m1(self,value):
    #     self.m1 = value

s1 = Student(34,47,32)
s2 = Student(89,32,12)



print(s1.avg())           #37.666666666666664
print(Student.getSchool()) #Telusko

Student.info()