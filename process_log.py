import re

# Имя входного и выходного файлов
input_file = "sample.log"
output_file = "extracted_ips.txt"

def extract_ips(log_file):
    # Регулярное выражение для поиска IP-адресов
    ip_pattern = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'

    found_ips = []

    with open(log_file, 'r', encoding='utf-8') as file:
        for line in file:
            # Поиск IP-адреса в строке
            ips = re.findall(ip_pattern, line)
            if ips:
                found_ips.extend(ips)
                print(f"Найдены IP в строке: {line.strip()} -> {ips}")

    return found_ips

def save_ips(ips, output_file):
    with open(output_file, 'w', encoding='utf-8') as file:
        for ip in ips:
            file.write(ip + '\n')
    print(f"Сохранено {len(ips)} IP-адресов в {output_file}")

if __name__ == "__main__":
    ips = extract_ips(input_file)
    save_ips(ips, output_file)