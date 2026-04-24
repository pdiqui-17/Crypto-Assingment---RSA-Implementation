# src/encoding.py

def message_to_int(message: str) -> int:
    """Chuyển chuỗi thành số nguyên (dùng encoding UTF-8)."""
    if message == "":
        return 0
    return int(message.encode("utf-8").hex(), 16)


def int_to_message(number: int) -> str:
    """Chuyển số nguyên về lại chuỗi."""
    if number == 0:
        return ""
    hex_str = hex(number)[2:]
    if len(hex_str) % 2 != 0:
        hex_str = "0" + hex_str
    return bytes.fromhex(hex_str).decode("utf-8")
