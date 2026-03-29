#!/usr/bin/env python3
"""otp - One-time pad and Vernam cipher."""
import sys, os, hashlib

def generate_key(length):
    return os.urandom(length)

def xor_bytes(data, key):
    return bytes(a ^ b for a, b in zip(data, key))

def otp_encrypt(plaintext, key=None):
    if isinstance(plaintext, str):
        plaintext = plaintext.encode()
    if key is None:
        key = generate_key(len(plaintext))
    if len(key) < len(plaintext):
        raise ValueError("Key must be at least as long as plaintext")
    ciphertext = xor_bytes(plaintext, key)
    return ciphertext, key

def otp_decrypt(ciphertext, key):
    plaintext = xor_bytes(ciphertext, key)
    return plaintext

def stream_cipher(data, seed, rounds=256):
    key_stream = bytearray()
    state = hashlib.sha256(seed.encode() if isinstance(seed, str) else seed).digest()
    while len(key_stream) < len(data):
        state = hashlib.sha256(state).digest()
        key_stream.extend(state)
    return xor_bytes(data, bytes(key_stream[:len(data)]))

def test():
    msg = b"Hello, OTP!"
    ct, key = otp_encrypt(msg)
    assert ct != msg
    assert len(ct) == len(msg)
    pt = otp_decrypt(ct, key)
    assert pt == msg
    ct2, key2 = otp_encrypt(msg)
    assert key != key2
    assert ct != ct2
    pt2 = otp_decrypt(ct2, key2)
    assert pt2 == msg
    data = b"Stream cipher test"
    encrypted = stream_cipher(data, "myseed")
    assert encrypted != data
    decrypted = stream_cipher(encrypted, "myseed")
    assert decrypted == data
    wrong = stream_cipher(encrypted, "wrongseed")
    assert wrong != data
    try:
        otp_encrypt(b"long message", b"short")
        assert False
    except ValueError:
        pass
    print("All tests passed!")

if __name__ == "__main__":
    test() if "--test" in sys.argv else print("otp: One-time pad. Use --test")
