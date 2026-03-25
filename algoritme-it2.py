import math
import random
import time

# Styringsvariabel til while-løkken — holder programmet kørende
g = True

# Tjekker om et tal er et primtal — tjekker kun op til kvadratroden af n
def er_primtal(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# Finder et tilfældigt primtal mellem 1000 og 9999
def find_primtal():
    tal = random.randint(1000, 9999)
    while er_primtal(tal) == False:
        tal = random.randint(1000, 9999)
    return tal

# Hovedløkke — kører så længe brugeren vil kryptere
while g == True:

    # Vælger to tilfældige primtal
    p = find_primtal()
    q = find_primtal()

    # Sikrer at p og q ikke er det samme primtal
    while p == q:
        q = find_primtal()

    # Beregner modulus n og Eulers phi-funktion
    n = p * q
    phi = (p - 1) * (q - 1)

    # Finder den offentlige eksponent e
    e = 2
    while math.gcd(e, phi) != 1:
        e = e + 1

    # Finder den private eksponent d
    d = 2
    while (e * d) % phi != 1:
        d = d + 1

    print("p =", p)
    print("q =", q)
    print("n =", n)
    print("e =", e)
    print("d =", d)

    besked = input("Skriv en besked: ")

    # Krypterer hvert bogstav
    start_krypt = time.perf_counter()
    krypteret = []
    for bogstav in besked:
        m = ord(bogstav)
        c = pow(m, e, n)
        krypteret.append(c)
    slut_krypt = time.perf_counter()

    print("Krypteret:", krypteret)
    print(f"Krypteringstid: {(slut_krypt - start_krypt) * 1000:.6f} ms")

    # Dekrypterer hvert tal
    start_dekrypt = time.perf_counter()
    dekrypteret = ""
    for c in krypteret:
        m = pow(c, d, n)
        dekrypteret = dekrypteret + chr(m)
    slut_dekrypt = time.perf_counter()

    print("Dekrypteret:", dekrypteret)
    print(f"Dekrypteringstid: {(slut_dekrypt - start_dekrypt) * 1000:.6f} ms")

    mere_kryptering = input("Skal der krypteres mere? (j/n): ")

    if mere_kryptering == "j":
        g = True
    else:
        g = False