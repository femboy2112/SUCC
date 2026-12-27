"""Exact lower certificates of smaller-seed confluence, density upper bounds."""
from fractions import Fraction as F
import json,sys

def bank_sieve(N=7,K=25):
    pow2=[2**i for i in range(K+1)]
    pow3=[3**i for i in range(N+1)]
    inv=[[pow(p,-1,h) for p in pow2] for h in pow3]
    bank=[{} for _ in range(N+1)];bank[0][0]=(0,0,())
    # recursively enumerate every composition with length<=N total depth<=K
    def build(n,A,C,w):
        if n:
            s=C*inv[n][A]%pow3[n];z=(A,-C,w)
            if s not in bank[n] or z<bank[n][s]:bank[n][s]=z
        if n==N:return
        for a in range(1,K-A+1):build(n+1,A+a,3*C+pow2[A],w+(a,))
    build(0,0,0,())
    checked=[0]*(N+1);mass=[0]*(N+1);ret1=[0]*(N+1);ret2=[0]*(N+1);certs=[0]*(N+1);witnesses=[]
    def parent_weights(w):
        # prefix information: r from first exit; CRT b not divisible3 gives weight 2/3.
        exits=[i for i,a in enumerate(w) if a>=2]
        if not exits:return 1,1 # all ones forces r>=2 and generic 3∤b on eventual first block
        i=exits[0];r=i+1;t=w[i]-1
        if r<2 or t!=1:return 0,0
        if len(exits)==1:return 2,2
        j=exits[1];s=j-i;u=w[j]-1
        removed=(r==2 and s==1) or (r==3 and s==1 and u>=2) or (r in (2,3) and s>=2 and u>=2)
        return 2,0 if removed else 2
    def visit(n,A,C,w,flag):
        if n:
            s=C*inv[n][A]%pow3[n];y0=s if s%2 else s+pow3[n]
            if not flag:
                for m in range(n+1):
                    item=bank[m].get(s%pow3[m])
                    if item is None:continue
                    B,negD,v=item;D=-negD
                    E=pow3[m]*pow2[A]-pow3[n]*pow2[B]
                    F0=pow3[n]*D-pow3[m]*C
                    if E>=0 and E*y0+F0>0:
                        x=(pow2[A]*y0-C)//pow3[n];z=(pow2[B]*y0-D)//pow3[m]
                        assert x>z>0 and x%2==z%2==1
                        if len(witnesses)<80:witnesses.append([list(w),list(v),x,z,y0,E,F0])
                        flag=True;break
            units=pow2[K-A];checked[n]+=1;mass[n]+=units
            if flag:certs[n]+=units
            else:
                b1,b2=parent_weights(w);ret1[n]+=b1*units;ret2[n]+=b2*units
        if n==N:return
        for a in range(1,K-A+1):visit(n+1,A+a,3*C+pow2[A],w+(a,),flag)
    visit(0,0,0,(),False)
    # All-ones prefix: remaining first exit t1 is HALF of this cylinder, independent of b mod3.
    # weights 1/3, not 2/3, proved using the eventual Haar renewal's finite cylinders.
    rows=[]
    for n in range(1,N+1):
        tail=pow2[K]-mass[n]
        assert mass[n]==sum(math_comb(n,a)*pow2[K-a] for a in range(n,K+1))
        rows.append({'depth':n,'words':checked[n],'bank_residues':len(bank[n]),'mass_units':mass[n],'certified_units':certs[n],'tail_units':tail,'first_sieve_units':ret1[n],'second_sieve_units':ret2[n],'first_upper':str(F(ret1[n]+3*tail,3*pow2[K])),'second_upper':str(F(ret2[n]+3*tail,3*pow2[K]))})
    return {'N':N,'K':K,'rows':rows,'witnesses':witnesses}

def math_comb(n,a):
    from math import comb
    return comb(a-1,n-1)
if __name__=='__main__':
    print(json.dumps(bank_sieve(),indent=2))
