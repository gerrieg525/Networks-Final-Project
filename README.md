1. Ethernet Chat
For this one you can build a tiny chat protocol that runs on raw Ethernet frames (Layer 2 only). No IP addresses.

Make a sender + receiver that communicate using custom Ethernet frames. These can be between your machine and a VM, or between VMs, or between physical systems. From here, you can use or design a tiny “message format” with a header + payload for your chat.

You will manually set destination MAC addresses for this one to make it easy (or you could try broadcasting as a start).
Receive frames on the interface and decode your protocol.

Python is recommended here (Scapy is great), Wireshark is good for showing the traffic, but you can just demonstrate with your scripts and chatting via console.

Some useful starting points for tutorials:
article: https://www.freecodecamp.org/news/how-to-use-scapy-python-networking/
