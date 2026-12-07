# Ethernet Chat

Ethernet Chat is a Python 3 Layer 2 messaging application built with Scapy that sends and receives custom Ethernet frames directly—no IP addresses or TCP/UDP sockets required. It supports both instant single-line chat (`C`) and a `nano` "waterfall" manuscript mode (`N`) that streams multi-line drafts line by line.

## Project Structure

* `EthernetChat/protocol.py` — Defines EtherType `0x88B5` and packs/unpacks the custom binary header (`!4sBHHH`: `ECHT` magic bytes, mode, message/manuscript ID, line number, and payload length) plus UTF-8 payload[cite: 1, 8, 11].
* `EthernetChat/sender.py` — Interactive CLI for quick chat messages and `nano`-based waterfall manuscripts.
* `EthernetChat/receiver.py` — Sniffs incoming frames on the network interface, filters for `0x88B5` and `ECHT`, and prints chat messages or ordered waterfall lines live[cite: 8, 11].
* `requirements.txt` — Lists Python dependencies (such as `scapy`).

---

## How to Get Started

### 1. Navigate to the Project & Activate `.venv`
From `/workspaces/Networks-Final-Project`, check that `.venv` exists and activate it:

```bash
cd /workspaces/Networks-Final-Project
source .venv/bin/activate

### 2. Split your terminals
Do NOT use New Terminal. Just use Split Terminal. 

### 3. Running Program
Only run one of the following commands on each terminal: 
Sender (Client): Sends the message as well as runs the program. 
Receiver (Server): Outputs the message sent by sender.

**Tip**: Run receiver first before sender. Which terminal is which does not matter.
```bash
sudo .venv/bin/python EthernetChat/receiver.py 
sudo .venv/bin/python EthernetChat/sender.py

### 4. Menu Options
You can choose whichever option you want. 
X : Quits and terminates the current session
C : The classic instant quick message -- think of it like a text message.
N : Opens a 'nano' file editor so you can compose a multi-line messsage like an email. 
Other input : Does not throw error, instead repeats the menu options again with a simple error message. 
