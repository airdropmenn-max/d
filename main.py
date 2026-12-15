from os import environ, listdir, makedirs
from math import gcd, isqrt, prod
S = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31)
P = prod(S)
B = S + (37,)

def prime(n):
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in B:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True

def rho(n):
    c = 1
    while True:
        y, r, q, g = c + 1, 1, 1, 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1

def fac(n, m, d):
    if n == 1:
        return
    r = isqrt(n)
    if r * r == n:
        fac(r, m * 2, d)
    elif n < 1369 or prime(n):
        d[n] = d.get(n, 0) + m
    else:
        g = rho(n)
        fac(g, m, d)
        fac(n // g, m, d)

def sigma(n):
    d = {}
    g = gcd(n, P)
    if g > 1:
        for p in S:
            if g % p == 0:
                e = 0
                while n % p == 0:
                    n //= p
                    e += 1
                d[p] = e
                if n == 1:
                    break
    if n > 1:
        fac(n, 1, d)
    return prod((p ** (e + 1) - 1) // (p - 1) for p, e in d.items())

i = environ.get("MAKEFUN_INPUT_DIR", "/input")
o = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
f = [x for x in listdir(i) if x.endswith(".in")][0]
a = list(map(int, open(i + "/" + f, "rb").read().split()))
cache, out = {}, []
for n in a[1:1 + a[0]]:
    if n not in cache:
        cache[n] = sigma(n)
    out.append(str(cache[n]))
makedirs(o, exist_ok=True)
open(o + "/" + f[:-3] + ".out", "w").write("\n".join(out) + "\n")
