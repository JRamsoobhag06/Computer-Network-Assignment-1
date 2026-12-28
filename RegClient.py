from socket import *

serverName = "localhost"
serverPort = 12004

clientSocket = socket(AF_INET, SOCK_STREAM)

clientSocket.connect((serverName, serverPort))

print("Connected to TCP registration server.")

file = open("registrations.txt", "r")

count = 0

for line in file:
    course = line.strip()

    clientSocket.send(course.encode())

    response = clientSocket.recv(2048).decode()

    print(response)

    count = count + 1

file.close()

clientSocket.send("END".encode())

print("\nEnd of Registration Data, " + str(count) + " course codes sent")

summary = clientSocket.recv(4096).decode()

print(summary)

clientSocket.close()