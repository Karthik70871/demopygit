#The zip() function takes two or more iterables (like lists, tuples, set etc.) and combines them into a single iterable of tuples, 
# where each tuple contains elements from the same position.

names=("Navin","Kiran","Harsh","Navin")
comps=("Dell","Apple","MS","Dell")

zipped=list(zip(names,comps) )
print(zipped)                       #<zip object at 0x00000286D93FEA40>

print(zipped)                       #[('Navin', 'Dell'), ('Kiran', 'Apple'), ('Harsh', 'MS'), ('Navin', 'Dell')]

zipped=set(zip(names,comps) )
print(zipped)                       #{('Harsh', 'MS'), ('Navin', 'Dell'), ('Kiran', 'Apple')}


zipped=dict(zip(names,comps) )
print(zipped)                       # {'Navin': 'Dell', 'Kiran': 'Apple', 'Harsh': 'MS'}

for (a,b) in zipped:
    print(a,b)                       #It will prints Navin dell, kiran Apple, Harsh Ms, Navin dell