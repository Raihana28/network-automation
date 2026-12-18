from netmiko import ConnectHandler

router_device = {
    "device_type": "cisco_ios_telnet",
    "ip": "192.168.56.101",
    "port": 32769,
    "username": "admin",
    "password": "secret",
    "secret": "eve123",
}

commands_to_run = [
    "show version",
    "show ip interface brief",
    "show running-config",
]

net_connect = None
try:
    print("Connecting to R1...")
    net_connect = ConnectHandler(**router_device)
    if router_device["secret"]:
        net_connect.enable()

    for cmd in commands_to_run:
        print(f"\n--- Output for: {cmd} ---")
        output = net_connect.send_command(cmd, read_timeout=30)
        print(output)
except Exception as e:
    print(f"Connection failed: {e}")
finally:
    if net_connect is not None:
        net_connect.disconnect()
        print("\nDisconnected successfully.")