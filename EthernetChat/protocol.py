import struct

ETHERTYPE = 0x88B5  
MAGIC = b"ECHT"
HEADER_FMT = "!4sBHHH"  
HEADER_SIZE = struct.calcsize(HEADER_FMT)

MODE_CHAT = 1
MODE_WATERFALL = 2
MODE_END = 3


def pack_frame(mode: int, msg_id: int, line_no: int, text: str) -> bytes:
    payload = text.encode("utf-8")[:1400]  
    header = struct.pack(HEADER_FMT, MAGIC, mode, msg_id, line_no, len(payload))
    return header + payload


def unpack_frame(raw_bytes: bytes):
    if len(raw_bytes) < HEADER_SIZE:
        return None
    magic, mode, msg_id, line_no, length = struct.unpack(
        HEADER_FMT, raw_bytes[:HEADER_SIZE]
    )
    if magic != MAGIC:
        return None
    payload = raw_bytes[HEADER_SIZE : HEADER_SIZE + length].decode(
        "utf-8", errors="replace"
    )
    return mode, msg_id, line_no, payload