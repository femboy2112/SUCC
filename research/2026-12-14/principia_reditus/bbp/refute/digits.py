import mpmath, hashlib, sys
N=33200
mpmath.mp.prec = 4*N+200
a = mpmath.pi/16
# hex digits
x = a
s = mpmath.nstr  # unused
v = int(mpmath.floor(a * mpmath.mpf(16)**N))
h = format(v,'x').rjust(N,'0')
f=open('research/2026-12-14/principia_reditus/bbp/alpha_hex_digits.txt').read().strip()
print(len(f), f[:20])
n=len(f)
print("match first", n, h[:n]==f)
print("sha of probe digits", hashlib.sha256(f.encode()).hexdigest())
open('mp_digits.txt','w').write(h)
