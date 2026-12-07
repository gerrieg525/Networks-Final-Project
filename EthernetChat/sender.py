import os
import random
import subprocess
import tempfile
import time
from scapy.all import Ether, sendp
from protocol import ETHERTYPE, MODE_CHAT, MODE_WATERFALL, MODE_END, pack_frame

IFACE = "eth0"  
DEST_MAC = "ff:ff:ff:ff:ff:ff"  


def send_custom(mode: int, msg_id: int, line_no: int, text: str):
    data = pack_frame(mode, msg_id, line_no, text)
    frame = Ether(dst=DEST_MAC, type=ETHERTYPE) / data
    sendp(frame, iface=IFACE, verbose=False)


def compose_waterfall():
    with tempfile.NamedTemporaryFile(mode="w+", suffix=".txt", delete=False) as tmp:
        tmp_path = tmp.name

    try:
        subprocess.run(["nano", tmp_path], check=True)
        with open(tmp_path, "r", encoding="utf-8") as f:
            lines = [line.rstrip("\n") for line in f if line.strip()]

        if not lines:
            print("Empty manuscript—nothing sent.\n")
            return

        msg_id = random.randint(1, 65535)
        for idx, line in enumerate(lines, start=1):
            send_custom(MODE_WATERFALL, msg_id, idx, line)
            print(f"  [Sent line {idx}/{len(lines)}] {line}")
            time.sleep(0.15) 

        send_custom(MODE_END, msg_id, len(lines) + 1, "END")
        print("Waterfall manuscript complete!\n")
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)


def main():
    print("Welcome to the Ethernet Chat Hub! I will be your assistant helper today!\n")
    while True:
        print("'C' : Quick Chat | 'N' : Open Nano Waterfall Manuscript | 'X' : Exit")
        choice = input("Choice: ").strip().upper()

        if choice == "C":
            msg = input("Message: ").strip()
            if msg:
                send_custom(MODE_CHAT, random.randint(1, 65535), 1, msg)
                print("[Sent]\n")
        elif choice == "N":
            compose_waterfall()
        elif choice == "X":
            print("Thank you for using our program! Have a good day.")
            break
        else:
            print("Invalid choice. Enter C, N, or X.\n")


if __name__ == "__main__":
    main()