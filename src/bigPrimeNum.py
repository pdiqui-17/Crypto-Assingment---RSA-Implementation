from .math_utils import *

def findBigPrimeNum(n):
    while True:
        bigPrime = random_odd(n)
        if miller_rabin(bigPrime):
            return bigPrime