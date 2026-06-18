import socket


def send_iso_image(server_ip:str, server_port:int, iso_file_path:str) -> None:
    """
    Sends an ISO image to a server using a TCP socket.

    Args:
        server_ip (str): IP address of the server.
        server_port (int): Port number to connect to.
        iso_file_path (str): Path to the ISO image file.

    Returns:
        None
    """
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
            client_socket.settimeout(10)  # Set a timeout for connection attempts
            client_socket.connect((server_ip, server_port))
            print(f"Connected to {server_ip}:{server_port}")

            with open(iso_file_path, 'rb') as file:
                print("Sending data...")
                while True:
                    data = file.read(1024)
                    if not data:
                        break
                    client_socket.sendall(data)

            print(f"ISO image sent from {iso_file_path}")
    except ConnectionRefusedError:
        print("Error: Connection refused. Make sure the server is running.")
    except FileNotFoundError:
        print(f"Error: File '{iso_file_path}' not found.")
    except socket.timeout:
        print("Error: Connection timed out. Check server availability.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    server_ip = '127.0.0.1'
    server_port = 12345
    iso_file_path = 'check.iso'

    send_iso_image(server_ip, server_port, iso_file_path)
