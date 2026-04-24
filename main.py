import sys
import os
from src.rsa import generate_key_pair, encrypt, decrypt
from src.encoding import message_to_int, int_to_message

DEFAULT_MESSAGE_FILES = ("test_messages.txt", "testcae_1.txt")


def configure_stdio() -> None:
    """Use UTF-8 for console I/O when supported by the runtime."""
    for stream_name in ("stdout", "stderr"):
        stream = getattr(sys, stream_name, None)
        if stream is not None and hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")


def load_messages_from_file(filepath: str) -> list[str]:
    """
    Đọc file txt, mỗi dòng là một message để test.
    Bỏ qua dòng trống và dòng bắt đầu bằng # (comment).
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Không tìm thấy file: {filepath}")

    messages = []
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if line.strip() == "" or line.strip().startswith("#"):
                continue
            messages.append(line)

    if not messages:
        raise ValueError("File không có message nào hợp lệ.")

    return messages


def test_rsa_with_message(message: str, public_key: tuple, private_key: tuple) -> bool:
    """
    Chạy encrypt → decrypt cho một message.
    Trả về True nếu thành công, False nếu lỗi.
    """
    try:
        m_int = message_to_int(message)
        _, n = public_key

        if m_int >= n:
            print(f"  [!] SKIP — Message quá dài (vượt quá n). Hãy dùng key lớn hơn.")
            return False

        ciphertext = encrypt(m_int, public_key)
        decrypted_int = decrypt(ciphertext, private_key)
        decrypted_msg = int_to_message(decrypted_int)

        success = decrypted_msg == message
        status = "OK" if success else "FAIL"
        print(f"  [{status}] \"{message}\"")
        if not success:
            print(f"       Giải mã ra: \"{decrypted_msg}\"")
        return success

    except Exception as ex:
        print(f"  [ERR] \"{message}\" — {ex}")
        return False


def main():
    configure_stdio()

    # --- Đọc đường dẫn file từ argument hoặc dùng default ---
    if len(sys.argv) >= 2:
        filepath = sys.argv[1]
    else:
        filepath = next(
            (candidate for candidate in DEFAULT_MESSAGE_FILES if os.path.exists(candidate)),
            DEFAULT_MESSAGE_FILES[0],
        )

    print(f"[*] Đọc messages từ: {filepath}")
    try:
        messages = load_messages_from_file(filepath)
    except (FileNotFoundError, ValueError) as e:
        print(f"[!] Lỗi: {e}")
        sys.exit(1)

    print(f"[*] Tìm thấy {len(messages)} message(s) để test.\n")

    # --- Sinh cặp khóa (512 bits/số → n là ~1024 bits) ---
    print("[*] Đang sinh cặp khóa RSA (512-bit primes)...")
    public_key, private_key = generate_key_pair(bit_length=512)
    e, n = public_key
    d, _ = private_key

    print(f"[+] e = {e}")
    print(f"[+] n = {n}")
    print(f"[+] d = {d}\n")

    # --- Chạy test từng message ---
    print("=" * 55)
    print("KẾT QUẢ TEST")
    print("=" * 55)

    passed = 0
    for msg in messages:
        if test_rsa_with_message(msg, public_key, private_key):
            passed += 1

    # --- Tổng kết ---
    total = len(messages)
    print("=" * 55)
    print(f"Tổng kết: {passed}/{total} passed")
    if passed == total:
        print("Tất cả test PASSED!")
    else:
        print(f"{total - passed} test FAILED.")


if __name__ == "__main__":
    main()
