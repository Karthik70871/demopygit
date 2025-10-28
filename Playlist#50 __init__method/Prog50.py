
# __init__	Special method (constructor) called automatically when you create an object
# Purpose	To initialize variables (set values for that object)



class Computer:
    def __init__(self,cpu,ram):
        self.cpu=cpu
        self.ram=ram

    
    def config(self):
        print("Config is ",self.cpu,self.ram)  #Config is  i5 16  ,  #Config is  Rayzen 3 8   
                                               


com1=Computer('i5',16)
com2=Computer('Rayzen 3',8)

com1.config()
com2.config()