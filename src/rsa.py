from .bigPrimeNum import *
from .math_utils import *
def generate_key_pair(bit_length = 512):
    print(f"[*] Đang sinh số nguyên tố thứ nhất ({bit_length} bits)...")
    firstPrime = findBigPrimeNum(bit_length)
    print(f"[*] Đang sinh số nguyên tố thứ hai ({bit_length} bits)...")
    secondPrime = findBigPrimeNum(bit_length)
    while firstPrime == secondPrime:
        secondPrime = findBigPrimeNum(bit_length)
    
    n = firstPrime*secondPrime
    phi_n = (firstPrime-1)*(secondPrime-1)
    given_e = 65537
    if self_build_gcd(given_e,phi_n) != 1:
        given_e = 3
        while self_build_gcd(given_e, phi_n) != 1:
            given_e += 2
    d = mod_inverse(given_e,phi_n)
    return (given_e,n) , (d,n)


def encrypt(message: int, public_key: tuple) -> int:
   
    e, n = public_key
    if message >= n:
        raise ValueError("Message phải nhỏ hơn n")
    return mod_pow(message, e, n)


def decrypt(ciphertext: int, private_key: tuple) -> int:
    d, n = private_key
    return mod_pow(ciphertext, d, n)
