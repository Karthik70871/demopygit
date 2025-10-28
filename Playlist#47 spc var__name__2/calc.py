def add():
    print("result 1 is ", __name__)  #result 1 is  __main__


def sub():
    print("result 2 is ") # result 2 is 


def main():
    print("in Calc main") #in Calc main
    add()
    sub()

if __name__ == "__main__":
    main()