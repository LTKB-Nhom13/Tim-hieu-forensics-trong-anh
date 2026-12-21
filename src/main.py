
import secrets
import struct
import argparse

from PIL import Image
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def derive_key(password, salt):
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=200000
    )
    return kdf.derive(password.encode())


def encrypt_message(message, password):
    salt = secrets.token_bytes(16)
    nonce = secrets.token_bytes(12)
    key = derive_key(password, salt)

    aes = AESGCM(key)
    ciphertext = aes.encrypt(nonce, message.encode("utf-8"), None)

    return b"STEG" + salt + nonce + ciphertext


def decrypt_message(data, password):
    if not data.startswith(b"STEG"):
        raise ValueError("Khong tim thay du lieu!")

    salt = data[4:20]
    nonce = data[20:32]
    ciphertext = data[32:]

    key = derive_key(password, salt)
    aes = AESGCM(key)

    plaintext = aes.decrypt(nonce, ciphertext, None)
    return plaintext.decode("utf-8")


def bytes_to_bits(data):
    bits = []
    for byte in data:
        for i in range(7, -1, -1):
            bits.append((byte >> i) & 1)
    return bits


def bits_to_bytes(bits):
    result = bytearray()

    for i in range(0, len(bits), 8):
        byte = 0
        for bit in bits[i:i+8]:
            byte = (byte << 1) | bit
        result.append(byte)

    return bytes(result)


def hide_data(image_path, output_path, message, password):
    encrypted = encrypt_message(message, password)
    payload = struct.pack(">I", len(encrypted)) + encrypted
    bits = bytes_to_bits(payload)

    image = Image.open(image_path).convert("RGB")
    pixels = bytearray(image.tobytes())

    if len(bits) > len(pixels):
        raise ValueError("Anh khong du dung luong!")

    for i, bit in enumerate(bits):
        pixels[i] = (pixels[i] & 254) | bit

    result = Image.frombytes(
        "RGB", image.size, bytes(pixels)
    )
    result.save(output_path, format="PNG")

    print("Da giau tin thanh cong!")
    print("Anh dau ra:", output_path)


def extract_data(image_path, password):
    image = Image.open(image_path).convert("RGB")
    pixels = image.tobytes()

    header_bits = [pixels[i] & 1 for i in range(32)]
    length = struct.unpack(">I", bits_to_bytes(header_bits))[0]

    if length <= 0 or 32 + length * 8 > len(pixels):
        raise ValueError("Du lieu trong anh khong hop le!")

    data_bits = [
        pixels[i] & 1
        for i in range(32, 32 + length * 8)
    ]

    encrypted = bits_to_bytes(data_bits)
    message = decrypt_message(encrypted, password)

    print("Trich xuat thanh cong!")
    print("Thong diep:", message)


def main():
    parser = argparse.ArgumentParser(
        description="Chuong trinh giau tin AES + LSB"
    )

    parser.add_argument(
        "mode",
        choices=["hide", "extract"]
    )
    parser.add_argument("--image", default="ảnh gốc.png")
    parser.add_argument("--password", required=True)
    parser.add_argument("--message")
    parser.add_argument("--output", default="ảnh nhúng.png")

    args = parser.parse_args()

    if args.mode == "hide":
        if args.message is None:
            parser.error("Che do hide can --message")

        hide_data(
            args.image,
            args.output,
            args.message,
            args.password
        )
    else:
        extract_data(args.image, args.password)


if __name__ == "__main__":
    main()
