from array import *




vals = array('i', [5, 9, -8, 4, 2])

print(vals.buffer_info())      
print(vals.typecode)         
vals.reverse()                

for e in vals:
    print(e)                   # 2 4 -8 9 5



vals = array('u', ['a', 'e', 'i'])

for e in vals:
    print(e)                   # a  e  i


vals = array('i', [5, 9, 8, 4, 2])
newArr = array(vals.typecode, (a * a for a in vals))  # squares each element

for e in newArr:
    print(e)                   # 25 81 64 16 4


vals = array('i', [5, 9, 8, 4, 2])
newArr = array(vals.typecode, (a * a for a in vals))

i = 0
while i < len(newArr):
    print(newArr[i])           # 25 81 64 16 4
    i += 1
