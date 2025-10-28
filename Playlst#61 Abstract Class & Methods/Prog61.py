
#Abstraction means hiding internal details and showing only the necessary functionality to the user.

from abc import ABC, abstractmethod

class Computer(ABC):
    @abstractmethod
    def process(self):
        pass


class Laptop(Computer):
    def process(self):
        print("its running")


class Programmer:
    def work(self,com):
        print("Solving Bugs")   #Solving Bugs
        com.process()       #its running


# com=Computer()
com1=Laptop()
prog1=Programmer()
prog1.work(com1)     #Solving Bugs  , #its running