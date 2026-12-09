"use strict";
function convoyProbe(){
 const abs=a=>a<0n?-a:a,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a||1n};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero");if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),cmp=(a,b)=>{const z=a[0]*b[1]-b[0]*a[1];return z<0n?-1:z>0n?1:0},qa=a=>[abs(a[0]),a[1]],eq=(a,b,msg)=>assert(cmp(a,b)===0,msg),mod=(a,b)=>(a%b+b)%b,num=a=>Number(a[0]*1000000000000n/a[1])/1e12;
 const assert=(c,msg)=>{if(!c)throw Error(msg)},bpow=n=>16n**BigInt(n);
 const inv=(a,m)=>{if(m===1n)return 0n;let b=m,x=1n,y=0n;a=mod(a,m);while(b){const q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}assert(a===1n,"unit inverse");return mod(x,m)};
 const lanes=n=>add(add(Q(60,8*n-7),Q(-30,8*n-4)),add(Q(-15,8*n-3),Q(-15,8*n-2)));
 const comp=n=>add(add(Q(-60,8*n-6),Q(-30,8*n-5)),add(Q(-30,8*n-4),Q(15,2*(8*n-1))));
 const R=[Q(0)],Rm=[Q(0)];let steps=0,diamonds=0,lagChecks=0,retrodictions=0,pairChecks=0,energyChecks=0,transportChecks=0,partitionChecks=0,controls=0;
 for(let n=1;n<=261;n++){R.push(add(mul(Q(16),R[n-1]),lanes(n)));Rm.push(add(mul(Q(16),Rm[n-1]),comp(n)));steps+=2;}
 for(const v of [Q(0),Q(1,5),Q(1,2),Q(3,4),Q(9,10)])for(const D of [Q(1),Q(7,3),Q(12)]){
  const s=div(mul(v,D),add(Q(1),v)),usable=sub(D,s);
  eq(s,mul(v,usable),"null catch");eq(usable,div(D,add(Q(1),v)),"usable lag");lagChecks+=2;
 }
 const red=(a,M)=>mod(a[0]*inv(a[1],M),M);
 for(const n of [16,32])for(const L of [1,3,7])for(const k of [8,16,24]){
  const M=2n**BigInt(k),leader=n+L,P=new Map(),U=new Map();
  for(let j=n-L;j<=leader;j++){P.set(j,red(R[j],M));U.set(j,red(Rm[j],M));}
  for(let t=-L;t<=L;t++)for(let x=-L+Math.abs(t);x<=L-Math.abs(t);x++){
   assert(P.get(n+t+x)===red(R[n+t+x],M),"plus characteristic");
   assert(U.get(n+t-x)===red(Rm[n+t-x],M),"minus characteristic");diamonds+=2;
  }
  assert(mod(P.get(n+L)+1n,M)!==P.get(n+L),"missing future screen bit");controls++;
  let y=R[leader];for(let j=leader;j>n-L;j--){y=div(sub(y,lanes(j)),Q(16));eq(y,R[j-1],"exact backwards lift");retrodictions++;}
 }
 const phasePoints=(Rterm,M,a,z)=>{assert(M>=z,"leader covers block");const D=Rterm[1]*bpow(M-a),xs=[];let v=mod(Rterm[0],D);for(let j=a;j<=z;j++){xs.push(v);v=mod(v*16n,D);}return {D,xs}};
 const energy=(o,check=false)=>{const {D,xs}=o,L=BigInt(xs.length),ys=xs.slice().sort((a,b)=>a<b?-1:a>b?1:0);let sum=0n,sq=0n,S=0n,V=0n;for(let i=0n;i<L;i++){let x=ys[Number(i)];sum+=i*x-S;sq+=i*x*x-2n*x*S+V;S+=x;V+=x*x;}let J=Q(L*L*D*D+12n*(sq-D*sum),6n*D*D*L*L);assert(cmp(J,Q(1,6n*L*L))>=0&&cmp(J,Q(1,6))<=0,"Green limits");energyChecks+=2;
 if(check){let direct=0n;for(let x of xs)for(let y of xs){let d=mod(x-y,D);direct+=6n*d*d-6n*d*D+D*D;}eq(J,Q(direct,6n*D*D*L*L),"pair oracle");pairChecks++;}
 return J;};
 for(const L of [1,2,3,4,5,7,16,31]){eq(energy({D:BigInt(L),xs:Array.from({length:L},(_,i)=>BigInt(i))},true),Q(1,6*L*L),"equal grid minimum");eq(energy({D:1n,xs:Array(L).fill(0n)},true),Q(1,6),"constant control");controls+=2;}
 const rows=[];
 for(const B of [16,32,64,128]){
  const N=2*B+1,[A,q]=R[N];let E=q;for(let p of [3n,5n])while(E%p===0n)E/=p;const C=q/E,c=mod(A*inv(E,C),C),u=mod(A*inv(C,E),E),z=(A-c*E-u*C)/q,S=bpow(B),w=mod(z+c*inv(C,S),S),want=mod(c*inv(C,S),S),shift=Q(mod(want-w,S),bpow(N));
  for(const [name,s]of [["literal",Q(0)],["dyadic-lock",shift]]){
   const cache=new Map(),term=M=>{if(!cache.has(M))cache.set(M,add(R[M],mul(Q(bpow(M)),s)));return cache.get(M);};
   const common=2*B+5,global=energy(phasePoints(term(common),common,B+1,2*B),B<=32);
   for(const L of [4,8,16,32].filter(L=>L<=B)){
    let sumLocal=Q(0),sumShared=Q(0),err=Q(0),maxEnergy=Q(0),bad=0;
    for(let a=B+1;a<=2*B;a+=L){
     const z=Math.min(2*B,a+L-1),ell=z-a+1,g=2,M=z+g;
     const J=energy(phasePoints(term(M),M,a,z),ell<=8);
     const Jshared=energy(phasePoints(term(common),common,a,z),ell<=8);
     const tau=Q(15,BigInt(8*M+1)*BigInt(8*M+2));
     const eps=mul(tau,Q(32,15n*BigInt(ell)*bpow(g)));
     assert(cmp(qa(sub(J,Jshared)),eps)<=0,"leader transfer");transportChecks++;
     sumLocal=add(sumLocal,mul(Q(ell,B),J));sumShared=add(sumShared,mul(Q(ell,B),Jshared));err=add(err,mul(Q(ell,B),eps));
     if(cmp(J,maxEnergy)>0)maxEnergy=J;if(cmp(J,Q(1,24))>0)bad+=ell;
    }
    assert(cmp(global,sumShared)<=0,"partition Jensen");assert(cmp(global,add(sumLocal,err))<=0,"certified relay");partitionChecks+=2;
    rows.push({B,L,case:name,localGreen:num(sumLocal),globalGreen:num(global),paidError:num(err),maxBlockGreen:num(maxEnergy),badMass:bad/B});
   }
  }
 }
 return {steps,diamonds,lagChecks,retrodictions,pairChecks,energyChecks,transportChecks,partitionChecks,controls,rows,scope:"Exact BigInt rational accept/reject tests; displayed decimals truncated. Finite local/global Green energies, not asymptotic evidence."};
}
console.log(JSON.stringify(convoyProbe(),null,2));
