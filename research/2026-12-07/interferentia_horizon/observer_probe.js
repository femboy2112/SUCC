// Run: node observer_probe.js
function observerProbe(){
 const ok=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(x,m)=>((x%m)+m)%m;
 function fac(n,w,m){for(let p=2;p*p<=n;p++)while(n%p===0){m.set(p,(m.get(p)||0n)+w);n/=p}if(n>1)m.set(n,(m.get(n)||0n)+w)}
 function H(a){const N=a.reduce((s,v)=>s+v,0),m=new Map;fac(N,BigInt(N),m);for(const n of a)if(n)fac(n,-BigInt(n),m);return m}
 const plus=(a,b)=>{let m=new Map(a);for(const[p,c]of b)m.set(p,(m.get(p)||0n)+c);return m},minus=(a,b)=>plus(a,new Map([...b].map(([p,c])=>[p,-c]))),same=(a,b)=>[...new Set([...a.keys(),...b.keys()])].every(p=>(a.get(p)||0n)===(b.get(p)||0n));
 let horizon=0,kl=0,stationary=0,shift=0,positive=0,cyclo=0,sparse=0,norms=0;
 const controls=[];
 for(const kind of ["uniform","biased","lock","markov","mixture"]){
   const L=8,N=2**L,c=Array(N).fill(0);
   for(let i=0;i<N;i++){let a=Array.from({length:L},(_,j)=>(i>>(L-1-j))&1),v=1;if(kind==="biased")for(const x of a)v*=x?1:3;if(kind==="lock")v=a.every(x=>x===a[0])?1:0;if(kind==="markov")for(let j=1;j<L;j++)v*=a[j]===a[j-1]?3:1;if(kind==="mixture"){let p=1,q=1;for(const x of a){p*=x?1:3;q*=x?3:1}v=p+q}c[i]=v}
   let total=c.reduce((s,v)=>s+v,0);
   if(kind!=="lock"){ok(c.every(x=>x>0),"positive cylinders");positive++}
   function hist(start,len){let a=Array(2**len).fill(0);for(let i=0;i<N;i++)a[(i>>(L-start-len))%(2**len)]+=c[i];return a}
   for(let k=1;k<L;k++)for(let s=1;s+k<=L;s++){ok(hist(0,k).every((v,j)=>v===hist(s,k)[j]),"stationarity");stationary++}
   let rows=[],prev=0;
   for(let h=1;h<L;h++){
     const s=2**(L-h),Q=2**h,suff=hist(h,L-h),p=Array.from({length:N},(_,i)=>suff[i%s]);
     for(let j=0;j<s;j++){let z=0;for(let a=0;a<Q;a++)z+=p[a*s+j];ok(z===Q*suff[j],"same retained report");horizon++}
     let d=0n,D=new Map;
     for(let i=0;i<N;i++){d+=abs(BigInt(Q*c[i]-p[i]));if(c[i]){fac(c[i],BigInt(c[i]),D);fac(Q,BigInt(c[i]),D);fac(suff[i%s],-BigInt(c[i]),D)}}
     ok(same(D,plus(new Map([[2,BigInt(h*total)]]),minus(H(suff),H(c)))),"KL ledger");kl++;
     const tv=Number(d)/(2*Q*total);ok(tv+1e-15>=prev,"TV monotone display");prev=tv;
     for(let j=0;j<L-h;j++){let n=2**(L-h-j),u=Array(n).fill(0),v=Array(n).fill(0);for(let i=0;i<N;i++){u[i%n]+=Q*c[i];v[i%n]+=p[i]}ok(u.every((x,i)=>x===v[i]),"future shift equality");shift++}
     rows.push({hidden:h,tv,klBits:[...D].reduce((s,[p,v])=>s+Number(v)*Math.log2(p),0)/total})
   }
   controls.push({kind,rows});
 }
 function ph(z,k,c,m){k=Number(mod(BigInt(k),BigInt(m)));if(k>=m/2){k-=m/2;c=-c}z[k]+=c}
 for(const b of [2,4,16])for(const q of [2,4])for(const type of [0,1,2]){
   const a=Array.from({length:b*q},(_,j)=>BigInt(type===0?1:type===1?(j===0?b*q:0):1+(j*j+7*j)%5)),m=b*q;
   let E=0n;for(let v=0;v<q;v++){let s=0n,J=0n;for(let j=0;j<b;j++){let n=a[j*q+v];s+=n;J+=n*n}E+=BigInt(q)*(BigInt(b)*J-s*s)}
   let z=Array(b/2).fill(0n);
   for(let h=1;h<b;h++)for(let v=0;v<q;v++)for(let j=0;j<b;j++)for(let k=0;k<b;k++)ph(z,h*(j-k),BigInt(q)*a[j*q+v]*a[k*q+v],b);
   ok(z[0]===E&&z.slice(1).every(v=>v===0n),"exact branch sum");cyclo++;
   for(let h=1;h<b;h++){
     let direct=Array(m/2).fill(0n),trans=Array(m/2).fill(0n);
     for(let v=0;v<q;v++)for(let j=0;j<b;j++)for(let k=0;k<b;k++)ph(direct,h*q*(j-k),BigInt(q)*a[j*q+v]*a[k*q+v],m);
     for(let l=0;l<q;l++)for(let i=0;i<m;i++)for(let j=0;j<m;j++)ph(trans,h*q*(Math.floor(i/q)-Math.floor(j/q))+(h+b*l)*(i%q-j%q),a[i]*a[j],m);
     ok(direct.every((v,i)=>v===trans[i]),"exact twisted DFT");cyclo++;
   }
 }
 for(const b of [16n,65536n])for(const h of [1n,3n,8n,-5n]){
   let p=new Map([[0n,1n]]);
   for(let j=0;j<6;j++){let q=new Map,step=h*b**BigInt(j);for(const [x,c]of p)for(const [s,w]of [[0n,4n],[step,1n],[-step,1n]]){ok(!q.has(x+s),"dissociated signed digits");q.set(x+s,c*w);sparse++}p=q;ok([...p.values()].reduce((s,v)=>s+v*v,0n)===18n**BigInt(j+1),"Riesz coefficient norm");norms++;const ks=[...p.keys()].map(k=>h+b*k);ok(new Set(ks).size===ks.length&&ks.every(k=>mod(k-h,b)===0n),"primitive residue")}
 }
 return{horizon,kl,stationary,shift,positive,cyclo,sparse,norms,controls};
}
console.log(JSON.stringify(observerProbe(),null,2));
