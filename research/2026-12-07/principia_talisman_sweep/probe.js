// Run: node probe.js. Exact source, centered primitive pair kernel and near-block range sums.
function probe(){
  const ck=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(x,m)=>((x%m)+m)%m;
  function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
  const lcm=(a,b)=>a/gcd(a,b)*b,fmt=(a,b)=>{let g=gcd(a,b);return `${a/g}/${b/g}`};
  const cmp=(a,b)=>a<b?-1:a>b?1:0,b=16,qs=[1,16,256],Bs=[31,67,259,1021,2049],end=2*Bs.at(-1)-1,sv=new Uint8Array(8*end+1);
  let D=1n;
  for(let p=3;p<=8*end;p+=2)if(!sv[p]){for(let j=p*p;j<=8*end;j+=2*p)sv[j]=1;let v=p;while(v*p<=8*end)v*=p;D*=BigInt(v)}
  let x=0n,H=1n;const X=[0n],C=[0n],HH=[1n];
  let recurrence=0,anchor=0,queries=0,updates=0,brutes=0,integrals=0,transport=0,grade=0;
  for(let n=1;n<=end;n++){
    let t=BigInt(n),a=8n*t-7n,h=2n*t-1n,g=lcm(3n,h);
    const z=8n*(D/a)-D/h-2n*(D/(8n*t-3n))-D/(4n*t-1n);
    ck(z%2n===0n,"integer original injection");
    const P=z/2n, numerator=120n*t*t-89n*t+16n,den=h*(4n*t-1n)*a*(8n*t-3n);
    ck(P*den===D*numerator,"factored original source");recurrence++;
    x=mod(16n*x+P,D);H=lcm(H,g);ck(D%H===0n,"history envelope");
    const v=(x*H/D)*(D/H);ck(v<=x&&(x-v)*H<D,"cofactor anchor");anchor++;
    X.push(x);C.push(v);HH.push(H)
  }
  function lower(a,x){let l=0,r=a.length;while(l<r){let m=(l+r)>>1;if(a[m]<x)l=m+1;else r=m}return l}
  function upper(a,x){let l=0,r=a.length;while(l<r){let m=(l+r)>>1;if(a[m]<=x)l=m+1;else r=m}return l}
  // Return D-scaled sums of F_m over all pairs and near-block pairs.
  function sweep(xs,bs,K,den,ms){
    let N=xs.length,us=[...new Set(xs)].sort(cmp);
    const coords=[...us.map(t=>t-den),...us,...us.map(t=>t+den)],L=coords.length,U=us.length;
    const ids=xs.map(t=>lower(us,t));
    const T=new Int32Array(L+1),S=Array(L+1).fill(0n);
    const add=(i,c)=>{const y=coords[i]*BigInt(c);for(let j=i+1;j<=L;j+=j&-j){T[j]+=c;S[j]+=y;updates++}};
    let active=0;
    function tick(n,c){const i=ids[n];add(i,c);add(i+U,c);add(i+2*U,c);active+=c}
    function prefix(i){let c=0,s=0n;for(let j=i;j>0;j-=j&-j){c+=T[j];s+=S[j]}return[c,s]}
    function range(l,r){let a=prefix(lower(coords,l)),z=prefix(upper(coords,r));return[z[0]-a[0],z[1]-a[1]]}
    const out=Array(ms.length).fill(0n);
    function evalAt(n){
      let x=xs[n];
      for(let j=0;j<ms.length;j++){
        let m=BigInt(ms[j]);if(m===1n){out[j]+=den*BigInt(active);continue}
        const R=(den-1n)/m;
        const [c,s]=range(x,x+R);
        const [d,t]=R>0n?range(x-R,x-1n):[0,0n];
        out[j]+=m*(den*BigInt(c+d)-m*(s-x*BigInt(c)+x*BigInt(d)-t));
        queries++;
      }
    }
    let lo=0,hi=-1;
    for(let i=0;i<bs.length;i++){
      while(hi<Math.min(bs.length-1,i+K)){hi++;for(let n=bs[hi][0];n<bs[hi][1];n++)tick(n,1)}
      while(lo<Math.max(0,i-K)){for(let n=bs[lo][0];n<bs[lo][1];n++)tick(n,-1);lo++}
      for(let n=bs[i][0];n<bs[i][1];n++)evalAt(n)
    }
    return out
  }
  function brute(xs,labels,K,den,m){let ans=0n,mm=BigInt(m);for(let i=0;i<xs.length;i++)for(let j=0;j<xs.length;j++)if(Math.abs(labels[i]-labels[j])<=K){
    let d=abs(xs[i]-xs[j]);if(d>den-d)d=den-d;
    const z=den-mm*d;ans+=m===1?den:z>0n?mm*z:0n;
  }return ans}
  function integral(xs,labels,K,den,m){
    let mm=BigInt(m),N=xs.length,scaled=xs.map(x=>mm*x),events=[0n,den];
    for(const a of scaled)if(a%den!==0n)events.push(den-a%den);
    let e=[...new Set(events)].sort(cmp),z=0n;
    for(let i=0;i+1<e.length;i++){
      let a=scaled.map(x=>Number((x+e[i])/den%mm)),c=0;
      for(let n=0;n<N;n++)for(let j=0;j<N;j++)if(a[n]===a[j]&&Math.abs(labels[n]-labels[j])<=K)c++;
      z+=mm*BigInt(c)*(e[i+1]-e[i]);
    }return z
  }
  function test(xs,bs,den,K,ms,verify){
    let N=xs.length,labels=[];for(let i=0;i<bs.length;i++)for(let n=bs[i][0];n<bs[i][1];n++)labels[n]=i;
    const full=sweep(xs,bs,bs.length,den,ms),near=sweep(xs,bs,K,den,ms);
    if(verify)for(let i=0;i<ms.length;i++){
      ck(full[i]===brute(xs,labels,bs.length,den,ms[i])&&near[i]===brute(xs,labels,K,den,ms[i]),"sweep brute agreement");brutes+=2;
      ck(full[i]===integral(xs,labels,bs.length,den,ms[i])&&near[i]===integral(xs,labels,K,den,ms[i]),"independent origin event integral");integrals+=2;
    }return{full,near}
  }
  function calc(xs,bs,den,K,verify){
    const a=test(xs,bs,den,K,qs.map(q=>b*q),verify);
    const y=xs.map(x=>mod(BigInt(b)*x,den));
    const c=test(y,bs,den,K,qs,verify);
    return qs.map((q,i)=>({full:a.full[i]-c.full[i],near:a.near[i]-c.near[i],far:a.full[i]-c.full[i]-a.near[i]+c.near[i]}))
  }
  let controls=0;
  for(const [den,xs] of [[16n,Array.from({length:16},(_,i)=>BigInt(i))],[101n,[0n,0n,0n,0n]],[101n,[0n,0n,1n,6n,50n,100n]],[32n,[0n,2n,4n,16n,18n,30n]]]){
    let bs=xs.map((_,i)=>[i,i+1]),a=calc(xs,bs,den,1,true);
    ck(a.every(x=>x.full>=0n),"nonnegative primitive");
    if(den===16n)ck(a.every(x=>x.full===0n),"full translate bank primitive null");
    if(xs.every(x=>x===xs[0]))for(let i=0;i<a.length;i++)ck(a[i].full===den*BigInt(xs.length**2*(b-1)*qs[i]),"locked energy");
    controls++;
  }
  const rows=[];
  for(const B of Bs){
    let starts=[0];for(let n=B+1;n<2*B;n++)if(!sv[2*n-1])starts.push(n-B);starts.push(B);
    const bs=starts.slice(0,-1).map((x,i)=>[x,starts[i+1]]),M=Math.max(...bs.map(a=>a[1]-a[0])),K=Math.floor(B**.2);
    const v=calc(C.slice(B,2*B),bs,D,K,B<=67);
    const x=calc(X.slice(B,2*B),bs,D,K,B<=67);
    const norm=D*BigInt(B)**2n;
    for(let i=0;i<qs.length;i++){
      const q=qs[i],a=v[i],r=x[i];
      ck(a.full>=0n&&r.full>=0n,"full primitive positive");
      ck(abs(a.near)<=D*BigInt(B*(2*K+1)*M*(b-1)*q),"paid near mask");
      for(const type of ["full","near","far"]){
        ck(abs(a[type]-r[type])*HH[B]<=D*BigInt(2*(b*b+b)*q*q)*BigInt(B)**2n,"transport budget");transport++
      }
      if(i>0){ck(a.full>=v[i-1].full&&r.full>=x[i-1].full,"nested origin averaged innovation");grade++}
      ck(a.full===a.near+a.far,"signed telescope");
      // Exact fraction lengths retained; report decimal with integer rounding (not unsafe BigInt -> Number).
      const disp=z=>Number(z*1000000000n/norm)/1e9;
      rows.push({B,q,blocks:bs.length,M,K,cofactor:disp(a.full),near:disp(a.near),far:disp(a.far),raw:disp(r.full),exactFullNumeratorBits:abs(a.full).toString(2).length,transportDiffNumeratorBits:abs(a.full-r.full).toString(2).length,scope:q>B?"finite-only":"finite calibration"})
    }
  }
  return{sourceTerms:end,denominatorBits:D.toString(2).length,recurrence,anchor,queries,updates,brutes,integrals,transport,grade,controls,rows}
}
console.log(JSON.stringify(probe(),null,2));
