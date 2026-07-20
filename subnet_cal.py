#!/usr/bin/env python3
"""

import ipaddress
import sys


def calculate_subnet(cidr):
    """Calculate and display subnet details from CIDR notation."""
    try:
        network = ipaddress.ip_network(cidr, strict=False)
    except ValueError as e:
        print(f"Error: {e}")
        return

    hosts = list(network.hosts())

    print(f"\n{'='*45}")
    print(f"  Subnet Calculator Results")
    print(f"{'='*45}")
    print(f"  Input:           {cidr}")
    print(f"  Network:         {network.network_address}")
    print(f"  Netmask:         {network.netmask}")
    print(f"  Wildcard:        {network.hostmask}")
    print(f"  Broadcast:       {network.broadcast_address}")
    print(f"  First host:      {hosts[0] if hosts else 'N/A'}")
    print(f"  Last host:       {hosts[-1] if hosts else 'N/A'}")
    print(f"  Usable hosts:    {len(hosts)}")
    print(f"  Total addresses: {network.num_addresses}")
    print(f"  Prefix length:   /{network.prefixlen}")
    print(f"  Private:         {network.is_private}")
    print(f"{'='*45}\n")


def main():
    if len(sys.argv) > 1:
        calculate_subnet(sys.argv[1])
    else:
        print("Subnet Calculator")
        print("-" * 30)
        while True:
            cidr = input("\nEnter CIDR (e.g. 10.0.0.0/16) or 'quit': ").strip()
            if cidr.lower() in ('quit', 'q', 'exit'):
                print("Done.")
                break
            calculate_subnet(cidr)


if __name__ == "__main__":
    main()
