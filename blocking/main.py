import ipaddress

with open("blocked-networks.txt", "r", encoding="utf-8") as f:
    # Читаем строки, убираем пробелы и преобразуем в объекты сетей
    networks = [ipaddress.ip_network(line.strip(), strict=False) for line in f if line.strip()]

# Объединяем пересекающиеся или вложенные подсети, чтобы избежать дублирования
merged_networks = ipaddress.collapse_addresses(networks)

total_ips = sum(net.num_addresses for net in merged_networks)
print(f"Общее число IP-адресов: {total_ips:,}".replace(",", " "))