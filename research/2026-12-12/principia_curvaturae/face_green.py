"""Exact face Green operator vs independently solved anchored vertex action."""
from fractions import Fraction as F
from itertools import product
import json
from independent import grid, network, solve


def face_green(p,q,m,n):
    faces=list(product(range(m),range(n)))
    edges=[('r',i,j) for i in range(m) for j in range(n+1)]
    edges += [('s',i,j) for i in range(m+1) for j in range(n)]
    rows=[]
    for i,j in faces:
        c={('r',i,j):q,('s',i+1,j):1,('s',i,j):-p,('r',i,j+1):-1}
        rows.append([c.get(e,0) for e in edges])
    K=[[sum(a*b for a,b in zip(u,v)) for v in rows] for u in rows]
    for a,(i,j) in enumerate(faces):
        for b,(u,v) in enumerate(faces):
            expected=(p*p+q*q+2 if a==b else -p if j==v and abs(i-u)==1 else -q if i==u and abs(j-v)==1 else 0)
            assert K[a][b]==expected
    charge=[p-1]*len(faces)
    phi=solve(K,charge)
    e=[sum(F(row[j])*v for row,v in zip(rows,phi)) for j in range(len(edges))]
    assert [sum(F(x)*y for x,y in zip(row,e)) for row in rows]==charge
    cost=sum(x*x for x in e)/2
    assert cost==sum(a*b for a,b in zip(phi,charge))/2
    return cost, len(faces), len(faces)**2


def main():
    cases=faces=entries=0
    for p,q in ((2,3),(2,5),(3,8),(7,11)):
        for m,n in ((1,1),(1,4),(4,1),(2,3),(3,3),(4,5)):
            S,nf,nn=face_green(p,q,m,n)
            other,_,_=grid(p,q,m,n,F(5,7))
            assert S==other
            cases+=1; faces+=nf; entries+=nn
    # Two adjacent opposite-sign translated charges supported on one edge.
    screened=0
    for p,q in product(range(2,9),repeat=2):
        for x0 in (1,3,11):
            xs={(i,j):p**i*q**j*x0 for i,j in product(range(3),range(2))}
            R={(i,j):xs[i+1,j]-p*xs[i,j] for i in range(2) for j in range(2)}
            S={(i,0):xs[i,1]-q*xs[i,0]+int(i==1) for i in range(3)}
            charges=[q*R[i,0]+S[i+1,0]-p*S[i,0]-R[i,1] for i in range(2)]
            assert charges==[1,-p]
            assert sum(a*a for a in R.values())+sum(a*a for a in S.values())==1
            screened+=1
    print(json.dumps(dict(face_green_cases=cases,faces=faces,matrix_entries=entries,opposite_charge_controls=screened),sort_keys=True))

if __name__=='__main__': main()
