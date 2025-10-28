

#Method Overloading
class Student:

    def __init__(self, m1, m2):
        self.m1 = m1
        self.m2 = m2

    def sum(self, a=None, b=None, c=None):
        s = 0

        if a is not None and b is not None and c is not None:
            s = a + b + c
        elif a is not None and b is not None:
            s = a + b
        elif a is not None:
            s = a
        else:
            s = 0

        return s

s1 = Student(58, 69)

print(s1.sum(5, 5))


# #Method Overriding

# class A:
#     def show(self):
#         print("in A Show")

    
# class B(A):
#     def show(self):
#         print(" in B show")

# a1=B()
# a1.show()   # in B show

