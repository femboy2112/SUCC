d=open('mp_digits.txt').read()[:33095]
D=[None]+[int(c,16) for c in d]  # 1-indexed
N=len(d)
for P in range(1,13):
    best=(-1,None); viol=0; cens=0
    # run[i]: number of consecutive i' >= i with D[i'+P]==D[i']
    run=[0]*(N+2)
    for i in range(N-P,0,-1):
        run[i]= run[i+1]+1 if D[i+P]==D[i] else 0
    for n in range(0,N-P):
        r=run[n+1]
        if n+1+r+P>N: cens+=1; continue
        k=P+r
        if k-P>best[0]: best=(k-P,n)
        bound = 42*P if n==0 else 41*n+42*P-42
        if k>bound: viol+=1; print("VIOL",P,n,k)
    print(P,"maxexcess",best,"viol",viol,"censored",cens)
