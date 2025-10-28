import socket  

s = socket.socket()  # Create a socket object
print("Socket Created")

s.bind(('localhost', 9731)) 
s.listen(3) 
print('Waiting for connections...')


while True:
    c, addr = s.accept()  # Accept a connection from a client
    name = c.recv(1024).decode()  # Receive the client's name (up to 1024 bytes)
    print("Connected with:", addr, name)  # Print client address and name
    
    c.send(bytes('Welcome to Telusko', 'utf-8'))  # Send a welcome message to the client
c.close()  
