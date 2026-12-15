// Standalone Node.js; exact BigInt checks and separate numerical Fourier diagnostics.
function probe(){
  const W=[[1,4],[4,-2],[5,-1],[6,-1]], C={};
  const ck=(s,b)=>{if(!b)throw Error(s);C[s]=(C[s]||0)+1};
  const mod=(x,q)=>((x%q)+q)%q;
  function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a}
  function inv(a,q){if(q===1n)return 0n;let x=mod(a,q),y=q,u=1n,v=0n;while(y){let k=x/y;[x,y]=[y,x-k*y];[u,v]=[v,u-k*v]}if(x!==1n)throw Error("nonunit");return mod(u,q)}
  function pow(a,b,q){if(b<0n){a=inv(a,q);b=-b}let z=1n%q;a=mod(a,q);while(b){if(b&1n)z=z*a%q;a=a*a%q;b>>=1n}return z}
  function vp(a,p){if(a===0n)return Infinity;let k=0;while(a%p===0n){a/=p;k++}return k}
  function fl(x,p){let k=0,q=1n;while(q*p<=x){q*=p;k++}return k}
  const pwr=(p,k)=>p**BigInt(k);
  function frac(a,b=1n){if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]}
  function add(x,y){return frac(x[0]*y[1]+y[0]*x[1],x[1]*y[1])}
  function mul(x,a,b=1n){return frac(x[0]*a,x[1]*b)}
  function sub(x,y){return add(x,mul(y,-1n))}
  function cmp(x,y){return x[0]*y[1]-y[0]*x[1]}
  function floor(x){let z=x[0]/x[1];if(x[0]<0n&&x[0]%x[1])z--;return z}
  function f(n){return W.reduce((a,[r,w])=>add(a,frac(BigInt(w),BigInt(8*n+r))),[0n,1n])}
  function primary(x,p,K){let v=vp(x[1],p);if(!v)return 0n;if(v>K)throw Error("cap");let q=pwr(p,v);return mod(x[0]*inv(x[1]/q,q),q)*pwr(p,K-v)}
  function kick(n,p,K,lo=1,hi=K){let s=0n;for(let [r,w] of W){let d=BigInt(8*n+r),v=vp(d,p);if(v<lo||v>hi)continue;let q=pwr(p,v);s+=BigInt(w)*inv(d/q,q)*pwr(p,K-v)}return mod(s,pwr(p,K))}
  function table(p,c,K){let q=pwr(p,c),scale=pwr(p,c-1),x=0n,arr=[];for(let m=1n;m<p*scale;m++){let r=Number(mod(m*pwr(p,K-c+1),8n)),w=W.find(z=>z[0]===r)?.[1]||0;if(w){let v=vp(m,p),u=m/pwr(p,v),t=mod(BigInt(r)*inv(8n,scale),scale);x=mod(x+BigInt(w)*pwr(p,c-1-v)*inv(u,q)*pow(16n,t,q),q)}if(m>=scale)arr.push(Number(x))}return arr}
  const t3=[[19,19,19,13,4,13,13,13,4,4,4,22,19,10,10,10,19,19],[3,21,12,6,6,6,18,18,18,22,4,22,22,22,4,4,4,13]],t5=[4,4,4,1];
  for(let K=4;K<=22;K++){ck("conductor_tables",JSON.stringify(table(3n,3,K))===JSON.stringify(t3[K%2]));ck("conductor_tables",JSON.stringify(table(5n,1,K))===JSON.stringify(t5))}
  let A=[0n,1n],oldq=[0n,1n],G=[0n,1n];const ps=[3n,5n,7n],K=ps.map(p=>fl(8n*128n+6n,p)),state=ps.map(()=>0n);
  for(let n=0;n<=128;n++){
    A=add(mul(A,16n),f(n));ck("odd_source",f(n)[1]%2n===1n);ck("odd_shadow",A[1]%2n===1n);
    for(let i=0;i<ps.length;i++){let p=ps[i];state[i]=mod(16n*state[i]+kick(n,p,K[i]),pwr(p,K[i]));ck("rational_vs_primary",state[i]===primary(A,p,K[i]))}
    if(n<=40){let L=n+4,scale=16n**BigInt(L),tr=sub(A,[3n*16n**BigInt(n),1n]);for(let j=1;j<=L;j++)tr=add(tr,mul(f(n+j),1n,16n**BigInt(j)));let q=frac(floor(mul(tr,scale)),scale),g=add(sub(f(n),q),mul(oldq,16n));G=add(mul(G,16n),g);ck("value3_telescopes",cmp(G,sub(A,q))===0n);ck("value3_positive",g[0]>0n);for(let i=0;i<ps.length;i++)ck("value3_same_odd",primary(G,ps[i],K[i])===state[i]);oldq=q;}
  }
  for(let p of [3n,5n])for(let l=1;l<=3;l++){let P=Number(pwr(p,2*l)),q=pwr(p,l),s=0n,first=[];for(let n=0;n<2*P;n++){let k=kick(n,p,l,1,l);s=mod(16n*s+k,q);if(n<P)first.push([k,s]);else{ck("low_kick_period",k===first[n-P][0]);ck("low_shadow_period",s===first[n-P][1])}if(n===P-1)ck("low_period_closure",s===0n)}}
  let diagnostics=[];
  for(let N of [4096,32768,200000]){
    let pset=[3n,5n,7n], ks=pset.map(p=>fl(BigInt(8*N+6),p)), qs=pset.map((p,i)=>pwr(p,ks[i])), ss=pset.map(()=>0n);
    let hset=[[1,1,0],[1,-1,0],[2,1,0],[1,0,1],[1,0,-1],[0,1,1],[0,1,-1],[1,1,1],[1,-1,1]];
    let acc=hset.map(()=>[0,0]),acc2=hset.map(()=>[0,0]),top=pset.slice(0,2).map(()=>0n),low=pset.slice(0,2).map(()=>0n),js=ks.slice(0,2).map(k=>Math.min(k,4)),ells=ks.slice(0,2).map(k=>Math.min(2,k-4)),cuts=0;
    let Q=pset.slice(0,2).map((p,i)=>pwr(p,js[i])),S=pset.slice(0,2).reduce((s,p,i)=>s*pwr(p,Math.ceil(ks[i]/5)),1n);
    for(let n=0;n<N;n++){
      for(let i=0;i<3;i++){let p=pset[i],k=ks[i],q=qs[i];ss[i]=mod(16n*ss[i]+kick(n,p,k),q);
        if(i<2){let hkick=kick(n,p,k,k-js[i]+1,k);if(hkick)cuts++;
          top[i]=mod(16n*top[i]+hkick,q);low[i]=mod(16n*low[i]+kick(n,p,k,1,ells[i]),q);
          ck("full_projection_equals_high",mod(ss[i]-top[i],Q[i])===0n);
          let localK=fl(BigInt(8*n+6),p);if(localK>=4){let normalized=mod(ss[i]/pwr(p,k-localK)*pow(16n,-BigInt(n),pwr(p,i===0?3:1)),pwr(p,i===0?3:1));
            let c=i===0?3:1,scale=pwr(p,c-1),m=Number(BigInt(8*n+6)/pwr(p,localK-c+1)-scale);ck("literal_conductor_table",normalized===BigInt(i===0?t3[localK%2][m]:t5[m]));ck("conductor_bound",vp(ss[i],p)<=k-localK+(i===0?2:0));}
          if(n%997===0){let a=pow(16n,S,q),b=mod(a-1n,q);for(let t=0;t<=8;t++){let sum=0n,comb=1n;for(let j=0;j<=4;j++){if(j>0)comb=comb*BigInt(t-j+1)/BigInt(j);sum+=comb*pow(b,BigInt(j),q)}ck("quartic_clock",mod(sum,q)===pow(a,BigInt(t),q))}}
        }}
      let phase=ss.map((x,i)=>Number(x)/Number(qs[i]));for(let i=0;i<hset.length;i++){let z=2*Math.PI*hset[i].reduce((s,h,j)=>s+h*phase[j],0),a=Math.cos(z),b=Math.sin(z);acc[i][0]+=a;acc[i][1]+=b;if(n>=Math.floor(N/2)){acc2[i][0]+=a;acc2[i][1]+=b}}
    }
    diagnostics.push({N,cap:ks,frequencies:hset,full_prefix:acc.map(z=>Math.hypot(...z)/N),full_last_half:acc2.map(z=>Math.hypot(...z)/(N-Math.floor(N/2))),high_kick_events:cuts,scope:"full kicked primary shadows, floating Fourier diagnostics only"});
  }
  function order(a,p){let z=a%p,d=1;while(z!==1n){z=z*a%p;d++}return BigInt(d)}
  const lcm=(a,b)=>a/gcd(a,b)*b;
  for(let set of [[3n,5n],[3n,5n,7n],[3n,5n,7n,11n]]){
    let js=set.map(p=>p<=5n?3:2),q=set.map((p,i)=>pwr(p,js[i])),D=set.reduce((a,p)=>lcm(a,order(16n,p)),1n);
    let s=set.map(p=>vp(16n**order(16n,p)-1n,p)+vp(D,p)),periods=set.map((p,i)=>pwr(p,Math.max(0,js[i]-s[i]))),L=periods.reduce((a,b)=>a*b,1n);
    let kappa=q.map(v=>(v-1n)/2n),start=q.reduce((a,b)=>a>b?a:b,0n);
    for(let d=0n;d<D;d++){let seen=new Set(),marg=set.map(()=>new Set());for(let t=0n;t<L;t++){let n=start+d+D*t;let a=set.map((p,i)=>mod(-inv(2n,q[i])*pow(16n,n-kappa[i],q[i]),q[i]));seen.add(a.join(","));for(let i=0;i<set.length;i++)marg[i].add(a[i].toString())}ck("joint_CRT_grid",BigInt(seen.size)===L);for(let i=0;i<set.length;i++)ck("conditional_grid_size",BigInt(marg[i].size)===periods[i]);}
  }
  const N0=64,N1=128;
  function isprime(n){if(n<2)return false;for(let j=2;j*j<=n;j++)if(n%j===0)return false;return true}
  const raw=[];let T=[0n,1n];for(let n=0;n<=N1+24;n++){T=add(mul(T,16n),f(n));raw.push(T)}
  const alpha=mul(raw[N0+8],1n,16n**BigInt(N0+8));
  let prev=[0n,1n],E=raw[N0-1];
  for(let n=N0;n<=N1;n++){
    let chosen=[];for(let p=5*n+1;p<=6*n;p++)if((p%8===1||p%8===5)&&isprime(p)){chosen.push(BigInt(p));if(chosen.length===3)break}ck("odd_feedback_three_primes",chosen.length===3);
    let M=chosen.reduce((a,b)=>a*b,1n),approx=sub(mul(raw[n+20],1n,16n**20n),mul(alpha,16n**BigInt(n))),q=frac(floor(mul(approx,M)),M);
    let g=add(sub(f(n),q),mul(prev,16n));E=add(mul(E,16n),g);
    ck("odd_feedback_positive",g[0]>0n);ck("odd_feedback_odd",g[1]%2n===1n);ck("odd_feedback_telescopes",cmp(E,sub(raw[n],q))===0n);
    ck("odd_feedback_source_lcm",raw[n][1]%q[1]===0n);
    for(let p of [3n,5n,7n,11n,13n]){let cap=fl(BigInt(8*n+6),p);ck("odd_feedback_small_preserved",primary(E,p,cap)===primary(raw[n],p,cap))}
    prev=q;
  }
  for(let q of [2,3,5,16])for(let a=0;a<q;a++)for(let b=0;b<q;b++)for(let c=0;c<=1;c++){let z=(a+b+c)%q;ck("carry_inverse",(z-a-c+2*q)%q===b)}
  return {checks:C,total:Object.values(C).reduce((a,b)=>a+b,0),diagnostics,scope:"BigInt rational and modular identities exact; Fourier diagnostics floating; no full primary equidistribution proof"};
}
console.log(JSON.stringify(probe(),null,2));
