// Run: node source_probe.js
function sourceProbe(){
 const ok=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(a,b)=>((a%b)+b)%b;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);ok(b!==0n,"den");if(b<0n){a=-a;b=-b}const g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],fmt=a=>a.map(String).join("/"),val=a=>Number(a[0])/Number(a[1]);
 function fac(n,w,z){for(let p=2;p*p<=n;p++)while(n%p===0){z.set(p,(z.get(p)||0n)+w);n/=p}if(n>1)z.set(n,(z.get(n)||0n)+w)}
 const plus=(a,b)=>{const z=new Map(a);for(const[p,c]of b)z.set(p,(z.get(p)||0n)+c);return z},minus=(a,b)=>plus(a,new Map([...b].map(([p,c])=>[p,-c]))),same=(a,b)=>[...new Set([...a.keys(),...b.keys()])].every(p=>(a.get(p)||0n)===(b.get(p)||0n));
 const sum=a=>[...a.values()].reduce((s,v)=>s+v,0);
 function ent(a,N){const z=new Map;fac(N,BigInt(N),z);for(const v of a.values())if(v)fac(v,-BigInt(v),z);return z}
 const display=(a,N)=>[...a].reduce((s,[p,c])=>s+Number(c)*Math.log2(p),0)/N;
 const b=16,Bs=[67,259,1021,2049],end=2*Bs.at(-1),M=end+40,lim=8*M,sv=new Uint8Array(lim+1);
 let L=1n;for(let p=3;p<=lim;p+=2)if(!sv[p]){for(let j=p*p;j<=lim;j+=2*p)sv[j]=1;let a=p;while(a*p<=lim)a*=p;L*=BigInt(a)}
 function force(n){let a=BigInt(n);return [120n*a*a-89n*a+16n,(2n*a-1n)*(4n*a-1n)*(8n*a-7n)*(8n*a-3n)]}
 let low=0n;for(let n=1;n<=M;n++){const [a,d]=force(n);low+=(a<<BigInt(4*(M-n)))/d}
 const width=BigInt(M+1),raw=[0n];let x=0n,frac=R(0),fraction=0;
 for(let n=1;n<=end;n++){
   const k=BigInt(n),a=8n*(L/(8n*k-7n))-L/(2n*k-1n)-2n*(L/(8n*k-3n))-L/(4n*k-1n);
   ok(a%2n===0n,"odd envelope");x=mod(16n*x+a/2n,L);raw.push(x);
   if(n<=128){const r=add(add(R(4,8*n-7),R(-2,8*n-4)),add(R(-1,8*n-3),R(-1,8*n-2)));ok(eq(r,R(...force(n))),"four taps");const f=add(mul(R(16),frac),r);frac=R(mod(f[0],f[1]),f[1]);ok(eq(frac,R(x,L)),"reduced replay");fraction+=2}
 }
 const truebin=(n,q)=>{const d=1n<<BigInt(4*(M-n)),z=low&(d-1n),a=BigInt(q)*z/d,c=BigInt(q)*(z+width)/d;return a===c?Number(a):null};
 function inv(a,m){let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"unit");return mod(x,m)}
 const inv16=inv(L,16n);
 let cuts=0,labels=0,unresolved=0,disagreed=0,projection=0,klchecks=0,incChecks=0,signChecks=0,holdouts=0,finiteBounds=0;
 function data(items,q){
   const joint=new Map,fu=new Map;
   for(const k of items){const v=k%q;joint.set(k,(joint.get(k)||0)+1);fu.set(v,(fu.get(v)||0)+1)}
   const d=new Map;let S=0n,A=0n;
   for(const[v,n]of fu)for(let a=0;a<b;a++){const key=a*q+v,z=b*(joint.get(key)||0)-n;if(z)d.set(key,z);S+=BigInt(z)**2n;A+=BigInt(Math.abs(z))}
   return{N:items.length,joint,fu,d,S,A,q}
 }
 function signed(f,t){let z=0n;for(const[k,d]of t.d)z+=BigInt(Math.sign(f.d.get(k)||0)*d);return R(z,b*t.N)}
 function ledger(t){let z=new Map,base=new Map;fac(b,BigInt(t.N),base);for(const[k,n]of t.joint){fac(b,BigInt(n),z);fac(n,BigInt(n),z);fac(t.fu.get(k%t.q),-BigInt(n),z)}
   const HJ=ent(t.joint,t.N),HF=ent(t.fu,t.N);ok(same(z,plus(base,minus(HF,HJ))),"exact conditional KL");klchecks++;return{z,HJ,HF}
 }
 const rows=[];
 for(const B of Bs){
   let prev=null,total=R(0);
   const lev=[];
   for(let j=0;j<=4;j++){
     const q=b**j,items=[];let diff=0,amb=0;
     for(let n=B;n<2*B;n++){
       const X=raw[n+1],a=16n*X/L,Y=16n*X%L,v=BigInt(q)*Y/L,key=Number(a)*q+Number(v);
       ok(a===mod(-Y*inv16,16n)&&BigInt(key)===BigInt(b*q)*X/L,"mixed place decoder");cuts++;
       const c=truebin(n+1,b*q);if(c===null){amb++;unresolved++}else {labels++;if(c!==key){diff++;disagreed++}}items.push(key)
     }
     const t=data(items,q),delta=R(t.A,2n*BigInt(b*B)),E=R(BigInt(q)*t.S,BigInt(b*B*B));
     ok(t.N===B&&sum(t.fu)===B&&delta[0]*16n<=15n*delta[1],"mass and TV bound");finiteBounds++;
     ok(eq(signed(t,t),mul(R(2),delta)),"optimal signed dual test");signChecks++;
     const h=ledger(t);
     if(prev){
       ok(delta[0]*prev.delta[1]>=prev.delta[0]*delta[1],"TV refinement");
       const parent=new Map;
       for(const[k,d]of t.d){const a=Math.floor(k/q),v=Math.floor((k%q)/b),key=a*prev.q+v;parent.set(key,(parent.get(key)||0)+d)}
       for(const key of new Set([...parent.keys(),...prev.d.keys()]))ok((parent.get(key)||0)===(prev.d.get(key)||0),"exact projection");
       let ss=0n;
       for(const[v]of prev.fu)for(let a=0;a<b;a++){const D=prev.d.get(a*prev.q+v)||0;for(let k=0;k<b;k++){const x=t.d.get(a*q+b*v+k)||0;ss+=BigInt(b*x-D)**2n}}
       const gap=R(BigInt(prev.q)*ss,BigInt(b*b*B*B));
       ok(eq(E,add(prev.E,gap))&&gap[0]>=0n,"exact Pythagorean dual volume");projection++;
       const deltaH=minus(h.z,prev.h.z),I=minus(plus(prev.h.HJ,h.HF),plus(prev.h.HF,h.HJ));ok(same(deltaH,I),"nested conditional mutual information");incChecks++;
     }
     const split=Math.floor(B/2),train=data(items.slice(0,split),q),test=data(items.slice(split),q);
     const s=signed(train,test);ok(abs(s[0])*2n*delta[1]<=4n*s[1]*delta[1],"bounded signed score");holdouts++;
     total=add(total,mul(R(1,2n**BigInt(j+1)),delta));
     lev.push({j,q,delta:fmt(delta),TVdisplay:val(delta),energy:fmt(E),energyDisplay:val(E),KLbitsDisplay:display(h.z,B),holdoutSigned:fmt(s),holdoutDisplay:val(s),rawCompletedDifferences:diff,ambiguous:amb,occupiedFuture:t.fu.size});
     prev={...t,delta,E,h}
   }
   const tail=R(15,16*32);
   rows.push({B,truncatedCompass:fmt(total),truncatedDisplay:val(total),tailBound:fmt(tail),levels:lev});
 }
 return{sourceTerms:M,envelopeBits:L.toString(2).length,fraction,cuts,labels,unresolved,disagreed,projection,klchecks,incChecks,signChecks,holdouts,finiteBounds,rows};
}
console.log(JSON.stringify(sourceProbe(),null,2));
