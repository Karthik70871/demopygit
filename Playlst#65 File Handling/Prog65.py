#like creating, reading, writing, and deleting files using Python.
#It allows your program to store data permanently (not just temporarily in memory).

f=open('MyData','a')       #Append (adds data to end of file)
f=open('MyData','r')          #Read (file must exist)
print(f.readline(4),end="")


f1=open('abc','a')
f1.write("Something")
f1.write("People")
f1.write("mobile")

f1=open('abc','w')        #Write (creates new file or overwrites existing)

for data in f:
    f1.write(data)
