import random
random.seed(7)
Q=4; T=37
atoms=[[complex(random.randint(-3,3),random.randint(-3,3)) for b in range(2**Q)] for i in range(T)]
def C(a,r,q,beta):
    s=0
    for i in range(a,a+r):
        if 0<=i<T:
            for b in range(2**Q):
                if b%(2**q)==beta: s+=atoms[i][b]
    return s
A=lambda r: range(-2*r,T+1)
def U(r,q): return sum(abs(C(a,r,q,b))**2 for a in A(r) for b in range(2**q))/r
def Usw(r,q,sign=1):  # doubled window, second half relabelled by sibling swap at bit q (level q+1 bins)
    return sum(abs(C(a,r,q+1,b)+sign*C(a+r,r,q+1,b^(2**q)))**2 for a in A(r) for b in range(2**(q+1)))/(2*r)
for r in [1,2,3,4]:
  for q in range(Q):
    M=U(2*r,q)-U(r,q)-U(2*r,q+1)+U(r,q+1)
    assert abs(M-(Usw(r,q)-U(r,q+1)))<1e-6, (r,q)
    assert abs(M-(Usw(r,q)-Usw(r,q,-1))/2)<1e-6
print("M(r,q)=U_swap(2r,q+1)-U(r,q+1)=(U_swap^+ - U_swap^-)/2 verified")
