import socket  


c = socket.socket()  
c.connect(('localhost', 9731)) 

name = input("Enter your name: ")  
c.send(bytes(name, 'utf-8'))  # Send the name to the server (converted to bytes)

print(c.recv(1024).decode())  
