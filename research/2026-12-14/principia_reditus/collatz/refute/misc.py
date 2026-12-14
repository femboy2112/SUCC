def A(y): t=3*y+1; a=(t&-t).bit_length()-1; return t>>a,a
for x in (27,31,41,47,703):
    y=x;K=0;hit=None;last=None
    for i in range(1,400):
        y,a=A(y);K+=a
        if y==1 and hit is None: hit=i
        if 3**(i+1)*2**K <= 10**i*x: last=i
        else: break
    print(x,"reaches 1 at odd step",hit,"gate B_i(3) open through i =",last)
