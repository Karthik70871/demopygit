def person(name, **data):
    print(name)  #navin
    print(data)  #{'age': 28, 'city': 'Mumbai', 'mob': 973155}
person('navin',age=28,city='Mumbai',mob=973155)


def person(name, **data):
    print(name) # navin

    for i,j in data.items():
        print(i,j)       #   age 28   city Mumbai mob 973155

person('navin',age=28,city='Mumbai',mob=973155)