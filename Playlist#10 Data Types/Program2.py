#Sequence data types

#list
lst=[25,36,45,12] 
print(type(lst))  #<class 'list'>

#set
s={25,36,45,15,12,25} 
print(s) #{36, 25, 12, 45, 15}
print(type(s)) #<class 'set'>

#tuple
t=(25,36,4,57,12) 
print(type(t)) #<class 'tuple'>

#string
s="karthik"
print(type(s)) #<class 'str'>

#range
range(10)
print(range(10)) #range(0, 10)
print(list(range(10))) #[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

print(list(range(2,10,2))) #[2, 4, 6, 8]
print(type(range(10))) #<class 'range'>

#Dictionary
d={'navin':'samsung','rahul':'Iphone','kiran':'oneplus'}
print(d) #{'navin': 'samsung', 'rahul': 'Iphone', 'kiran': 'oneplus'}

print(d.keys()) #  dict_keys(['navin', 'rahul', 'kiran'])
print(d.values()) # dict_values(['samsung', 'Iphone', 'oneplus'])
print(d.get('kiran')) #oneplus