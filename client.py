import socket

def client() -> None:

    HOST = '217.71.129.139'
    PORT = 5892

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((HOST, PORT))

    data = client_socket.recv(1024).decode()
    print("Server: " + data)

    message = input(": ")

    while message.lower().strip() != 'выход':
        client_socket.send(message.encode())
        data = client_socket.recv(1024).decode()
        print('Server: ' + data)

        message = input(": ")
    client_socket.close()

if __name__ == '__main__': 
    client()
