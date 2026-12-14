import time
def exact_nu(J, AMAX):
    N=[1]; levels=[N]
    for j in range(J):
        mod=3**(j+1); new=[0]*mod; inv2=pow(2,-1,mod); m=1
        base=[(3*z+1)%mod for z in range(3**j)]
        nz=[(z,v) for z,v in enumerate(N) if v]
        for a in range(1,AMAX+1):
            m=(m*inv2)%mod; wa=3*4**(AMAX-a)
            for z,v in nz:
                new[(base[z]*m)%mod]+=wa*v
        N=new; levels.append(N)
    return levels
for J in (10,11,12):
    t=time.time(); L=exact_nu(J,30); print(J, round(time.time()-t,2), "s", sum(L[J]).bit_length(), 60*J)
