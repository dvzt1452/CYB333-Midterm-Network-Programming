
import socket

HOST = "127.0.0.1"
PORT = 5000


def start_server():
    # TCP SOCKET
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # ports to be reused immediately after the server is closed
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    try:
        # binding local host and port to socket 
        server_socket.bind((HOST, PORT))

        # incoming connections will be queued up to 1
        server_socket.listen(1)
        print(f"Server listening on {HOST}:{PORT}")

        # accept connection to client and return a new socket object and the address of the client
        client_socket, client_address = server_socket.accept()

        with client_socket:
            print(f"Connected by {client_address}")

            while True:
                # Recievng data from the client 
                data = client_socket.recv(1024)

                # stop only if client disconnects or sends a quit command
                if not data:
                    print("Client disconnected.")
                    break

                message = data.decode("utf-8").strip()
                print(f"Client says: {message}")

                # exit command to close the server connection 
                if message.lower() == "quit":
                    response = "Server closing connection."
                    client_socket.sendall(response.encode("utf-8"))
                    print(response)
                    break

                # resonding back to the client with a message
                response = f"Server received: {message}"
                client_socket.sendall(response.encode("utf-8"))

    except OSError as error:
        print(f"Server error: {error}")

    finally:
        server_socket.close()
        print("Server socket closed.")


if __name__ == "__main__":
    start_server()
