"""Integer checks for the fugacity construction. Python 3.6+."""
from collections import defaultdict


def check(test):
    if not test:
        raise ValueError("certificate failure")


def multiply(a, b):
    out = defaultdict(int)
    for j, c in a.items():
        for k, d in b.items():
            out[j+k] += c*d
    return dict(out)


def trim(p):
    return {k: v for k, v in p.items() if v}


def remainder(p, g):
    p = trim(p)
    m = max(g)
    check(g[m] == 1)
    while p and max(p) >= m:
        j = max(p)
        c = p[j]
        for k, v in g.items():
            i = j-m+k
            p[i] = p.get(i, 0)-c*v
        p = trim(p)
    return p


def main():
    check(300**2 * 5**100 < 6**100)
    check(5**99 > 3**100)
    check(4*100*4**100 < 5**100 and 4*101 < 5*100)
    # Use t = z + z^-1 = 2x to work only with integers.
    N = 800
    roots = (2,)*4+(0,)*2+(-2,)*2
    g = {0: 1}
    for t in roots:
        g = multiply(g, {0: -t, 1: 1})
    check(max(g) == N//100)
    a, b = {0: 2}, {1: 1}
    base = {0: 1}
    for i in range(1, N+1):
        base = multiply(base, {-1: 1, 0: 5, 1: 1})
        if i == N:
            break
        u = multiply(b, {1: 1})
        for j, c in a.items():
            u[j] = u.get(j, 0)-c
        a, b = b, trim(u)
    p = remainder(b, g)
    d = dict(b)
    for j, c in p.items():
        d[j] = d.get(j, 0)-c
    check(not remainder(d, g))
    # Convert the remainder to Laurent coefficients.
    q = {}
    for j in reversed(range(len(roots))):
        q = multiply(q, {-1: 1, 1: 1})
        q[0] = q.get(0, 0)+p.get(j, 0)
    norm = sum(map(abs, q.values()))
    check(norm*5**N <= 2*N*6**N)
    check((2+norm)*2**N < 3**N)
    z = dict(base)
    for j in range(-N, N+1):
        z[j] += 2**N*(int(abs(j) == N)-q.get(j, 0))
    check(all(z[j] == z[-j] > 0 for j in range(-N, N+1)))
    check(sum(z.values()) == sum(base.values()) == 7**N)
    check(z[N] == 1+2**N)
    print("N =", N, "interpolation multiplicity =", len(roots))
    print("Laurent norm of twice the interpolant =", norm)
    print("PASS")


if __name__ == "__main__":
    main()
