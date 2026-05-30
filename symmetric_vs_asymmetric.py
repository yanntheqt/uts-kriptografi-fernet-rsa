import time
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

plaintext = b"Ini adalah contoh data untuk pengujian kriptografi."

print("=" * 60)
print("PERBANDINGAN KRIPTOGRAFI SIMETRIS DAN ASIMETRIS")
print("=" * 60)

print("\n[1] FERNET (SIMETRIS)")

fernet_key = Fernet.generate_key()
fernet = Fernet(fernet_key)

start = time.perf_counter()
fernet_ciphertext = fernet.encrypt(plaintext)
fernet_time = time.perf_counter() - start

print("Plaintext:")
print(plaintext.decode())

print("\nCiphertext:")
print(fernet_ciphertext.decode())

print("\nWaktu Enkripsi:")
print(f"{fernet_time:.8f} detik")

print("Ukuran Ciphertext:")
print(len(fernet_ciphertext), "byte")


print("\n" + "=" * 60)
print("[2] RSA (ASIMETRIS)")
print("=" * 60)

private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

public_key = private_key.public_key()

start = time.perf_counter()

rsa_ciphertext = public_key.encrypt(
    plaintext,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

rsa_time = time.perf_counter() - start

print("Plaintext:")
print(plaintext.decode())

print("\nCiphertext:")
print(rsa_ciphertext.hex()[:200] + "...")

print("\nWaktu Enkripsi:")
print(f"{rsa_time:.8f} detik")

print("Ukuran Ciphertext:")
print(len(rsa_ciphertext), "byte")


print("\n" + "=" * 60)
print("TABEL PERBANDINGAN")
print("=" * 60)

print(f"{'Aspek':<25}{'Fernet':<20}{'RSA'}")
print("-" * 60)

print(f"{'Jenis':<25}{'Simetris':<20}{'Asimetris'}")

print(
    f"{'Waktu Enkripsi':<25}"
    + f"{fernet_time:.8f}s".ljust(20)
    + f"{rsa_time:.8f}s"
)

print(
    f"{'Ukuran Ciphertext':<25}"
    f"{str(len(fernet_ciphertext)) + ' byte':<20}"
    f"{str(len(rsa_ciphertext)) + ' byte'}"
)

print(
    f"{'Keamanan Dasar':<25}"
    f"{'Tinggi':<20}"
    f"{'Sangat Tinggi'}"
)