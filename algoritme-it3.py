import math
import random
import time
from Crypto.Cipher import AES

g = True

def er_primtal(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):  # tjekker kun op til kvadratroden
        if n % i == 0:
            return False
    return True

def find_primtal():
    tal = random.randint(1000, 9999)
    while er_primtal(tal) == False:
        tal = random.randint(1000, 9999)
    return tal

def rsa_krypter(m, e, n):
    return pow(m, e, n)  # m^e mod n

def rsa_dekrypter(c, d, n):
    return pow(c, d, n)  # c^d mod n

def koer_rsa(besked, e, d, n):
    start_krypt = time.perf_counter()
    krypteret = []

    for bogstav in besked:
        m = ord(bogstav)   # bogstav -> tal
        c = rsa_krypter(m, e, n)
        krypteret.append(c)

    slut_krypt = time.perf_counter()

    start_dekrypt = time.perf_counter()
    dekrypteret = ""

    for c in krypteret:
        m = rsa_dekrypter(c, d, n)
        dekrypteret += chr(m)   # tal -> bogstav igen

    slut_dekrypt = time.perf_counter()

    krypt_tid = (slut_krypt - start_krypt) * 1000
    dekrypt_tid = (slut_dekrypt - start_dekrypt) * 1000
    return krypt_tid, dekrypt_tid

def koer_tls(besked, e, d, n):
    aes_seed = random.randint(1000, 9999)

    start_krypt = time.perf_counter()
    krypteret_noegle = rsa_krypter(aes_seed, e, n)  # RSA bruges kun på nøgle

    aes_noegle = (aes_seed * 1000000000000).to_bytes(16, byteorder="big")
    cipher = AES.new(aes_noegle, AES.MODE_EAX)
    krypteret_besked, tag = cipher.encrypt_and_digest(besked.encode())
    nonce = cipher.nonce
    slut_krypt = time.perf_counter()

    start_dekrypt = time.perf_counter()
    dekrypteret_seed = rsa_dekrypter(krypteret_noegle, d, n)
    dekrypteret_noegle = (dekrypteret_seed * 1000000000000).to_bytes(16, byteorder="big")

    cipher2 = AES.new(dekrypteret_noegle, AES.MODE_EAX, nonce=nonce)
    dekrypteret_besked = cipher2.decrypt(krypteret_besked).decode()
    slut_dekrypt = time.perf_counter()

    krypt_tid = (slut_krypt - start_krypt) * 1000
    dekrypt_tid = (slut_dekrypt - start_dekrypt) * 1000
    return krypt_tid, dekrypt_tid

while g == True:
    p = find_primtal()
    q = find_primtal()

    while p == q:
        q = find_primtal()  # de må ikke være ens

    n = p * q
    phi = (p - 1) * (q - 1)

    e = 2
    while math.gcd(e, phi) != 1:
        e += 1   # finder en e som passer

    d = 2
    while (e * d) % phi != 1:
        d += 1   # finder inversen til e modulo phi

    print("p =", p)
    print("q =", q)
    print("n =", n)
    print("e =", e)
    print("d =", d)

    print("\nVælg krypteringsmetode:")
    print("1 - RSA")
    print("2 - TLS (RSA + AES)")
    print("3 - Benchmark")
    valg = input("Dit valg: ")

    if valg == "1":
        besked = input("Skriv en besked: ")

        start_krypt = time.perf_counter()
        krypteret = []

        for bogstav in besked:
            m = ord(bogstav)
            c = rsa_krypter(m, e, n)
            krypteret.append(c)

        slut_krypt = time.perf_counter()

        print("Krypteret:", krypteret)
        print(f"Krypteringstid: {(slut_krypt - start_krypt) * 1000:.6f} ms")

        start_dekrypt = time.perf_counter()
        dekrypteret = ""

        for c in krypteret:
            m = rsa_dekrypter(c, d, n)
            dekrypteret += chr(m)

        slut_dekrypt = time.perf_counter()

        print("Dekrypteret:", dekrypteret)
        print(f"Dekrypteringstid: {(slut_dekrypt - start_dekrypt) * 1000:.6f} ms")

    elif valg == "2":
        besked = input("Skriv en besked: ")

        aes_seed = random.randint(1000, 9999)

        start_krypt = time.perf_counter()
        krypteret_noegle = rsa_krypter(aes_seed, e, n)
        aes_noegle = (aes_seed * 1000000000000).to_bytes(16, byteorder="big")

        cipher = AES.new(aes_noegle, AES.MODE_EAX)
        krypteret_besked, tag = cipher.encrypt_and_digest(besked.encode())
        nonce = cipher.nonce
        slut_krypt = time.perf_counter()

        print("Krypteret AES-nøgle:", krypteret_noegle)
        print("Krypteret besked:", krypteret_besked.hex())
        print(f"Krypteringstid: {(slut_krypt - start_krypt) * 1000:.6f} ms")

        start_dekrypt = time.perf_counter()
        dekrypteret_seed = rsa_dekrypter(krypteret_noegle, d, n)
        dekrypteret_noegle = (dekrypteret_seed * 1000000000000).to_bytes(16, byteorder="big")

        cipher2 = AES.new(dekrypteret_noegle, AES.MODE_EAX, nonce=nonce)
        dekrypteret_besked = cipher2.decrypt(krypteret_besked).decode()
        slut_dekrypt = time.perf_counter()

        print("Dekrypteret:", dekrypteret_besked)
        print(f"Dekrypteringstid: {(slut_dekrypt - start_dekrypt) * 1000:.6f} ms")

    elif valg == "3":
        besked = input("Skriv en besked til benchmark: ")
        antal = int(input("Antal kørsler: "))

        rsa_krypt_tider = []
        rsa_dekrypt_tider = []

        for i in range(antal):
            krypt_tid, dekrypt_tid = koer_rsa(besked, e, d, n)
            rsa_krypt_tider.append(krypt_tid)
            rsa_dekrypt_tider.append(dekrypt_tid)

        tls_krypt_tider = []
        tls_dekrypt_tider = []

        for i in range(antal):
            krypt_tid, dekrypt_tid = koer_tls(besked, e, d, n)
            tls_krypt_tider.append(krypt_tid)
            tls_dekrypt_tider.append(dekrypt_tid)

        rsa_krypt_snit = sum(rsa_krypt_tider) / antal
        rsa_dekrypt_snit = sum(rsa_dekrypt_tider) / antal
        tls_krypt_snit = sum(tls_krypt_tider) / antal
        tls_dekrypt_snit = sum(tls_dekrypt_tider) / antal

        rsa_total = rsa_krypt_snit + rsa_dekrypt_snit
        tls_total = tls_krypt_snit + tls_dekrypt_snit

        print("\nRSA:")
        print(f"Kryptering gennemsnit: {rsa_krypt_snit:.6f} ms")
        print(f"Dekryptering gennemsnit: {rsa_dekrypt_snit:.6f} ms")
        print(f"Total: {rsa_total:.6f} ms")

        print("\nTLS:")
        print(f"Kryptering gennemsnit: {tls_krypt_snit:.6f} ms")
        print(f"Dekryptering gennemsnit: {tls_dekrypt_snit:.6f} ms")
        print(f"Total: {tls_total:.6f} ms")

        print(f"\nForskel: {abs(rsa_total - tls_total):.6f} ms")
        if rsa_total < tls_total:
            print("RSA var hurtigst")
        else:
            print("TLS var hurtigst")

    else:
        print("Ugyldigt valg")

    mere_kryptering = input("\nSkal der krypteres mere? (j/n): ")

    if mere_kryptering == "j":
        g = True
    else:
        g = False