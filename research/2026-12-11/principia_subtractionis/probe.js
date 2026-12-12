const receipt = (function run(){
  const counts={};function check(x,k){if(!x)throw new Error(k+" failed");counts[k]=(counts[k]||0)+1}
  const abs=x=>x<0n?-x:x;
  function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a}
  const lcm=(a,b)=>a/gcd(a,b)*b;
  function f(a,b=1n){if(b<0n){a=-a;b=-b}let d=gcd(a,b);return [a/d,b/d]}
  const add=(x,y)=>f(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
  const neg=x=>[-x[0],x[1]], sub=(x,y)=>add(x,neg(y));
  const mul=(x,y)=>f(x[0]*y[0],x[1]*y[1]), eq=(x,y)=>x[0]===y[0]&&x[1]===y[1];
  const less=(x,y)=>x[0]*y[1]<y[0]*x[1], mod=(x,m)=>(x%m+m)%m;
  const frac=x=>f(mod(x[0],x[1]),x[1]), af=x=>f(abs(x[0]),x[1]);
  const b=16n;
  function force(n){let s=8n*n-7n;return sub(sub(sub(f(4n,s),f(2n,s+3n)),f(1n,s+4n)),f(1n,s+5n))}
  let u=[f(0n)], H=[1n];for(let n=1n;n<=256n;n++){
    let rn=force(n);
    let p=add(add(f(6n,(8n*n-7n)*(8n*n-4n)),f(4n,(8n*n-7n)*(8n*n-3n))),f(5n,(8n*n-7n)*(8n*n-2n)));
    check(eq(rn,p),"source_positive_split");
    check(less(f(0n),rn)&&less(rn,f(15n,(8n*n-7n)**2n)),"forcing_bounds");
    u.push(add(mul(f(b),u[u.length-1]),rn));H.push(lcm(lcm(H[H.length-1],3n),2n*n-1n));
  }
  function tent(qs){
    let D=qs.reduce((d,x)=>lcm(d,x[1]),1n),xs=qs.map(x=>mod(x[0]*(D/x[1]),D)),acc=0n;
    for(const x of xs)for(const y of xs){let d=abs(x-y);if(D-d<d)d=D-d;let z=D-b*d;if(z>0n)acc+=z;counts.pair_terms=(counts.pair_terms||0)+1}
    return sub(f(acc,D*BigInt(xs.length)**2n),f(1n,b))
  }
  function fmt(x){let a=x[0]*10n**15n/x[1];return Number(a)/1e15}
  let shells=[];
  for(let B of [8,16,32,64,128]){
    let seed=mul(neg(u[2*B]),f(1n,b**BigInt(2*B))),v=seed,raw=[],cof=[],lock=[];
    for(let n=1;n<=2*B;n++){
      v=add(mul(f(b),v),force(BigInt(n)));
      check(eq(v,add(u[n],mul(seed,f(b**BigInt(n))))),"affine_seed_transport");
      if(n>=B&&n<2*B){
        let x=frac(u[n]),c=f((x[0]*H[n])/x[1],H[n]);
        check(!less(sub(x,c),f(0n))&&less(sub(x,c),f(1n,H[n])),"cofactor_aperture");
        check(less(neg(f(1n,BigInt(8*n+1)**2n)),v)&&less(v,f(0n)),"moving_lock_tail");
        raw.push(x);cof.push(c);lock.push(v)
      }
    }
    check(eq(v,f(0n)),"terminal_lock");
    let p=tent(raw),q=tent(cof),z=tent(lock);
    check(!less(f(32n,H[B]),af(sub(p,q))),"tent_cofactor_transport");
    check(!less(z,sub(f(15n,16n),f(32n,BigInt(8*B+1)**2n))),"lock_lower_bound");
    for(let t of [p,q,z])check(!less(t,f(0n))&&!less(f(15n,16n),t),"tent_range");
    shells.push({B,raw:fmt(p),cofactor:fmt(q),lock:fmt(z)})
  }
  for(let k=1;k<=8;k++){
    let q=3n**BigInt(k),v=0n,seen=new Set();
    for(let n=0n;n<q;n++){
      let choose=1n,p=1n,mahler=0n;
      for(let j=1n;j<=BigInt(k);j++){choose=choose*(n-j+1n)/j;mahler+=p*choose;p*=3n}
      check(mod(mahler,q)===v,"mahler_coefficients");
      check(!seen.has(v),"odometer_unique");seen.add(v);
      for(let y of [1n,5n,7n,11n]){let a=y%3n===2n?1n:2n,x0=((2n**a)*y-1n)/3n,x=mod(x0+(3n*x0+1n)*v,q),xn=mod(x0+(3n*x0+1n)*mod(4n*v+1n,q),q);check(mod(4n*x+1n,q)===xn,"inverse_fiber_conjugacy")}
      v=mod(4n*v+1n,q)
    }
    check(v===0n&&seen.size===Number(q),"odometer_cycle");
  }
  const n=4, ident=()=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>Number(i===j)));
  const transpose=A=>A[0].map((_,j)=>A.map(r=>r[j]));
  const mm=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,v,k)=>s+v*B[k][j],0)));
  const minus=(A,B)=>A.map((r,i)=>r.map((v,j)=>v-B[i][j]));
  const plus=(A,B)=>A.map((r,i)=>r.map((v,j)=>v+B[i][j]));
  const same=(A,B)=>A.every((r,i)=>r.every((x,j)=>x===B[i][j]));
  const conj=(G,A)=>mm(mm(G,A),transpose(G));
  const pull=(U,A)=>mm(mm(transpose(U),A),U);
  function perm(j){return Array.from({length:n},(_,i)=>Array.from({length:n},(_,k)=>i===(k*(j%2?3:1)+j)%n?(j+k)%3===0?-1:1:0))}
  for(let t=1;t<=24;t++){
    const A=[[2,1,0,-1],[1,3,-2,0],[0,-2,1,1],[-1,0,1,4]];
    let R=[ident()],U=[ident()],F=[perm(7)],Rstep=[],Vstep=[];
    for(let j=0;j<t;j++){Rstep.push(perm(j+2));Vstep.push(perm(j+3));F.push(perm(j+6));R.push(mm(Rstep[j],R[j]));U.push(mm(mm(Rstep[j],Vstep[j]),U[j]))}
    let Rg=ident(),Ug=ident();
    for(let j=0;j<t;j++){
      let Rj=mm(mm(F[j+1],Rstep[j]),transpose(F[j])),Uj=mm(mm(F[j+1],mm(Rstep[j],Vstep[j])),transpose(F[j]));
      Rg=mm(Rj,Rg);Ug=mm(Uj,Ug);
      check(same(Rg,mm(mm(F[j+1],R[j+1]),transpose(F[0]))),"reference_frame");
      check(same(Ug,mm(mm(F[j+1],U[j+1]),transpose(F[0]))),"actual_frame");
    }
    check(same(mm(transpose(Rg),Ug),conj(F[0],mm(transpose(R[t]),U[t]))),"echo_frame");
    check(same(minus(pull(Ug,conj(F[t],A)),pull(Rg,conj(F[t],A))),conj(F[0],minus(pull(U[t],A),pull(R[t],A)))),"response_frame");
    let back=Array(t+1);back[t]=A;for(let j=t-1;j>=0;j--)back[j]=pull(Rstep[j],back[j+1]);
    let sum=minus(A,A);
    for(let j=0;j<t;j++){let term=pull(U[j],minus(pull(Vstep[j],back[j]),back[j]));sum=plus(sum,term);check(same(term,minus(pull(U[j+1],back[j+1]),pull(U[j],back[j]))),"discrete_response_increment")}
    check(same(sum,minus(pull(U[t],A),pull(R[t],A))),"discrete_response_telescope");
  }
  for(let b0 of [2,3,4,16])for(let z=0;z<24;z++){
    let countsJoint=Array.from({length:3},(_,v)=>Array.from({length:b0},(_,j)=>Array.from({length:b0},(_,l)=>1+(j*13+l*7+v*19+z*11+j*l*z)%17)));
    let H=(a)=>{let total=a.reduce((s,x)=>s+x,0);return a.reduce((s,x)=>x?s-x/total*Math.log(x/total):s,0)};
    let tv=countsJoint.map(a=>a.flat().reduce((s,x)=>s+x,0)),total=tv.reduce((s,x)=>s+x,0),h0=0,h1=0,hcond=0;
    for(let v=0;v<3;v++){
      let old=Array(b0).fill(0),out=Array(b0).fill(0),hv=0;
      for(let l=0;l<b0;l++){let arr=countsJoint[v].map(r=>r[l]),tl=arr.reduce((s,x)=>s+x,0);hv+=tl/tv[v]*H(arr);for(let j=0;j<b0;j++){old[j]+=arr[j];out[(j+l+v)%b0]+=arr[j]}}
      h0+=tv[v]/total*H(old);h1+=tv[v]/total*H(out);hcond+=tv[v]/total*hv
    }
    check(Math.log(b0)-h1<=Math.log(b0)-h0+(h0-hcond)+1e-12,"entropy_permutation_numeric");
  }
  let maxApertureError=0;
  for(let B of [8,16,32,64,128])for(let gamma of [.5,1,1.25,1.5,1.9,2,2.5])for(let h of [1,3,17]){
    // constant completed lock; no formation of huge b^n, only width times expansion.
    let sum=0,cut=0;
    for(let n=B;n<2*B;n++){let x=Math.PI*h*Math.pow(16,n-gamma*B);sum+=x===0?1:Math.sin(x)/x;if(n<=Math.floor(gamma*B))cut++}
    let err=Math.abs(sum-cut);maxApertureError=Math.max(maxApertureError,err);
    check(err<=Math.PI**2*h*h/6/(1-1/256)+16/(15*Math.PI*h)+1e-10,"seed_aperture_numeric")
  }
  return {scope:"standalone V8; exact rational/finite matrix checks except explicitly numeric entropy and aperture; pair_terms is work count not independent assertions",counts,shells,maxApertureError};
})();
console.log(JSON.stringify(receipt,null,2));
