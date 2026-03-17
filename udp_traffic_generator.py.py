# udp_traffic_generator.py
# Purpose: Generate UDP packets to observe traffic patterns in a lab setup
# NOTE: Run only inside isolated VM network

from scapy.all import IP, UDP, Raw, send
import random
import string
import time


def make_data(size):
    """
    Generate random string payload of given size
    """
    characters = string.ascii_letters + string.digits
    return "".join(random.choice(characters) for _ in range(size))


def create_packet(dst_ip):
    """
    Construct UDP packet with random source/destination ports
    """
    src_ip = ".".join(str(random.randint(1, 254)) for _ in range(4))
    src_port = random.randint(1024, 65535)
    dst_port = random.randint(1, 65535)

    payload = make_data(128)

    packet = IP(src=src_ip, dst=dst_ip) / \
             UDP(sport=src_port, dport=dst_port) / \
             Raw(load=payload)

    return packet


def run_generator(target_ip, total=200, delay=0.02):
    """
    Send UDP packets continuously with slight delay
    """
    print(f"\n[START] UDP traffic generation → {target_ip}")

    sent_packets = 0

    for i in range(total):
        pkt = create_packet(target_ip)
        send(pkt, verbose=False)

        sent_packets += 1

        # Display progress every 40 packets
        if sent_packets % 40 == 0:
            print(f"[INFO] {sent_packets} UDP packets sent")

        time.sleep(delay)

    print(f"\n[END] Total UDP packets sent: {sent_packets}")


if __name__ == "__main__":
    ip = input("Enter Target IP: ")

    run_generator(target_ip=ip)