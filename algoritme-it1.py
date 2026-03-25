import math

# Hardkodede primtal
p = 13
q = 19

# Beregner modulus og phi
n = p * q
phi = (p - 1) * (q - 1)

# Hardkodet offentlig eksponent
e = 5

# Finder d — det multiplikative invers til e modulo phi
d = 2
while (e * d) % phi != 1:
    d = d + 1

# Udskriver nøglerne
print("n =", n)
print("e =", e)
print("d =", d)

# Modtager klartekst fra brugeren
bogstav = input("Skriv et bogstav: ")
m = ord(bogstav)
print("ASCII-værdi:", m)

# Krypterer med den offentlige nøgle
c = pow(m, e, n)
print("Krypteret:", c)

# Dekrypterer med den private nøgle
m_tilbage = pow(c, d, n)
print("Dekrypteret:", chr(m_tilbage))