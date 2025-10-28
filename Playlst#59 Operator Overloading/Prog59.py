#Operator overloading means giving extra meaning to operators (like +, >, ==,) 



# a = '5'
# b = '6'
#
# print(a + b)
#
# print(str.__add__(a,b))

class Student:

    def __init__(self,m1,m2):
        self.m1 = m1
        self.m2 = m2

    def __add__(self, other):
        m1 = self.m1 + other.m1
        m2 = self.m2 + other.m2
        s3 = Student(m1,m2)

        return  s3


#Overloading > operator
    def __gt__(self, other):
        r1 = self.m1 + self.m2
        r2 = other.m1 + other.m2
        if r1 > r2:
            return True
        else:
            return False

    def __str__(self):
        return '{} {}'.format( self.m1,self.m2)


s1 = Student(58,69)
s2 = Student(69,65)   

s3 = s1 + s2

if s1 > s2:
    print("s1 wins")
else:
    print("s2 wins")   #s2 wins

a = 9
print(a.__str__())    #9

print(s2)   #69 65




#Adding two  Bank Account objects
class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def __add__(self, other):
        return BankAccount(self.balance + other.balance)

    def __str__(self):
        return f"Balance: ₹{self.balance}"

acc1 = BankAccount(2000)
acc2 = BankAccount(3000)

acc3 = acc1 + acc2
print(acc3)              # Balance: ₹5000
