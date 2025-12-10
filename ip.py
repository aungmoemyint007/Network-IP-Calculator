import ipaddress

def ip_network_calculator(ip, subnet_mask):
    # Combine IP address and subnet mask into a network
    network = ipaddress.IPv4Network(f'{ip}/{subnet_mask}', strict=False)

    # Network details
    network_address = network.network_address
    broadcast_address = network.broadcast_address
    netmask = network.netmask
    first_host = network.network_address + 1
    last_host = network.broadcast_address - 1
    total_hosts = network.num_addresses - 2  # excluding network and broadcast addresses

    print(f"IP Address: {ip}")
    print(f"Subnet Mask: {subnet_mask}")
    print(f"Network Address: {network_address}")
    print(f"Broadcast Address: {broadcast_address}")
    print(f"Netmask: {netmask}")
    print(f"First Host: {first_host}")
    print(f"Last Host: {last_host}")
    print(f"Total Hosts: {total_hosts}")

# Example usage
ip = "192.168.1.10"
subnet_mask = "255.255.255.0"
ip_network_calculator(ip, subnet_mask)
