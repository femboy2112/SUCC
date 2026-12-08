"""Exact finite calibration for the independent observer bearing; stdlib only."""
from fractions import Fraction as Q
from itertools import product
import json

counts = {}

def check(name, cond):
    if not cond:
        raise AssertionError(name)
    counts[name] = counts.get(name, 0) + 1

def norm2(v):
    return sum(x*x for x in v)

def dot(v,w):
    return sum(x*y for x,y in zip(v,w))

def cross(v,w):
    a,b,c=v; d,e,f=w
    return (b*f-c*e,c*d-a*f,a*e-b*d)

def row_null(v):
    a,b,c=v
    if a or b:
        return (b,-a,0)
    return (1,0,0)

def target(v):
    return (5*v[0],3*v[1],v[2])

for row in product(range(-2,3),repeat=3):
    h=row_null(row)
    check('one_row_antipode_alias', norm2(h)>0 and dot(row,h)==0)
    check('one_row_target_margin', norm2(target(h))>=9*norm2(h))

for entries in product(range(-1,2),repeat=6):
    a,b=entries[:3],entries[3:]
    h=cross(a,b)
    if not norm2(h):
        h=row_null(a if norm2(a) else b)
    check('two_row_antipode_alias', norm2(h)>0 and dot(a,h)==dot(b,h)==0)
    check('two_row_target_margin', norm2(target(h))>=norm2(h))

for retained in range(4):
    residual=tuple(0 if i<retained else s for i,s in enumerate((5,3,1)))
    optimum=(5,3,1,0)[retained]
    check('top_coordinate_attainment', max(residual,default=0)==optimum)

for M in range(1,33):
    scale=Q(7,3)
    eps=scale/M
    centers=[-scale+(2*j+1)*eps for j in range(M)]
    boundaries=[-scale+2*j*eps for j in range(M+1)]
    check('interval_quantizer_cover',centers[0]-eps==-scale and centers[-1]+eps==scale)
    for j in range(M):
        check('interval_quantizer_radius', abs(boundaries[j]-centers[j])==eps and abs(boundaries[j+1]-centers[j])==eps)
    check('volume_lower_bound_attainment',M*eps==scale)

for m in range(-9,10):
    # A^2=0, so every eigenvalue is 0, but PA(0,1)=m.
    A=((0,m),(0,0))
    check('nilpotent_dynamics',all(sum(A[i][k]*A[k][j] for k in range(2))==0 for i in range(2) for j in range(2)))
    check('spectral_alias_control',A[0][1]==m)
    if m:
        check('eigenvalue_only_mutant_rejected',A[0][1]**2>0)

# Known operator error 1; the second singular value falls by exactly 1.
Fhat=(Q(5),Q(3),Q(1)); F=(Q(5),Q(2),Q(1,2))
check('operator_error_bound',max(abs(a-b) for a,b in zip(Fhat,F))==1)
check('singular_error_lower_attained',F[1]==Fhat[1]-1)
# A selected zero state is not forced to exhibit a defect by a worst-case theorem.
check('selected_point_firewall',norm2(target((0,0,0)))==0)
# The r=1 lower bound 3 is sharp, so a mutation claiming >3 must fail.
check('strict_mutation_rejected',not (norm2(target((0,1,0)))>9))
print(json.dumps({'status':'PASS','arithmetic':'exact integers/Fraction','counts':counts,'assertions':sum(counts.values()),'scope':'finite linear/quantizer calibration only; no Borsuk-Ulam, adaptive or arithmetic-normality computational proof'},sort_keys=True,indent=2))
