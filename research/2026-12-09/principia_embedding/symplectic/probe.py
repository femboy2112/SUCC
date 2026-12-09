"""Exact canonical readout/reaction checks, including the original BBP source."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sympy as s


def run():
    checks = []
    def zero(name, expr):
        values = list(expr) if isinstance(expr, s.MatrixBase) else [expr]
        assert all(s.cancel(s.expand(v)) == 0 for v in values), name
        checks.append(name)

    t, o, r, pt, po, pr = s.symbols('t o r pt po pr', real=True)
    b, c = s.symbols('b c', nonzero=True, real=True)
    g, d, lam, mu, nu = s.symbols('g d lambda mu nu', real=True)
    q=s.Matrix([t,o,r]); p=s.Matrix([pt,po,pr]); state=q.col_join(p)
    omega=s.zeros(6)
    omega[:3,3:]=s.eye(3); omega[3:,:3]=-s.eye(3)
    outputs={}
    for label, newq in [
        ('linear',s.Matrix([b*t+g,o+lam*t+mu*r,c*r+d])),
        ('nonlinear_feedback',s.Matrix([b*t+g,o+lam*t*t+mu*r,c*r+nu*o+d]))]:
        jac=newq.jacobian(q)
        if label=='nonlinear_feedback':
            zero('nonlinear domain determinant',jac.det()-b*(c-mu*nu))
            assert s.factor(jac.det().subs(c,mu*nu))==0
            checks.append('singular nonlinear configuration rejected')
        newp=jac.inv().T*p
        zero(label+' canonical one form',jac.T*newp-p)
        full=newq.col_join(newp).jacobian(state)
        zero(label+' full symplectic form',full.T*omega*full-omega)
        zero(label+' phase volume',full.det()-1)
        outputs[label]={'configuration_jacobian':str(jac),
                        'momentum_update':[str(s.factor(x)) for x in newp],
                        'domain':'b != 0 and c != 0' if label=='linear' else 'b != 0 and c-mu*nu != 0'}
    expected=s.Matrix([(pt-lam*po)/b,po,(pr-mu*po)/c])
    linear=s.Matrix([b*t+g,o+lam*t+mu*r,c*r+d])
    zero('explicit three sector reaction',linear.jacobian(q).inv().T*p-expected)
    bad=linear.col_join(s.Matrix([pt/b,po,(pr-mu*po)/c])).jacobian(state)
    defect=s.simplify(bad.T*omega*bad-omega)
    assert any(s.simplify(v)!=0 for v in defect)
    zero('deleted source kick defect coefficient',defect[0,4]-lam)
    checks.append('deleted source kick detected')
    badr=linear.col_join(s.Matrix([(pt-lam*po)/b,po,pr/c])).jacobian(state)
    assert badr.T*omega*badr != omega
    checks.append('deleted remaining carrier kick detected')
    zero('zero coupling null',defect.subs(lam,0))
    rank_cases=[]
    for rows,cols in [(2,1),(2,2),(3,2)]:
        aa=s.diag(*range(2,2+cols)); cc=s.diag(*range(3,3+rows))
        bb=s.Matrix(rows,cols,lambda i,j:(i+1)**j)
        reaction=-aa.inv().T*bb.T*cc.inv().T
        assert reaction.rank()==bb.rank()
        rank_cases.append({'source_dim':cols,'rest_dim':rows,'rank':bb.rank()})
    # Continuous prescribed configuration field and exact cotangent equations.
    vel=s.Matrix([b*t+g,o+lam*t+mu*r,c*r+nu*o])
    potential=t*t+o*r
    ham=(p.dot(vel)+potential)
    zero('prescribed configuration field',s.Matrix([s.diff(ham,x) for x in p])-vel)
    zero('reciprocal Hamilton equation',s.Matrix([-s.diff(ham,x) for x in q])+vel.jacobian(q).T*p+s.Matrix([s.diff(potential,x) for x in q]))
    a=s.symbols('a',positive=True)
    vv=s.Matrix([s.Rational(3,2),-2,1])
    zero('unbounded fiber direction',(-a*vv).dot(vv)+a*s.Rational(29,4))

    def force(n):
        return 15*(4*F(1,8*n-7)-2*F(1,8*n-4)-F(1,8*n-3)-F(1,8*n-2))
    def force_grouped(n):
        return F(15*(120*n*n-89*n+16),(2*n-1)*(4*n-1)*(8*n-7)*(8*n-3))
    for n in range(1,41):
        assert force(n)==force_grouped(n)
    counts={'source_equalities':40,'pointer_histories':0,'adjoint_identities':0,
            'neutral_carry_identities':0,'seed_holdouts':0,'rank_fixtures':len(rank_cases)}
    fixtures=[]
    for radix,length,start in product((2,3,16),(2,3,5,8),(1,7,19)):
        gs=[force(start+j) for j in range(length-1)]
        for tag,cs in [('signed',[((n*3+1)%5)-2 for n in range(length)]),
                       ('seed_only',[1]+[0]*(length-1)),
                       ('neutral',[radix,-radix-1,1]+[0]*(length-3) if length>=3 else [0]*length)]:
            qflux=sum(cn*radix**n for n,cn in enumerate(cs))
            zeta=[F(0)]*(length+1)
            for n in reversed(range(length)):
                zeta[n]=cs[n]+radix*zeta[n+1]
            assert zeta[0]==qflux
            base_record=None
            for seed,harmonic in product((F(0),F(2,7),F(-3,11)),(-3,1,2)):
                x=seed; px=F(7,5); po0=F(harmonic); obs=F(0); xs=[]
                for n,cn in enumerate(cs):
                    if n:
                        x=radix*x+gs[n-1]; px/=radix
                    xs.append(x); obs+=cn*x; px-=cn*po0
                direct=sum((cn*xn for cn,xn in zip(cs,xs)),F(0))
                assert obs==direct
                assert radix**(length-1)*px==F(7,5)-po0*qflux
                assert obs==qflux*seed+sum((zeta[j]*gs[j-1] for j in range(1,length)),F(0))
                counts['pointer_histories']+=1; counts['adjoint_identities']+=1
                if seed==0: base_record=obs
                else:
                    assert obs-base_record==qflux*seed
                    counts['seed_holdouts']+=1
            if qflux==0:
                old=0
                for n,cn in enumerate(cs):
                    carry,digit=divmod(cn+old,radix)
                    assert digit==0 and carry==-zeta[n+1]
                    old=carry
                assert old==0
                counts['neutral_carry_identities']+=1
            if tag=='neutral' and length==3:
                assert base_record==gs[1]-gs[0]
                assert base_record!=0
                fixtures.append({'base':radix,'source_start':start,
                                 'boundary_flux':qflux,'nonzero_record':str(base_record)})
    script=Path(__file__)
    receipt={'status':'PASS','source_sha256':sha256(script.read_bytes()).hexdigest(),
             'symbolic_check_count':len(checks),'symbolic_checks':checks,
             'counts':counts,'rank_fixtures':rank_cases,'symbolic_lifts':outputs,
             'neutral_nonzero_source_controls':fixtures,
             'boundary':'Exact finite canonical model; no physical positive energy, GR, or selected cancellation theorem.'}
    (script.parent/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps(receipt,indent=2))


if __name__=='__main__':
    run()
