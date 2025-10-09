#!/usr/bin/env python3
# Demo: MAC & Ethernet-like Frame with CRC32
# Run: python3 demo_mac_frame.py
import uuid, binascii, struct, random, sys
def get_mac_address():
    node = uuid.getnode()
    mac = ':'.join(f"{(node >> ele) & 0xff:02x}" for ele in range(40, -1, -8))
    return mac
def mac_str_to_bytes(mac_str):
    return bytes(int(x, 16) for x in mac_str.split(':'))
def create_ethernet_like_frame(dst_mac, src_mac, ethertype, payload_bytes):
    dst = mac_str_to_bytes(dst_mac)
    src = mac_str_to_bytes(src_mac)
    eth = struct.pack('!H', ethertype)
    header_and_payload = dst + src + eth + payload_bytes
    crc = binascii.crc32(header_and_payload) & 0xffffffff
    crc_bytes = struct.pack('!I', crc)
    frame = header_and_payload + crc_bytes
    return frame, crc
def pretty_print_frame(frame_bytes):
    hexstr = frame_bytes.hex()
    parts = [hexstr[i:i+2] for i in range(0, len(hexstr), 2)]
    grouped = [''.join(parts[i:i+6]) for i in range(0, len(parts), 6)]
    print("Frame hex (grouped by 6 bytes):")
    for g in grouped:
        print(' '.join([g[i:i+2] for i in range(0, len(g), 2)]))
def simulate_bit_flip(data: bytearray, byte_index: int, bit_index: int):
    mask = 1 << bit_index
    data[byte_index] ^= mask
    return data
def main():
    print("=== Network Lab Demo: MAC & Basic Ethernet-like Frame with CRC ===")
    src_mac = get_mac_address()
    dst_mac = 'ff:ff:ff:ff:ff:ff'
    print(f"Detected source MAC: {src_mac}")
    print(f"Using destination MAC: {dst_mac}")
    payload_text = "Hello, Network Lab! This is a test payload."
    payload = payload_text.encode('utf-8')
    ethertype = 0x0800
    frame, crc = create_ethernet_like_frame(dst_mac, src_mac, ethertype, payload)
    print(f"Constructed frame length: {len(frame)} bytes (including CRC)")
    print(f"Computed CRC32: 0x{crc:08x}")
    print('\n--- Frame (before error) ---')
    pretty_print_frame(frame)
    received_header_payload = frame[:-4]
    received_crc_bytes = frame[-4:]
    received_crc = struct.unpack('!I', received_crc_bytes)[0]
    recomputed = binascii.crc32(received_header_payload) & 0xffffffff
    print(f"Verify CRC: received=0x{received_crc:08x}, recomputed=0x{recomputed:08x}")
    if received_crc == recomputed:
        print("CRC OK: No error detected.")
    else:
        print("CRC MISMATCH: Error detected!")
    print('\n--- Simulating single-bit error in payload ---')
    corrupted = bytearray(frame)
    payload_start = 14
    if len(payload) == 0:
        print("Payload empty, cannot simulate payload error.")
        sys.exit(1)
    byte_idx = payload_start + random.randint(0, len(payload)-1)
    bit_idx = random.randint(0, 7)
    orig_byte = corrupted[byte_idx]
    simulate_bit_flip(corrupted, byte_idx, bit_idx)
    new_byte = corrupted[byte_idx]
    print(f"Flipped bit {bit_idx} in byte index {byte_idx} (orig 0x{orig_byte:02x} -> new 0x{new_byte:02x})")
    recv_hdr_payload = bytes(corrupted[:-4])
    recv_crc = struct.unpack('!I', bytes(corrupted[-4:]))[0]
    recomputed2 = binascii.crc32(recv_hdr_payload) & 0xffffffff
    print(f"After corruption: received_crc=0x{recv_crc:08x}, recomputed=0x{recomputed2:08x}")
    if recv_crc == recomputed2:
        print("CRC OK: No error detected (unexpected).")
    else:
        print("CRC MISMATCH: Error detected (as expected).")
    print('\nDemo complete.')
if __name__ == '__main__':
    main()
