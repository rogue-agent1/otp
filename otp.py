#!/usr/bin/env python3
"""One-time pad encryption."""
import sys, os
def encrypt(msg): key=os.urandom(len(msg)); ct=bytes(a^b for a,b in zip(msg,key)); return ct,key
def decrypt(ct,key): return bytes(a^b for a,b in zip(ct,key))
msg=(sys.argv[1] if len(sys.argv)>1 else "Hello OTP!").encode()
ct,key=encrypt(msg); pt=decrypt(ct,key)
print(f"Message:    {msg.decode()}")
print(f"Key:        {key.hex()}")
print(f"Ciphertext: {ct.hex()}")
print(f"Decrypted:  {pt.decode()}")
print(f"{'✓ Perfect secrecy' if pt==msg else '✗ Error'}")
