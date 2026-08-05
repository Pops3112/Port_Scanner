import socket
from datetime import datetime

target_ip = input("Enter the target IP: ")


single_port_choice = input("Do you want to check only a single specific port? (y/n): ").lower()

if single_port_choice == 'y':

    port = int(input("Which port?: "))

    start_port = port

    end_port = port

else:
    
    start_port_input = input("Start port (1 - 1023): ")

    start_port = 1 if start_port_input == "" else int(start_port_input)

    end_port_input = input("End port (1 - 1023): ")

    end_port = 1023 if end_port_input == "" else int(end_port_input)

print("-" * 50)

print(f"Scanning target: {target_ip} (Ports: {start_port} to {end_port})")

print(f"Time started: {datetime.now()}")

print("-" * 50)

try:

    for port in range(start_port, end_port + 1):

        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        s.settimeout(0.5)
        
        result = s.connect_ex((target_ip, port))
        
        if result == 0:
            
            print(f"Port {port}: OPEN")
            
        s.close()

except KeyboardInterrupt:

    print("\nScan interrupted by user.")

except socket.gaierror:

    print("\nHostname could not be resolved.")

except socket.error:

    print("\nCould not connect to server.")

print("-" * 50)

print("Scan completed!")