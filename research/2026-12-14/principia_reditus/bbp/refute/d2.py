import mpmath as m
m.mp.dps=30
# J(w) for w = cell-smeared signed measure +1@cell0 -1@cell1 -1@cell16 +1@cell17, cell width 1/256
def term(h):
    t=m.mpf(h)/256
    S = 1 - m.expjpi(-2*t) - m.expjpi(-2*16*t) + m.expjpi(-2*17*t)
    sinc = (1-m.expjpi(-2*t))/(2j*m.pi*t)
    return abs(S*sinc)**2/(2*m.pi**2*h**2)
tot = 2*m.nsum(term,[1,m.inf])
print(tot, tot*96)
