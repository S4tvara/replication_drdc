import socket


def receive_iso_image(server_ip:str, server_port:int, output_file_path:str):
    """
    Receives an ISO image from a client using a TCP socket.

    Args:
        server_ip (str): IP address to bind the server socket.
        server_port (int): Port number to listen on.
        output_file_path (str): Path to save the received ISO image.

    Returns:
        None
    """
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
            server_socket.bind((server_ip, server_port))
            server_socket.listen(1)
            print(f"Listening on {server_ip}:{server_port}")

            # accept the connection
            client_socket, client_address = server_socket.accept()
            print(f"Accepted connection from {client_address}")

            with open(output_file_path, "wb") as output_file:
                print(f"Receiving image from {client_address}")
                while True:
                    data = client_socket.recv(1024)
                    if not data:
                        break
                    output_file.write(data)

            print(f"ISO image received and saved to {output_file_path}")
    except OSError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    server_ip = '0.0.0.0'  # Listen on all available interfaces
    server_port = 12345
    output_file_path = 'received_image.iso'

    receive_iso_image(server_ip, server_port, output_file_path)
