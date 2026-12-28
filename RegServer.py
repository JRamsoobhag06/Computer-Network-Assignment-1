from socket import *

serverPort = 12004
serverSocket = socket(AF_INET, SOCK_STREAM)
serverSocket.bind(('', serverPort))
serverSocket.listen(1)

print("TCP registration server 'JACOB RAMSOOBHAG' is waiting for a connect.")

connectionSocket, address = serverSocket.accept()

print("Client has successfully connected!")

registrationTotal = {
    "COMP1600": 0,
    "COMP1601": 0,
    "COMP2602": 0,
    "COMP3606": 0,
    "INFO2600": 0
}

while True:
    data = connectionSocket.recv(2048).decode()

    if data == "END":
        break

    registrationTotal[data] = registrationTotal[data] + 1

    print("Received registration for " + data)

    message = "Registration recorded for " + data
    connectionSocket.send(message.encode())



print("\nFINAL REGISTRATION TOTALS")

for course in sorted(registrationTotal):
    print(course + ": " + str(registrationTotal[course]) + " registrations")


highestCourse = ""
highestNumber = 0

for course in registrationTotal:
    if registrationTotal[course] > highestNumber:
        highestNumber = registrationTotal[course]
        highestCourse = course

highestMessage = highestCourse + " has the highest number of registrations."

print(highestMessage)


summary = "FINAL REGISTRATION TOTALS\n"

for course in sorted(registrationTotal):
    summary = summary + course + ": " + str(registrationTotal[course]) + " registrations\n"

summary = summary + highestMessage

connectionSocket.send(summary.encode())

connectionSocket.close()
serverSocket.close()