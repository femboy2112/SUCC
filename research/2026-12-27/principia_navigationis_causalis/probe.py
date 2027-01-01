from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from navigation import *

def literal(x,n):
    states=[x];w=[]
    for _ in range(n):
        t=3*x+1;a=0
        while t%2==0:t//=2;a+=1
        x=t;w.append(a);states.append(x)
    return tuple(w),tuple(states)

def run():
    classes=brackets_count=digits=0
    for y in (1,5,7,11,13,17):
        for N in range(1,24,2):
            for m in range(4):
                A,L=phase_class(y,N,m)
                assert A==next(a for a in range(1,L+1) if (pow(2,a,3**(m+1))*y-3*N-1)%3**(m+1)==0)
                classes+=1
                s=signed_state(y,N,m,A)
                z,j,J=newton_step(s)
                assert z["a"]==phase_class(y,N,m+1)[0]
                assert j==(-s["q"])%3
                digits+=1
                for b in range(5):
                    lo,hi=brackets(y,N,m,b)
                    # Independent finite exponent menu includes least above ideal
                    cap=log_floor(3*N+1,y)+2*L+b+5
                    legal=[]
                    for a in range(1,max(2,cap)+1):
                        p=2**a*y-1
                        if p%3:continue
                        u=p//3
                        if (u-N)%3**m==0 and (u-N)%2**b==0:legal.append((a,u))
                    lowers=[p for p in legal if p[1]<=N];uppers=[p for p in legal if p[1]>=N]
                    assert (None if lo is None else (lo["a"],lo["u"]))==(lowers[-1] if lowers else None)
                    assert (None if hi is None else (hi["a"],hi["u"]))==(uppers[0] if uppers else None)
                    brackets_count+=1
    # Wrong branch at 1, target 7: convex interpolation is not an actual edge.
    lo,hi=brackets(1,7,1)
    assert (lo["u"],hi["u"])==(1,85)
    assert Q(13,14)*lo["u"]+Q(1,14)*hi["u"]==7
    assert actual_step(7)[1]!=1
    fixed=[signed_state(1,7,0,2)]
    for _ in range(4):fixed.append(newton_step(fixed[-1])[0])
    assert ledger(fixed)
    # Negative balanced correction actually allowed from nonminimal class.
    s=signed_state(1,7,1,20)
    z,j,J=newton_step(s,True)
    assert (j,z["a"])==(-1,14) and J<0
    signed_control=dict(before=s,after=z,j=j,J=J)
    # Goal-directed retargeting control: supplied lawful inverse path, not a greedy proof.
    ys=(1,5,13,17,11);aa=(4,3,2,1)
    for y,a,z in zip(ys,aa,ys[1:]):assert inverse(y,a)==z
    moving=[signed_state(y,7,m,phase_class(y,7,m)[0]) for m,y in enumerate(ys)]
    assert moving[-1]["q"]==0 and moving[-1]["a"]==1
    js=ledger(moving);assert any(j<0 for j in js)
    epoch,turns=paid_digits(fixed+moving)
    # Local tape identity and complete bounded zipper for a finite seed range.
    tape_checks=zip_checks=hits=0;root_receipts=[]
    for N in range(1,130,2):
        for B in (0,1,3,6,10,16,32,64,100):
            w,r,b,marks=local_tape(N%2**(B+1),B+1)
            ww,ss=literal(N,len(w));assert w==ww and ss[-1]%2**b==r
            assert sum(w)+b==B+1
            a,_=actual_step(ss[-1]);assert sum(w)+a>B
            tape_checks+=1
            m=0
            while 2**(B+1)*3**m<=128:m+=1
            cert=zipper(N%2**(B+1),N%3**m,B,m,129)
            expected=1 in ss
            assert (cert is not None)==expected
            if cert:
                assert cert["inverse_states"][-1]==N and sum(cert["word"])<=B
                hits+=1
                if N in (7,27,97) and B==100:root_receipts.append(dict(source=N,certificate=cert))
            zip_checks+=1
    lifts=0
    for N in (3,7,27,97):
        for n in range(6):
            w,states=literal(N,n)
            for t in (0,1,3):
                inv,s=matched_lift(N,w,t);assert inv[-1]-N==2*s.P*t
                lifts+=1
    # A single actual inverse path converges locally while overshooting in R.
    y=1;escape=[]
    for m in range(1,5):
        a,L=phase_class(y,7,m)
        while inverse(y,a)<=max(y,7):a+=L
        s=signed_state(y,7,m,a);escape.append(s);y=s["u"]
    assert all(s["q"]>0 for s in escape)
    assert nearest(1,7,0)["u"]==5 and nearest(5,7,0)["u"]==3
    assert inverse(1,phase_class(1,3,1)[0])%3==0
    try:zipper(1,0,0,0,129)
    except ValueError:pass
    else:raise AssertionError("missing CRT cap rejection")
    # Same 2/3 finite address, different integer. A cap is required.
    assert (7+2**5*3**3)%2**5==7%2**5 and (7+2**5*3**3)%3**3==7%3**3
    # No finite binary address or positive inverse height greed alone seals global target.
    return dict(status="PASS: local navigation proofs and finite zipper controls",
         phase_classes=classes,bracket_controls=brackets_count,newton_digits=digits,
         tape_checks=tape_checks,zipper_checks=zip_checks,zipper_hits=hits,matched_lifts=lifts,
         fixed=fixed,moving=moving,signed_ledger=js,paid_epoch=epoch,paid_digits=turns,
         root_receipts=root_receipts,balanced_decrement=signed_control,ternary_escape=escape)
if __name__=="__main__":print(json.dumps(run(),indent=2))
