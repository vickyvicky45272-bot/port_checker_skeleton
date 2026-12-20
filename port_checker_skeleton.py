"""Port status checker for authorized practice targets only."""
import socket

MAX_PORTS = 100
ALLOWED_HOSTS = {"127.0.0.1", "scanme.nmap.org"}


def parse_ports(text):
    """Parse one port or an inclusive range; reject invalid or oversized input."""
    text = text.strip()
    try:
        if "-" in text:
            parts = text.split("-")
            if len(parts) != 2:
                raise ValueError
            start, end = map(int, parts)
        else:
            start = end = int(text)
    except ValueError:
        raise ValueError("enter a valid port number or range")

    if not (1 <= start <= 65535 and 1 <= end <= 65535):
        raise ValueError("port must be 1-65535")
    if start > end:
        raise ValueError("range start must not be greater than range end")
    if end - start + 1 > MAX_PORTS:
        raise ValueError(f"range must contain no more than {MAX_PORTS} ports")
    return list(range(start, end + 1))


def check_port(host, port, timeout=1.0):
    """Return True when a TCP connection succeeds; always close the socket."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    try:
        return sock.connect_ex((host, port)) == 0
    finally:
        sock.close()


def main():
    host = input("Host (127.0.0.1 or scanme.nmap.org): ").strip()
    if host not in ALLOWED_HOSTS:
        print("Host not allowed. Use only 127.0.0.1 or scanme.nmap.org.")
        return

    try:
        socket.gethostbyname(host)
    except socket.gaierror:
        print("Cannot resolve host. Check the host name and network connection.")
        return

    try:
        ports = parse_ports(input("Port or range (e.g. 8000 or 20-25): "))
    except ValueError as err:
        print("Invalid port:", err)
        return

    for port in ports:
        try:
            status = "Open" if check_port(host, port) else "Closed"
        except OSError as err:
            status = f"Error ({err})"
        print(f"{host}:{port} {status}")


if __name__ == "__main__":
    main()
