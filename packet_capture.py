try:
    from scapy.all import sniff  # type: ignore
except ImportError:
    print("Warning: scapy module not found. Please install it using 'pip install scapy'")
    sniff = None

packet_count = 0

def process_packet(packet):
    global packet_count
    packet_count += 1
    print("Packet number:", packet_count)

if sniff is not None:
    sniff(prn=process_packet)