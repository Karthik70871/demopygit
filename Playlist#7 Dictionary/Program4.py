data = {1:'Navin', 2:'Kiran', 4:'Harsh'}
print(data)                # {1: 'Navin', 2: 'Kiran', 4: 'Harsh'}

print(data[4])             # Harsh
print(data[1])             # Navin

# print(data[3])  would give KeyError if uncommented
print(data.get(1))         # Navin
print(data.get(3))         # None
print(data.get(1,'Not found'))  # Navin
print(data.get(3,'Not Found'))  # Not Found

# Creating dictionary using zip
keys = ['navin','kiran','harsh']
values = ['python','java','JS']
data = dict(zip(keys, values))
print(data)                # {'navin': 'python', 'kiran': 'java', 'harsh': 'JS'}

# Adding a new key-value pair
data["monica"] = "cs"
print(data)                # {'navin': 'python', 'kiran': 'java', 'harsh': 'JS', 'monica': 'cs'}

# Dictionary with nested data structures
prog = {
    'JS':'Atom',
    'CS':'VS',
    'Python':['pycharm','sublime'],
    'java':{'JSE':'netbeans','JEE':'Eclipse'}
}
print(prog)  
            # {'JS': 'Atom', 'CS': 'VS', 'Python': ['pycharm', 'sublime'], 'java': {'JSE': 'netbeans', 'JEE': 'Eclipse'}}
