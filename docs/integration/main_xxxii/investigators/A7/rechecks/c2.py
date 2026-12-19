def odd_return(x):
    x = 3*x + 1
    while x % 2 == 0:
        x //= 2
    return x
first = {}; hits = set(); checked = 0
for n in range(1, 100000, 2):
    if n % 3 == 0:
        h, q = 0, n
        while q % 3 == 0: h, q = h+1, q//3
        r, y = 0, n
        while y % 4 == 3:
            r, y = r+1, odd_return(y)
            lower = r + h + 5 + (h >= 3)
            assert lower <= 36
            s, z = first.get(y, (37, None))
            assert s >= lower
            if s == lower: hits.add((n, z, r, s, h))
            checked += 1
    x = n
    for s in range(37):
        if first.get(x, (37, None))[0] > s: first[x] = (s, n)
        x = odd_return(x)
assert {(1731, 1215, 1, 7, 1), (6219, 5823, 1, 8, 2),(75195, 62591, 1, 10, 3)} <= hits
print(checked, len(hits))
# DG-101 progression
for j in range(20):
    n=1731+8748*j; z=1215+6144*j
    y=odd_return(n); w=z
    for _ in range(7): w=odd_return(w)
    assert y==w
print("prog ok")
