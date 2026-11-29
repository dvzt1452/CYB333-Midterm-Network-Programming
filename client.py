
import socket

HOST = "127.0.0.1"
PORT = 5000


def start_client():
    # Create a TCP socket
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Set a timeout for connection attempts
    client_socket.settimeout(5)

    try:
        # Connect to the server
        client_socket.connect((HOST, PORT))
        print(f"Connected to server at {HOST}:{PORT}")

        while True:
            message = input("Enter message (or quit): ")

            # Send message to the server
            client_socket.sendall(message.encode("utf-8"))

            # Receive server response
            response = client_socket.recv(1024)

            if not response:
                print("Server disconnected.")
                break

            print(f"Server response: {response.decode('utf-8')}")

            if message.lower() == "quit":
                break

    except ConnectionRefusedError:
        print("Connection failed: Server is not running.")

    except socket.timeout:
        print("Connection timed out.")

    except OSError as error:
        print(f"Client error: {error}")

    finally:
        client_socket.close()
        print("Client socket closed.")


if __name__ == "__main__":
    start_client()
