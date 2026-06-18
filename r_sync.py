import subprocess
import os


def rsync_transfer(source:str, destination:str, ssh_user:str, ssh_host:str, ssh_port=22):
    """
    Transfers files using rsync over SSH.

    :param source: Source file or directory path
    :param destination: Destination path
    :param ssh_user: SSH username
    :param ssh_host: SSH hostname or IP address
    :param ssh_port: SSH port (default is 22)
    """
    rsync_command = [
        'rsync', '-avz', '-e',
        f'ssh -p {ssh_port}',
        source,
        f'{ssh_user}@{ssh_host}:{destination}'
    ]

    try:
        print("Running rsync command: " + ' '.join(rsync_command))
        result = subprocess.run(rsync_command, check=True, text=True, capture_output=True)
        print("Transfer complete. Output:")
        print(result.stdout)
    except subprocess.CalledProcessError as e:
        print("Error during rsync transfer:")
        print(e.stderr)


if __name__ == "__main__":
    # Define the parameters
    source = '/path/to/snapshot'
    destination = '/path/to/destination/'
    ssh_user = 'username'
    ssh_host = 'data.center.server'
    ssh_port = 22  # Default SSH port, change if needed

    # Ensure the source exists before attempting transfer
    if not os.path.exists(source):
        print(f"Error: The source path '{source}' does not exist.")
    else:
        rsync_transfer(source, destination, ssh_user, ssh_host, ssh_port)
