from scapy.all import Ether, sniff
from protocol import ETHERTYPE, MODE_CHAT, MODE_WATERFALL, MODE_END, unpack_frame

IFACE = "eth0"


def handle_packet(pkt):
    if Ether not in pkt or pkt[Ether].type != ETHERTYPE:
        return

    parsed = unpack_frame(bytes(pkt[Ether].payload))
    if not parsed:
        return

    mode, msg_id, line_no, text = parsed
    src_mac = pkt[Ether].src

    if mode == MODE_CHAT:
        print(f"\n[{src_mac}] {text}")
    elif mode == MODE_WATERFALL:
        if line_no == 1:
            print(f"\n--- Incoming Waterfall Manuscript #{msg_id} from {src_mac} ---")
        print(f"  {line_no:02d} | {text}")
    elif mode == MODE_END:
        print(f"--- End of Manuscript #{msg_id} ---\n")


if __name__ == "__main__":
    print(f"Listening for Ethernet Chat frames on {IFACE}...")
    sniff(iface=IFACE, prn=handle_packet, store=False)