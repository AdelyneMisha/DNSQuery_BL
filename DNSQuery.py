import socket

def resolve(domain):
    try:
        ipv4_add = socket.gethostbyname(domain)
        print(f"IPv4 Address of {domain}: {ipv4_add}")
        
        ipv6_add = socket.getaddrinfo(domain, None, socket.AF_INET6)
        ipv6_add = ipv6_add[0][4][0]
        print(f"IPv6 Address of {domain}: {ipv6_add}")

    except socket.gaierror as e:
        print(f"Error resolving {domain}: {e}")

resolve("www.kame.net")
