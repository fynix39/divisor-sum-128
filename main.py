import os
import sys
from math import gcd, isqrt

SMALL = [p for p in range(2, 100) if all(p % d for d in range(2, p))]
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    if n < 2 or n % 2 == 0:
        return n == 2
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y = 2
        r = 1
        g = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                q = 1
                for i in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q *= x - y
                    if i & 3 == 3:
                        q %= n
                g = gcd(q, n)
                k += 128
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def sigma(n):
    counts = {}
    m = n
    for p in SMALL:
        if p * p > m:
            break
        while m % p == 0:
            counts[p] = counts.get(p, 0) + 1
            m //= p
        if m == 1:
            break
    stack = [m] if m > 1 else []
    while stack:
        x = stack.pop()
        if is_prime(x):
            counts[x] = counts.get(x, 0) + 1
            continue
        r = isqrt(x)
        if r * r == x:
            stack.append(r)
            stack.append(r)
            continue
        d = rho(x)
        stack.append(d)
        stack.append(x // d)
    total = 1
    for p, e in counts.items():
        total *= (p ** (e + 1) - 1) // (p - 1)
    return total


def main():
    idir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    odir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = os.listdir(idir)
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(os.path.join(idir, name), "rb") as f:
            data = f.read()
    else:
        name = None
        data = sys.stdin.buffer.read()
    nums = list(map(int, data.split()))
    cache = {}
    out = []
    for x in nums[1:1 + nums[0]]:
        if x not in cache:
            cache[x] = sigma(x)
        out.append(str(cache[x]))
    text = "\n".join(out) + "\n"
    if name is None:
        sys.stdout.write(text)
    else:
        os.makedirs(odir, exist_ok=True)
        oname = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
        with open(os.path.join(odir, oname), "w") as f:
            f.write(text)


if __name__ == "__main__":
    main()
