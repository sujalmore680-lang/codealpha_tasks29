from scapy.all import sniff, IP, TCP, UDP

def packet_callback(packet):
    if IP in packet:
        ip = packet[IP]
        print("\n=== New Packet ===")
        print("Source IP:", ip.src)
        print("Destination IP:", ip.dst)
        print("Protocol:", ip.proto)

        if TCP in packet:
            print("TCP Source Port:", packet[TCP].sport)
            print("TCP Destination Port:", packet[TCP].dport)

        elif UDP in packet:
            print("UDP Source Port:", packet[UDP].sport)
            print("UDP Destination Port:", packet[UDP].dport)

sniff(prn=packet_callback, count=10)
