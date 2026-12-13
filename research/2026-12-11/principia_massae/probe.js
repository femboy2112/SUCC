"use strict";
function probe(){
 let exact=0,numerical=0,maxResidual=0;
 const ck=(v,m)=>{if(!v)throw Error(m);exact++},near=(a,b,t,m)=>{let e=Math.abs(a-b);if(!Number.isFinite(e)||e>t)throw Error(m+" "+e+" "+a+" "+b);numerical++;maxResidual=Math.max(maxResidual,e)};
 const abs=x=>x<0n?-x:x,mod=(a,b)=>(a%b+b)%b;
 function gcd(a,b){while(b)[a,b]=[b,a%b];return abs(a)}
 const F=(a,b=1n)=>{if(!b)throw Error("zero");if(b<0n){a=-a;b=-b}let d=gcd(a,b);return[a/d,b/d]},add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],le=(a,b)=>a[0]*b[1]<=b[0]*a[1],fr=a=>F(mod(a[0],a[1]),a[1]),str=a=>a.join("/"),lcm=(a,b)=>a/gcd(a,b)*b,z=F(0n),one=F(1n),sum=a=>a.reduce(add,z),sq=a=>mul(a,a);
 function number(a){let sign=a[0]<0n?-1:1;return sign*Number(abs(a[0])*10n**18n/a[1])/1e18}
 const N=1023,b=16n;let x=z,U=z,H=1n,V=[z],raw=[z],hs=[1n];
 for(let j=1;j<=N;j++){let n=BigInt(j),r=z;for(let [a,d] of [[4n,8n*n-7n],[-2n,8n*n-4n],[-1n,8n*n-3n],[-1n,8n*n-2n]])r=add(r,F(a,d));x=fr(add(mul(F(b),x),r));if(j<=64){U=add(mul(F(b),U),r);ck(eq(fr(U),x),"literal unwrapped replay")}H=lcm(lcm(H,3n),2n*n-1n);hs.push(H);raw.push(x);V.push(F(H*x[0]/x[1],H))}
 function K(x,y){let d=fr(sub(x,y));if(!le(d,F(1n,2n)))d=sub(one,d);let t=sub(one,mul(F(b),d));return sub(t[0]>0n?t:z,F(1n,b))}
 function graph(N){let L=Array.from({length:N},()=>Array(N).fill(0n));function edge(a,b){a--;b--;L[a][a]++;L[b][b]++;L[a][b]--;L[b][a]--}for(let i=1;i<N;i++)edge(i,i+1);for(let i=1;i<=N;i++)for(let d=2;i*d<=N;d++)edge(i,i*d);return L}
 function inverse(A){let n=A.length,M=A.map((r,i)=>[...r.map(x=>F(x)),...Array.from({length:n},(_,j)=>F(i===j?1n:0n))]);for(let i=0;i<n;i++){let p=M.findIndex((r,j)=>j>=i&&r[i][0]!==0n);if(p<0)throw Error("singular");[M[i],M[p]]=[M[p],M[i]];let d=M[i][i];M[i]=M[i].map(x=>div(x,d));for(let j=0;j<n;j++)if(i!==j&&M[j][i][0]){let c=M[j][i];M[j]=M[j].map((x,k)=>sub(x,mul(c,M[i][k])))}}let R=M.map(r=>r.slice(n));for(let i=0;i<n;i++)for(let j=0;j<n;j++)ck(eq(sum(A[i].map((x,k)=>mul(F(x),R[k][j]))),F(i===j?1n:0n)),"rational inverse");return R}
 const mass=[];
 for(let B of [2,4,8,16]){let n=2*B-1,L=graph(n),R=inverse(L.map((row,i)=>row.map((v,j)=>BigInt(B)*v+(i===j?1n:0n)))),R2=R.map((row,i)=>R[0].map((_,j)=>sum(row.map((x,k)=>mul(x,R[k][j])))));for(let i=0;i<n;i++)ck(eq(sum(R[i]),one)&&eq(sum(R2[i]),one),"preserved uniform mode");
  for(let [kind,v] of [["actual",V.slice(B,2*B)],["lock",Array(B).fill(z)],["balanced",Array.from({length:B},(_,i)=>F(BigInt(i),BigInt(B)))]]){let p=z,d1=z,d2=z;for(let i=0;i<B;i++)for(let j=0;j<B;j++){let k=K(v[i],v[j]);p=add(p,k);d1=add(d1,mul(R[B-1+i][B-1+j],k));d2=add(d2,mul(R2[B-1+i][B-1+j],k))}
   p=div(p,F(BigInt(B*B)));d1=mul(d1,F(BigInt(n),BigInt(B*B)));d2=mul(d2,F(BigInt(n),BigInt(B*B)));let bound=F(15n*BigInt(n),16n*BigInt(B*(B+1)*(B+1)));ck(le(p,d2)&&le(d2,add(p,bound))&&le(d2,d1),"mass bracket");mass.push({B,kind,p:number(p),drag:number(d1),normalizedMass:number(d2),mass:number(mul(F(BigInt(B)),d2)),errorBound:number(bound),exactP:str(p),exactNormalizedMass:str(d2)})
  }
 }
 const phase=a=>Number(mod(a[0],a[1])*(2n**53n)/a[1])/2**53;
 function power(v,k){let R=0,I=0;for(let a of v){let t=2*Math.PI*phase(mul(F(k),a));R+=Math.cos(t);I+=Math.sin(t)}return (R*R+I*I)/(v.length*v.length)}
 const h2=p=>p<=0||p>=1?0:-p*Math.log(p)-(1-p)*Math.log1p(-p);
 const entropy=a=>-a.reduce((s,v)=>s+(v>0?v*Math.log(v):0),0);
 let tape="";for(let i=1;tape.length<N+48;i++)tape+=i.toString(16);const cham=Array.from({length:N+1},(_,i)=>F(BigInt("0x"+tape.slice(i,i+24)),b**24n));
 const rows=[],wordRows=[];
 for(let B of [16,32,64,128,256,512]){let L=Math.floor(Math.log(B)/Math.log(16)+1e-12),H=Math.round(Math.log2(B));let delta=1/(8*B+1)**2+number(F(1n,hs[B]))+1e-18;
  for(let [kind,v,d] of [["actual",V.slice(B,2*B),delta],["lock",Array(B).fill(z),0],["Champernowne",cham.slice(B,2*B),16**-24]]){
   let D=0,E=0,S=0,depth=0,seen=new Set,layer=Array(L).fill(0),ent=Array(L).fill(0);
   for(let h=1;h<=H;h++)if(h%16){let a=power(v,BigInt(h));D+=2**-h*a;for(let r=0;r<L;r++){let k=BigInt(h)*16n**BigInt(r);ck(!seen.has(k),"distinct mode");seen.add(k);let val=power(v,k),p=2**-h*val;layer[r]+=p;ent[r]+=h2(p);near(Math.max(0,Math.abs(val-a)-2*(2*r/B+2*Math.PI*h*(16**r+1)*d)),0,2e-12,"tower bound");}}
   for(let r=0;r<L;r++){E+=layer[r];S+=ent[r];if(E<=.25&&S<=1)depth=r+1}
   let err=2*L*(L-1)/B+8*Math.PI*d*((16**L-1)/15+L);near(Math.max(0,Math.abs(E-L*D)-err),0,2e-12,"aggregate tower");
   let dist=[1],variance=0;
   for(let h=1;h<=H;h++)if(h%16)for(let r=0;r<L;r++){let p=2**-h*power(v,BigInt(h)*16n**BigInt(r));variance+=p*(1-p);let a=Array(dist.length+1).fill(0);for(let i=0;i<dist.length;i++){a[i]+=dist[i]*(1-p);a[i+1]+=dist[i]*p}dist=a}
   near(dist.reduce((s,p)=>s+p,0),1,1e-12,"count normalization");near(dist.reduce((s,p,i)=>s+i*p,0),E,1e-12,"count mean");near(dist.reduce((s,p,i)=>s+(i-E)**2*p,0),variance,1e-12,"count variance");
   rows.push({B,kind,L,H,bank:seen.size,D,E,S,depth,layer,entropyLayer:ent,transportBound:err,probCountAtMost1:dist[0]+(dist[1]||0)})
  }
  for(let k=1;k<=L;k++){let R=b**BigInt(k),count=new Map,ambiguous=0;for(let n=B;n<2*B;n++){let lo=mul(F(R),raw[n]),hi=mul(F(R),add(raw[n],F(1n,BigInt(8*n+1)**2n)));let a=lo[0]/lo[1],c=hi[0]/hi[1];if(a!==c){ambiguous++;continue}let key=String(a%R);count.set(key,(count.get(key)||0)+1)}
   ck([...count.values()].reduce((a,b)=>a+b,0)+ambiguous===B,"word enclosure counts");let defect=ambiguous?null:k*Math.log(16)-entropy([...count.values()].map(c=>c/B));wordRows.push({B,k,ambiguous,certified:B-ambiguous,defect,counts:[...count]})
  }
 }
 let entropyLedger=[];for(let k=0;k<=3;k++){let counts=new Map;for(let w=0;w<4096;w++){let a=Math.floor(w/16**(3-k));counts.set(a,(counts.get(a)||0)+1)}ck(counts.size===16**k&&[...counts.values()].every(n=>n===16**(3-k)),"conditional fiber sizes");let O=entropy([...counts.values()].map(n=>n/4096)),C=Math.log(16**(3-k));near(O+C,Math.log(4096),1e-12,"closed conditional entropy");entropyLedger.push({k,O,C})}
 let period=[];for(let k=1;k<=8;k++){let words=new Set(Array.from({length:16},(_,i)=>Array.from({length:k},(_,j)=>(i+j)%16).join(",")));ck(words.size===16,"periodic joint support");period.push({k,entropy:Math.log(16),defect:(k-1)*Math.log(16)})}
 let inertia=[];for(let j=1;j<=12;j++){let d=[F(BigInt(j),3n),F(2n,5n)],M=add(one,sum(d.map(sq))),v=F(1n,2n),qdot=d.map(x=>mul(x,v)),p=add(v,sum(d.map((x,i)=>mul(x,qdot[i])))),e=mul(F(1n,2n),add(sq(v),sum(qdot.map(sq))));ck(eq(p,mul(M,v))&&eq(e,mul(F(1n,2n),mul(M,sq(v)))),"exact dressed branch");inertia.push({j,mass:number(M),P:number(p),energy:number(e)})}
 const rindler=[];for(let a of [0,.5,1,2])for(let j of [0,1,2,4,8]){let r=2**(-j),nm=r**(1-a),allowed=nm<=2,v=allowed?Math.sqrt(1-(nm/2)**2):null;rindler.push({a,r,nm,allowed,v});if(v!==null)near(v*v+(nm/2)**2,1,1e-14,"lapse shell")}
 return {exactAssertions:exact,numericalComparisons:numerical,maxResidual,mass,rows,wordRows,entropyLedger,period,inertia,rindler,scope:"Exact rational source and graph inverse checks; finite phasors, entropy, count and analytic orbit evaluations. No physical trajectory or asymptotic selected estimate."}
}
console.log(JSON.stringify(probe(),null,2));
