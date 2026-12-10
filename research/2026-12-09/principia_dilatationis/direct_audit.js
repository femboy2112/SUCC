"use strict";
function directAudit(){
 const abs=a=>a<0n?-a:a,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a||1n};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let d=gcd(a,b);return [a/d,b/d]},add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),eq=(a,b,m)=>check(a[0]===b[0]&&a[1]===b[1],m),mod=(a,m)=>(a%m+m)%m,check=(a,m)=>{if(!a)throw Error(m)};
 const inv=(a,m)=>{if(m===1n)return 0n;let b=m,x=1n,y=0n;a=mod(a,m);while(b){let q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}check(a===1n,"inverse");return mod(x,m)},red=(a,p)=>mod(a[0]*inv(a[1],p),p),pow=n=>16n**BigInt(n),phase=a=>Number(mod(a[0],a[1])*1000000000000000n/a[1])/1e15;
 const gp=n=>[[60,8*n-7],[-30,8*n-4],[-15,8*n-3],[-15,8*n-2]].map(([a,b])=>Q(a,b)).reduce(add,Q(0)),gm=n=>[[-60,8*n-6],[-30,8*n-5],[-30,8*n-4],[15,2*(8*n-1)]].map(([a,b])=>Q(a,b)).reduce(add,Q(0));
 const ps=[];for(let p=2;p<=251;p++){let ok=true;for(let d=2;d*d<=p;d++)if(p%d===0){ok=false;break;}if(ok)ps.push(p);}
 let R=[Q(0)],Rn=[Q(0)],C=[Q(0)],Cn=[Q(0)],steps=0,extract=0,curved=0,grid=0,condition=0,mutation=0;
 for(let n=1;n<=1024;n++){R.push(add(mul(Q(16),R[n-1]),gp(n)));Rn.push(div(sub(Rn[n-1],gp(1-n)),Q(16)));steps+=2;if(n<=4){C.push(add(mul(Q(16),C[n-1]),gm(n)));Cn.push(div(sub(Cn[n-1],gm(1-n)),Q(16)));steps+=2;}}
 const rows=[];
 for(let K of [1,2,4]){
  let data=[];for(let p of ps.filter(p=>p>8*K+7&&p>=53)){
   const P=BigInt(p),g=p%4===1?R:C,h=p%4===1?Rn:Cn;
   for(const ell of [0,K]){const n=K*p-ell,aa=red(mul(Q(P),R[n]),P),bb=red(mul(Q(P),Rn[n]),P);check(aa===red(div(g[K],Q(pow(ell))),P),"literal positive extraction");check(bb===red(mul(h[K],Q(pow(ell))),P),"literal negative extraction");extract+=2;
   if(ell===K)data.push({p,n,local:phase(Q(aa,P)),full:phase(R[n]),comp:phase(sub(R[n],Q(aa,P)))});
   }
  }
  const av=(x,h)=>{let a=0,b=0;for(const z of x){a+=Math.cos(2*Math.PI*h*z);b+=Math.sin(2*Math.PI*h*z)}return Math.hypot(a,b)/x.length};
  rows.push({K,prime_count:data.length,local_h1:av(data.map(x=>x.local),1),full_h1:av(data.map(x=>x.full),1),complement_h1:av(data.map(x=>x.comp),1)});
 }
 for(const E of [Q(1,2),Q(1),Q(3,2)])for(const f of [Q(1,4),Q(1,2),Q(3,4),Q(99,100)]){
  const s=mul(E,f),F=sub(mul(E,E),mul(s,s)),td=div(E,F),rd=div(Q(-s[0],s[1]),F),send=add(td,rd),ret=sub(td,rd),D=div(ret,send);eq(send,div(Q(1),add(E,s)),"finite ingoing time");eq(D,div(mul(add(E,s),add(E,s)),F),"infall echo dilation");curved+=2;
 }
 for(const q of [4,5,8,9,12])for(const shift of [0,1,7])for(const L of [0,1,2].filter(L=>4*(L+1)<=q)){
  const G=2**q,D=G*19,b=16,cells=b**L;
  const counts=Array.from({length:cells},()=>Array(b).fill(0));
  for(let j=0;j<G;j++){let x=(shift+19*j)%D,a=Math.floor(b*x/D),c=Math.floor(cells*((b*x)%D)/D);counts[c][a]++;grid++;}
  check(counts.every(c=>c.every(x=>x===G/(b*cells))),"shifted grid exact branch balance");condition++;
  let old=counts[0][0];counts[0][0]--;counts[0][b-1]++;const v=counts.reduce((s,c)=>s+c.reduce((t,x)=>t+Math.abs(b*x-c.reduce((u,y)=>u+y,0)),0),0);check(old>0&&v===2*b,"one mutation charged TV");mutation++;
 }
 return {steps,extract,curved,grid,condition,mutation,rows,scope:"Exact rational native source replay and shifted-grid tests; mean phases ordinary floating diagnostics (from exact rational phases). No numerical GRH or asymptotic test."};
}
console.log(JSON.stringify(directAudit(),null,2));
