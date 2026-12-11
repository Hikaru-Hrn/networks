import ipaddress

prefix = int(input("Введите префикс подсети (0-32): ").strip().lstrip("/"))
net = ipaddress.IPv4Network(f"0.0.0.0/{prefix}")
print(f"Маска подсети для /{prefix}: {net.netmask}")