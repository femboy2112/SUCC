from fractions import Fraction as F
import math, itertools, random
# GRAT-14
print('ord3 mod17', [k for k in range(1,17) if pow(3,k,17)==1][0], pow(3,8,17), 16*16*14, math.ceil(math.log2(16*16*14)))
# all spectral coeffs nonzero for family
z=3; bad=0
for c in range(1,17):
  for a in range(17):
    if a in (0,c,(-c)%17): continue
    for i in range(16):
      x=[c]*16; x[i]=(c+a)%17
      X=[sum(x[n]*pow(z,(-j*n)%16,17) for n in range(16))%17 for j in range(16)]
      if 0 in X or 0 in x: bad+=1
print('GRAT-14 zero coeff count',bad)
# GRAT-11
T=lambda n:(3**(n%2)*n+n%2)//2
def h(n,d):
  s=[n]
  for _ in range(d): s.append(T(s[-1]))
  return s
print(h(4,3),h(5,3))
# GRAT-08 identity
random.seed(0); ok=True
for _ in range(200):
  a=F(random.randint(1,20)); b=F(random.randint(1,20)); c=F(random.randint(-10,10))
  if c*c>a*b: continue
  D=a+b-2*c
  if D==0: continue
  t=F(random.randint(-30,30),7); ts=(a-c)/D
  if a*(1-t)**2+2*c*t*(1-t)+b*t*t != (a*b-c*c)/D+D*(t-ts)**2: ok=False
print('GRAT-08',ok)
# GRAT-12 elimination law on random integer matrices
def mm(A,B): return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def mv(A,v): return [sum(A[i][k]*v[k] for k in range(len(v))) for i in range(len(A))]
ok=True
for _ in range(30):
  n=4; p=2
  U=[[random.randint(-3,3) for _ in range(n)] for _ in range(n)]
  A=[r[:p] for r in U[:p]]; B=[r[p:] for r in U[:p]]; C=[r[:p] for r in U[p:]]; D=[r[p:] for r in U[p:]]
  psi=[random.randint(-3,3) for _ in range(n)]; traj=[psi]
  for t in range(6): traj.append(mv(U,traj[-1]))
  q0=psi[p:]
  def Dp(k):
    M=[[int(i==j) for j in range(n-p)] for i in range(n-p)]
    for _ in range(k): M=mm(M,D)
    return M
  for t in range(5):
    rhs=mv(A,traj[t][:p]); v=mv(B,mv(Dp(t),q0)); rhs=[x+y for x,y in zip(rhs,v)]
    for j in range(t):
      w=mv(B,mv(Dp(t-1-j),mv(C,traj[j][:p]))); rhs=[x+y for x,y in zip(rhs,w)]
    if rhs!=traj[t+1][:p]: ok=False
print('GRAT-12',ok)
