def validate_ip(ip):
    parts = ip.split('.')

    if len(parts) != 4:
        return False

    for part in parts:
        if not part.isdigit():
            return False

        num = int(part)

        if num < 0 or num > 255:
            return False

    return True


ip = input("Enter IP Address: ")

if validate_ip(ip):
    print("Valid IP Address")
else:
    print("Invalid IP Address")
