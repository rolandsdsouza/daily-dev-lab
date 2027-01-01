"""Check IPv4 subnet membership without contacting a network."""

from ipaddress import IPv4Address, IPv4Network


def in_subnet(address: str, cidr: str) -> bool:
    """Check membership, including network and broadcast addresses."""
    return IPv4Address(address) in IPv4Network(cidr, strict=True)


if __name__ == "__main__":
    network = "192.0.2.64/26"
    for ip in ("192.0.2.64", "192.0.2.127", "192.0.2.128"):
        print(f"{ip} in {network} -> {in_subnet(ip, network)}")
