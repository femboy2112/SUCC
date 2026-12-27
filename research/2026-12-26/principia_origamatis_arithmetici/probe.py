"""Reproducible exact finite cross-checks; no infinite-orbit claim."""
import json
from itertools import product
from math import lcm
import origami as o

def main():
    roots=anchors=b_cases=immediate=run_pairs=0
    unique=[]
    for x in range(1,50000,2):
        y,a=o.T(x)
        c,m=o.primitive(x)
        assert o.S(c,m)==x
        assert x==c+(3*c+1)*o.R(m)
        roots+=1
        h,j=o.terminal_anchor(y)
        assert h%3==0 and o.T(h)[0]==y
        anchors+=1
        r,t,z,a=o.runway(x)
        if a==2:
            immediate+=1
            assert o.inverse_pair(z,r)==(x,o.B(x))
        for k in range(1,5):
            u=x;w=o.B(x,k)
            for _ in range(r):
                u,d=o.T(u);w,e=o.T(w)
                assert (d,e,w)==(1,1,o.B(u,k))
                run_pairs+=1
            w,b=o.T(w)
            assert b==1 and w==2**(k+a-1)*z+2**k-1
            assert (o.T(w)[0]==o.T(z)[0])==(k==1 and a==2)
            b_cases+=1
        _,_,u,b=o.runway(o.B(x))
        if b==2 and u==o.S(x):unique.append(x)
    assert unique==[3]
    word_count=lift_checks=overlap_checks=0
    words=[w for l in range(5) for w in product(range(1,4),repeat=l)]
    for w in words:
        t,q=o.target_class(w)
        for base in (1,3,13,53):
            m=o.phase(base,t,len(w));z=o.S(base,m)
            x=o.inverse_word(z,w);u=x
            for a in w:
                u,b=o.T(u);assert a==b
            assert u==z
            assert o.lifted_fold(x,w,q)==o.inverse_word(o.S(z,q),w)
            lift_checks+=1
        for v in words:
            a,p=o.target_class(v);target=o.common_target_classes(w,v)
            assert (target is not None)==((a-t)%min(p,q)==0)
            if target is not None:
                z=o.S(1,o.phase(1,target[0],max(len(w),len(v))))
                x,y=o.inverse_word(z,w),o.inverse_word(z,v)
                C,A=o.word_affine(w);E,D=o.word_affine(v)
                assert (3**len(w)*x+C)*2**D==(3**len(v)*y+E)*2**A
            overlap_checks+=1
        word_count+=1
    clock_count=0
    for r in range(1,8):
        q=3**r
        assert len({o.root_mod(m,r) for m in range(q)})==q
        for x in range(q):
            m=o.clock(x,r)
            assert o.root_mod(m,r)==x
            assert o.clock(o.S(x),r)==(m+1)%q
            clock_count+=1
    pairs=[o.inverse_pair(13,r) for r in range(3)]
    admits=[]
    for p in (5,7,11,13,17,19,23,29,31):
        admits.append([p,o.order4(p)])
    periods=[]
    P=[5,7,11,13,17,19]
    for more in ([],[23],[23,29],[23,29,31]):
        q=o.protected_stride(1,0,[(p,1) for p in P+more])
        periods.append([P+more,q])
    assert [p[1] for p in periods]==[180,1980,13860,13860]
    index_classes=[]
    for r in range(8):
        q=3**(r+1);m=o.phase(3,-pow(2,-1,q)%q,r+1)
        assert (2*o.S(3,m)+1)%q==0
        index_classes.append([r,m,q])
    return dict(root_templates=roots,terminal_anchors=anchors,
       doubling_fold_exit_cases=b_cases,runway_macro_checks=run_pairs,
       immediate_binary_to_quaternary=immediate,anchor_resonances=unique,
       finite_words=word_count,lifted_word_fold_checks=lift_checks,
       common_terminal_pair_tests=overlap_checks,ternary_clock_checks=clock_count,
       branch_3_pair_seeds=pairs,prime_order4=admits,protected_bank_strides=periods,
       branch_3_ternary_apertures_r_m_period=index_classes)

if __name__=="__main__":print(json.dumps(main(),indent=2,sort_keys=True))
