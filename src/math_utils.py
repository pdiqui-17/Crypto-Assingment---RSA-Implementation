import secrets


def random_odd(n_bits):
    x = secrets.randbits(n_bits)
    x |= 1
    x |= (1 << (n_bits - 1))
    return x

def find_odd_part(num):
    s = 0
    while num % 2 == 0:
        num //= 2
        s += 1
    return num, s

def miller_rabin(n, k=15):
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False

    d, s = find_odd_part(n - 1)

    for _ in range(k):
        a = secrets.randbelow(n - 3) + 2
        x = pow(a, d, n)

        if x == 1 or x == n - 1:
            continue

        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False  # composite

    return True  # probably prime

#Used for calculate GCD without using built in gcd function
def self_build_gcd(a,b):
    while b!= 0:
        a,b = b, a%b
    return a 


#Extended Euclid: Used for calculate modular inverse
def extended_Euclid(a,b):

    if b == 0: #base case
        return a,1,0
    g,x,y = extended_Euclid(b,a%b)
    return g,y,x - (a//b)*y
#Modular Inverse: Base on Extend Euclid 
def mod_inverse(e, phi):
    g,x,_ = extended_Euclid(e,phi)
    if g != 1:
        raise ValueError("Modular inverse không tồn tại (e và phi không coprime)")
    return x%phi

"""
Square and Mutiply: Thay vì việc tính a ^k bằng cách nhân a*a...*a k lần tốn độ phức tạp thời gian O(k)
Sẽ rất nghiêm trọng nếu k là số lớn,
Ta chuyển k về số nhị phân --> khi này việc tính số mũ sẽ nhanh hơn nhiều vì
với một số k thì chỉ có log(k) bit
"""
def mod_pow(base, exp, mod):
    result = 1
    base = base % mod
    while exp > 0:
        if exp % 2 == 1:
            result = (result * base) % mod
        base = (base * base) % mod
        exp >>= 1
    return result
