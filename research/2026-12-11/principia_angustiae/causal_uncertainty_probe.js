"use strict";
function probe(){
 let exact=0,numeric=0;const ok=(x,s)=>{if(!x)throw Error(s);exact++}, near=(a,b,t,s)=>{if(Math.abs(a-b)>t*Math.max(1,Math.abs(a),Math.abs(b)))throw Error(s+" "+a+" vs "+b);numeric++};
 const abs=x=>x<0n?-x:x,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a},mod=(a,m)=>((a%m)+m)%m,lcm=(a,b)=>a/gcd(a,b)*b;
 const F=(n,d=1n)=>{if(d<0n){n=-n;d=-d}if(!d)throw Error("denominator");const g=gcd(n,d);return[n/g,d/g]};
 const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]*b[1]===b[0]*a[1];
 let loopCases=0,cycleCases=0,phaseCases=0;
 const finite=[];
 for(const q of [3,5,7,9,15,17,21,31,45,51,63,75,85,127,255,257]){
  const Q=BigInt(q);for(const p of [2,4,7,16,25])if(gcd(BigInt(p),Q)===1n){
   let iv=1;while((p*iv)%q!==1)iv++;
   for(const s of [0,1,2,5,q-1]){
    const m=Number(mod(BigInt((p-1)*s),Q)),d=Number(gcd(Q,BigInt(m))),N=q/d;
    for(let j=0;j<q;j++){
     let x=(j-s+q)%q;x=(iv*x)%q;x=(x+s)%q;x=(p*x)%q;
     ok(x===(j+m)%q,"affine commutator");loopCases++;
     ok((m*j)%q===((m/d)*j%N)*d,"phase stratification");phaseCases++;
    }
    let count=0;const seen=new Set();for(let j=0;j<q;j++)if(!seen.has(j)){let i=j,step=0;do{seen.add(i);i=(i+m)%q;step++;}while(i!==j);ok(step===N,"cycle length");count++;cycleCases++;}
    ok(count===d,"cycle multiplicity");
    if(p===16&&s===1)finite.push({q,m,d,N,entropyFloor:Math.log(N),phaseCell:2*Math.PI/N});
   }
  }
 }
 // Exact joint-loop gcd/reconstruction on odd finite registers.
 let jointCases=0;
 for(const q of [15n,17n,51n,75n,255n,257n,765n])for(let i=0n;i<20n;i++){
   const steps=[15n*i,15n*(i*i+7n),15n*(3n*i+1n)],d=steps.reduce((g,s)=>gcd(g,s),q),N=q/d;
   for(let j=0n;j<q;j++){const a=steps.map(s=>mod(s*j,q)).join(","),b=steps.map(s=>mod(s*(j+N),q)).join(",");
    ok(a===b,"joint-loop alias");jointCases++;
   }
   const images=new Set();for(let j=0n;j<q;j++)images.add(steps.map(s=>String(mod(s*j,q))).join(","));
   ok(BigInt(images.size)===N,"joint observable count");
 }
 // independent DFT of full grid vs cycle Fourier calculation.
 const H=p=>-p.reduce((a,x)=>a+(x>1e-300?x*Math.log(x):0),0);
 function ft(a){
   const q=a.length,out=[];
   for(let k=0;k<q;k++){let re=0,im=0;for(let j=0;j<q;j++){
     const t=2*Math.PI*k*j/q,c=Math.cos(t),s=Math.sin(t);
     re+=a[j][0]*c+a[j][1]*s;im+=a[j][1]*c-a[j][0]*s;
   }out.push((re*re+im*im)/q);}
   return out;
 }
 let entropyCases=0;
 for(const q of [3,5,15,17,45,51,85,255,257])for(const m of [1,15,17,30,q]){
   const d=Number(gcd(BigInt(q),BigInt(m))),N=q/d;
   for(let kind=0;kind<5;kind++){
    let a=Array.from({length:q},(_,j)=>kind===0?[j===0?1:0,0]:kind===1?[j%d===0?1:0,0]:kind===2?[Math.sin((j+1)*1.37),Math.cos((j+3)*.77)]:kind===3?[j<Math.min(q,4)?1:0,0]:[Math.cos(2*Math.PI*3*j/q),Math.sin(2*Math.PI*3*j/q)]);
    const norm=Math.sqrt(a.reduce((s,[r,i])=>s+r*r+i*i,0));a=a.map(([r,i])=>[r/norm,i/norm]);
    const px=a.map(([r,i])=>r*r+i*i),fine=ft(a),py=Array(N).fill(0),py2=Array(N).fill(0),pc=Array(d).fill(0);
    for(let k=0;k<q;k++)py[k%N]+=fine[k];
    let hxC=0,hyC=0;
    for(let c=0;c<d;c++){
      const block=Array.from({length:N},(_,j)=>a[c+d*j]);pc[c]=block.reduce((s,[r,i])=>s+r*r+i*i,0);
      const bft=ft(block);for(let k=0;k<N;k++)py2[k]+=bft[k];
      if(pc[c]>1e-20){hxC+=pc[c]*H(block.map(([r,i])=>(r*r+i*i)/pc[c]));hyC+=pc[c]*H(bft.map(x=>x/pc[c]));}
    }
    for(let k=0;k<N;k++)near(py[k],py2[k],3e-12,"coarse full vs cycle DFT");
    near(H(px),H(pc)+hxC,3e-11,"position entropy chain");
    if(hxC+hyC<Math.log(N)-2e-10)throw Error("conditional entropic inequality");numeric++;
    const stronger=Math.log(N)+H(pc)+H(py)-hyC;
    if(H(px)+H(py)<stronger-2e-10)throw Error("stratified entropic inequality");numeric++;
    if(kind<2)near(H(px)+H(py),Math.log(N),2e-10,"sharp endpoint");
    entropyCases++;
   }
 }
 // Actual four-pole source. All steps are rational; the shell's initial
 // state is a separately authenticated anchor, not an extra forcing tick.
 const raw=[F(0n)],forces=[F(0n)],unwrapped=[F(0n)];let U=F(0n),P=F(0n);
 for(let n=1;n<=127;n++){
   const t=BigInt(8*n-7),r=[F(4n,t),F(-2n,t+3n),F(-1n,t+4n),F(-1n,t+5n)].reduce(add,F(0n)),b=16n**BigInt(n);
   U=add(mul(F(16n),U),r);P=add(P,mul(r,F(1n,b)));ok(eq(sub(mul(U,F(1n,b)),P),F(0n)),"zero pin");
   unwrapped.push(U);raw.push(F(mod(U[0],U[1]),U[1]));forces.push(r);
 }
 let nativeCases=0;
 const shells=[];
 const logBig=n=>{const s=n.toString();return Math.log(Number(s.slice(0,15)))+(s.length-Math.min(s.length,15))*Math.log(10);};
 for(const B of [2,4,8,16,32,64]){
   const q=raw.slice(B,2*B).reduce((a,b)=>lcm(a,b[1]),1n);
   const code=z=>{ok(q%z[1]===0n,"common conductor");return mod(z[0]*(q/z[1]),q);};
   const a=code(unwrapped[B]),c=forces.slice(B+1,2*B).map(code),states=raw.slice(B,2*B).map(code);
   ok(c.reduce((g,x)=>gcd(g,x),gcd(q,a))===1n,"native anchor and forcing generate grid");
   const df=c.reduce((g,x)=>gcd(g,15n*x),q),d=c.reduce((g,x)=>gcd(g,15n*x),gcd(q,15n*a));
   ok(d===gcd(q,15n),"exact joint loop gcd");
   for(let j=1;j<B;j++)ok(states[j]===mod(16n*states[j-1]+c[j-1],q),"authentic modular recurrence");
   const N=q/d,Nf=q/df,counts=new Map();for(const x of states)counts.set(x,(counts.get(x)||0)+1);
   const Hx=H([...counts.values()].map(x=>x/B));
   const floor=logBig(N)-Hx;
   ok(Nf>0n&&N%Nf===0n,"forcing-only divisor");
   // No huge q-array is instantiated: bound follows from actual occupation entropy.
   let fresh=1n,poles=0;
   function prime(p){if(p<2)return false;for(let j=2;j*j<=p;j++)if(p%j===0)return false;return true;}
   for(let p=8*B+8;p<16*B-16;p++)if(p%4===1&&prime(p)){
    const P=BigInt(p),n=(p+(p%8===1?7:3))/8;
    ok(n>B&&n<2*B,"fresh source clock");
    ok(q%P===0n&&q%(P*P)!==0n&&forces[n][1]%P===0n,"fresh prime at valuation one");
    ok(c[n-B-1]%P!==0n&&Nf%P===0n,"native loop sees fresh prime");
    fresh*=P;poles++;
   }
   ok(Nf%fresh===0n,"fresh prime product");nativeCases++;
   shells.push({B,conductorBits:q.toString(2).length,blindFactor:String(d),forcingOnlyBlindFactor:String(df),distinct:counts.size,positionEntropyNats:Hx,loopEntropyLowerNats:floor,forcingOnlyLowerNats:Math.max(0,logBig(Nf)-Hx),freshPrimeCount:poles});
 }
 // Exact Gamma affine covariance/uncertainty determinant, independent
 // algebra of moments; trigamma bracket via rational integral tail bounds.
 let gammaCases=0;const gamma=[];
 for(const r of [2n,3n,4n,8n,16n,32n,64n,128n,256n]){
   const mu=r,varP=r,varK=F(r,4n);
   ok(eq(mul(F(varP),varK),F(mu*mu,4n)),"Gamma affine saturation");gammaCases++;
   let partial=0;const R=Number(r),M=100000;
   for(let n=0;n<M;n++)partial+=1/(R+n)**2;
   const lower=partial+1/(R+M),upper=partial+1/(R+M)+1/(R+M)**2;
   if(lower<=1/R||upper<lower)throw Error("trigamma bracket");numeric++;
   gamma.push({rank:R,relativeUncertainty:1/Math.sqrt(R),dilationUncertainty:Math.sqrt(R)/2,logPairProductLower:Math.sqrt(R*lower)/2,logPairProductUpper:Math.sqrt(R*upper)/2});
 }
 return {exactAssertions:exact,numericalChecks:numeric,loopCases,cycleCases,phaseCases,jointCases,entropyCases,nativeCases,gammaCases,finite,shells,gamma,notes:"Exact modular and rational source checks; separate floating DFT/entropy and trigamma controls. No full conductor-sized state prepared or transformed. Entropy lower bounds displayed approximately, derived analytically. No physical hbar or selected asymptotic cancellation inferred."};
}
console.log(JSON.stringify(probe(),null,2));
