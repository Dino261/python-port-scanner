import socket

def scan_port(host, port):
    """
    Attempts a TCP connection to the target host and port.
    Returns True if the port is open, False otherwise.
    """
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5) # Timeout after 0.5 seconds to keep the scan moving
    result = sock.connect_ex((host, port))
    sock.close()
    return result == 0

def main():
    print("--- Beginner Python Port Scanner ---")
    host = input("Enter target IP or hostname: ")
    start_port = int(input("Enter start port: "))
    end_port = int(input("Enter end port: "))
    
    print(f"\nScanning {host} from port {start_port} to {end_port}...\n")
    
    for port in range(start_port, end_port + 1):
        if scan_port(host, port):
            print(f"[+] Port {port} is OPEN")
            
    print("\nScan finished.")

if __name__ == "__main__":
    main()