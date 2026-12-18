"""Signed two-rate coherence transport and rational force-mutation controls."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json

spec = importlib.util.spec_from_file_location(
    "og", Path(__file__).resolve().parent.parent /
    "principia_rigiditatis_originis/probe.py")
og = importlib.util.module_from_spec(spec)
spec.loader.exec_module(og)
af, rw, cr = og.af, og.rw, og.cr


def dist(x):
    return min(x % 1, (-x) % 1)


def steps(rows):
    A = rows[1][0]-rows[0][0]
    C = rows[1][1]-rows[0][1]
    assert all(rows[i][0]==rows[0][0]+A*i and
               rows[i][1]==rows[0][1]+C*i for i in range(len(rows)))
    return A, C


def pair_spectrum(rows, at, a, b):
    return Counter((a*at(N)+b*at(M))%1 for N,M,_,_ in rows)


def lag_atoms(rows, at, v, h):
    """Matched signed atoms for lag C_h and two-rate spectral K_h."""
    A,C = steps(rows)
    B=len(rows)
    assert 0<=h<B
    out=[]
    for i in range(B-h):
        N,M=rows[i][:2]
        NN,MM=rows[i+h][:2]
        for p,q,s,t,rate in ((MM,M,1,1,C),(NN,N,-1,-1,A),
                              (MM,N,1,-1,C),(NN,M,-1,1,A)):
            first=at(p)-at(q)
            shifted=at(p-rate*h)*16**(rate*h)-at(q)
            out.append((s*t, (v*first)%1,(v*shifted)%1,
                        abs(v)*F(16**(rate*h)+1,40*min(N,M)**2)))
    return out


def lag_certificate(rows, at, v, h):
    B=len(rows)
    A,C=steps(rows)
    atoms=lag_atoms(rows, at, v, h)
    assert all(dist(x-y)<=r for _,x,y,r in atoms)
    rec=Counter()
    for s,_,y,_ in atoms:
        rec[y]+=s
    # Reconstruct exactly from the four joint spectral coordinates.
    trunc=rows[:B-h]
    a,b=16**(A*h),16**(C*h)
    expected=Counter()
    for p,q,s in ((0,v*(b-1),1),(v*(a-1),0,1),
                  (-v,v*b,-1),(v*a,-v,-1)):
        for z,count in pair_spectrum(trunc,at,p,q).items():
            expected[z]+=s*count
    assert {z:k for z,k in rec.items() if k}=={z:k for z,k in expected.items() if k}
    return sum((7*r for _,_,_,r in atoms),F())/B+F(4*h,B)


def incidence(rows, at, v):
    """Independent expansion of the signed current and its dipole factor."""
    B=len(rows)
    a=Counter()
    for N,M,_,_ in rows:
        a[(v*at(M))%1]+=1
        a[(v*at(N))%1]-=1
    # Exact pair autocorrelation, both orientations, including q=r.
    power=Counter()
    for x,s in a.items():
        for y,t in a.items():
            power[(x-y)%1]+=s*t
    phases=[at(r[j])%1 for j in (0,1) for r in rows]
    assert {q:F(k,4*B*B) for q,k in power.items() if k}==og.raw_polynomial(
        phases,[-1]*B+[1]*B,v)
    return F(sum(k*k for k in a.values()),4*B*B)


def periodic_target(prefix, p, n0):
    t=(n0-p-1)%8
    rho=F(8*16**(7-t),16**8-1)
    return 3+F(prefix,16**p)+rho/16**p


def rational_edit(raw, xi, J, cut=20, bits=5):
    """Exactly one rational force edit, preserving local 2/3-primary data."""
    assert 1<=cut<J
    target=(16**(J-1)*xi-raw[J])/16**(J-cut)
    den=6*16**(J-cut+bits+8)+1
    k=(target*den/2**bits+F(1,2))//1
    edit=F(2**bits*k,den)
    assert edit and edit.denominator%6 in (1,5)
    def at(n):
        return raw[n]+16**(n-cut)*edit if n>=cut else raw[n]
    assert at(0)==0
    assert at(cut)-16*at(cut-1)==cr.force(cut)+edit
    # All later force identities follow algebraically, independently
    # spot-check through the chosen observation horizon.
    for n in (cut+1,(J+cut)//2,J):
        assert at(n)-16*at(n-1)==cr.force(n)
    return at,edit


def receipt():
    raw,corr,_=rw.sew(3400)
    cases=[]
    specs=((11,41,(1,1)),(61,92,(1,2)),
           (92,365,(3,2)),(547,821,(3,2)),(821,3281,(3,2)))
    for lo,hi,word in specs:
        rows=rw.cohort(lo,hi,word)
        for label,at in (("raw",raw.__getitem__),("folded",lambda n:corr[n+1]/16)):
            # Test one/two lags even when beyond the asymptotic log horizon.
            for v,h in ((1,0),(1,1),(-3,2)):
                r=lag_certificate(rows,at,v,h)
                cases.append(dict(lo=lo,hi=hi,word=word,B=len(rows),
                    label=label,v=v,h=h,rigorous_radius_may_exceed_trivial=r>8))
            incidence(rows,at,1)
    p=16
    code,_=og.prefix(raw.__getitem__,p,25)
    windows=[rw.cohort(a,b,w) for a,b,w in specs if w==(3,2)]
    n0=windows[0][0][0]
    xi=periodic_target(code,p,n0)
    J=max(n for rows in windows for r in rows for n in r[:2])+2
    at,edit=rational_edit(raw,xi,J)
    # The exact mutated force passport retains the literal prefix.
    # Prefix decoder above must only sample at/after mutation. Decode
    # directly from J, since earlier clocks do not have the literal tail.
    scale=F(16)**(p+1-J)
    assert (at(J)*scale//1)%16**p==code
    assert ((at(J)+cr.force(J+1)/15)*scale//1)%16**p==code
    controls=[]
    for rows in windows:
        B=len(rows)
        for row in rows:
            for n in row[:2]:
                assert af.inc.mark(at(n))==af.inc.mark(raw[n])
                assert rw.vc.residue(at(n),5)==rw.vc.residue(raw[n],5)
                x=(16**(n-1)*xi)%1
                assert dist(at(n)-x)<F(1,1000)
        # Score is an exact rational check, not an oscillatory float.
        D=sum((rw.p(at(M))-rw.p(at(N)) for N,M,_,_ in rows),F())/B
        assert D>F(1,2)
        controls.append(dict(B=B,first=rows[0][0],last=rows[-1][0],
            score_millionths_floor=int(D*10**6//1),score_above_half=True))
    return dict(parent="9d96cf308b5d20223768549c4a2272eb431f0ffe",
        lag_cases=cases,mutation=dict(cut=20,binary_bits=5,
        prefix_length=p,prefix_hex=f"{code:016x}",nonzero=bool(edit),
        controls=controls))


if __name__=="__main__":
    print(json.dumps(receipt(),indent=2))
