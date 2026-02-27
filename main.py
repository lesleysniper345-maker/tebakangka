import random

print("=== Game Tebak Angka ===")
print("Saya telah memilih angka antara 1 sampai 10.")
print("Coba tebak!")

# Komputer memilih angka acak
angka_rahasia = random.randint(1, 10)

# User menebak
tebakan = int(input("Masukkan tebakan kamu: "))

# Cek hasil
if tebakan == angka_rahasia:
    print("Selamat! Tebakan kamu benar 🎉")
else:
    print("Maaf, tebakan kamu salah.")
    print("Angka yang benar adalah:", angka_rahasia)
