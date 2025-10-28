#Don’t check the object’s type, just check if it has the required method



class Pycharm:
    def execute(self):
        print("Compiling")
        print("running")

class MyEditor:
    def execute(self):
        print("Spell Check")         
        print("Convention Check")
        print("Compiling")
        print("Running")


class Laptop:
    def code(self,ide):
        ide.execute()

ide=MyEditor()

lap1=Laptop()
lap1.code(ide)   #Spell Check ,  Convention Check ,Compiling ,Running