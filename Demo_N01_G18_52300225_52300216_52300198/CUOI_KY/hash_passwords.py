import hashlib
from argon2 import PasswordHasher
from argon2.low_level import Type

# Argon2id
ph = PasswordHasher(type=Type.ID)

print("=== HASH FROM FILE ===\n")

with open("passwords.txt", "r") as f, open("md5.txt", "w") as md5_out, open(
    "sha256.txt", "w"
) as sha_out, open("argon2.txt", "w") as argon_out:

    for line in f:
        pwd = line.strip()

        if not pwd:
            continue

        # Hash
        md5_hash = hashlib.md5(pwd.encode()).hexdigest()
        sha256_hash = hashlib.sha256(pwd.encode()).hexdigest()
        argon2_hash = ph.hash(pwd)

        # Ghi từng file riêng
        md5_out.write(md5_hash + "\n")
        sha_out.write(sha256_hash + "\n")
        argon_out.write(argon2_hash + "\n")

print("Done! Created md5.txt, sha256.txt, argon2.txt")
