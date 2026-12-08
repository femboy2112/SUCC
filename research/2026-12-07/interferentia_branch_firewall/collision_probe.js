// Run: node collision_probe.js
function collisionProbe(){
 const ok=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(a,b)=>((a%b)+b)%b;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}ok(b>0n,"den");let g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const floor=([a,b])=>a>=0n?a/b:-((-a+b-1n)/b),frac=a=>R(mod(a[0],a[1]),a[1]);
 function inv(a,m){let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"odd denominator");return mod(x,m)}
 const res=(x,q)=>mod(x[0]*inv(x[1],q),q),P=[4n,0n,0n,-2n,-1n,-1n,0n],pw=n=>16n**BigInt(n),C=pw(16)-1n,U=[R(0)],F=[R(0)];
 for(let n=1;n<=193;n++){let f=P.reduce((z,w,i)=>w?add(z,R(w,8*(n-1)+i+1)):z,R(0));F.push(f);U.push(add(mul(R(16),U.at(-1)),f))}
 const lo=mul(U[192],R(1,pw(192))),hi=add(lo,mul(F[193],R(1,15n*pw(192))));
 const D=n=>sub(U[n+16],U[n]),J=n=>{let a=floor(mul(R(C*pw(n)),lo)),b=floor(mul(R(C*pw(n)),hi));ok(a===b,"prefix certificate");return a};
 let histChecks=0,pairs=0,cross=0,seams=0,transport=0,clockChecks=0;
 const rows=[],inc=(m,k)=>m.set(k,(m.get(k)||0)+1);
 for(const B of [17,37,65])for(const k of [1,2,3,4,5,6,8,12,16]){
  const q=1n<<BigInt(k),Nq=Number(q),ns=Array.from({length:B},(_,i)=>B+i).filter(n=>n%4===0),N=ns.length,group=new Map;
  for(const n of ns){const d=D(n),v=frac(d),rho=res(d,q),z=res(v,q),e=floor(d)-J(n),w=mod(J(n),q),lambda=String(BigInt(n)%q);ok(e===0n||e===1n,"seam");ok(w===mod(rho-z-e,q),"transport");seams++;
   if(!group.has(lambda))group.set(lambda,[]);group.get(lambda).push({n,d,v,rho,z,e,w})
  }
  let histEnergy=R(0),pairEnergy=R(0),oldCond=0,newCond=0,singletons=0;
  function entropy(m,N){let h=0;for(const count of m.values()){const p=count/N;h-=p*Math.log2(p)}return h}
  for(const cell of group.values()){
   const zc=new Map,wc=new Map,s=cell.length;let count=0n;if(s===1)singletons++;
   for(const a of cell){inc(zc,String(a.z));inc(wc,String(a.w));ok(a.rho===cell[0].rho,"same clock residue");clockChecks++;
    for(const b of cell){const equal=a.z===b.z,mult=mod(a.v[0]*b.v[1]-b.v[0]*a.v[1],q)===0n;ok(equal===mult,"numerator cross multiplication");cross++;if(equal)count++;pairs++}
   }
   const c=[...zc.values()].reduce((a,b)=>a+BigInt(b*b),0n);ok(c===count,"same collision count");histChecks++;
   histEnergy=add(histEnergy,R(q*c,BigInt(N*s)));pairEnergy=add(pairEnergy,R(q*count,BigInt(N*s)));
   oldCond+=s/N*entropy(zc,s);newCond+=s/N*entropy(wc,s);
  }
  ok(eq(histEnergy,pairEnergy),"exact conditional collision energy");
  ok(Math.abs(oldCond-newCond)<=1+1e-10&&Math.log2(Nq)-oldCond<=Math.log2(Number(histEnergy[0])/Number(histEnergy[1]))+1e-10,"entropy bound display");transport++;
  rows.push({B,k,N,cells:group.size,singletonCells:singletons,energy:histEnergy.map(String).join("/"),residueEntropyBits:oldCond,wordEntropyBits:newCond});
 }
 return{histChecks,pairs,cross,seams,transport,clockChecks,rows}
}
console.log(JSON.stringify(collisionProbe(),null,2));
