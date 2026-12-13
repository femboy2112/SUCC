const receipt = (function run(){
 const counts={};const check=(v,k)=>{if(!v)throw Error(k);counts[k]=(counts[k]||0)+1};
 const abs=x=>x<0n?-x:x;function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 function f(a,b=1n){if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]}
 const plus=(a,b)=>f(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>plus(a,neg(b)),mul=(a,b)=>f(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],le=(a,b)=>a[0]*b[1]<=b[0]*a[1];
 const num=x=>Number(x[0]*1000000000000n/x[1])/1e12;
 const D=769,M=D+4;let U=f(0n);
 for(let n=1n;n<=BigInt(M);n++){let s=8n*n-7n,force=sub(sub(sub(f(4n,s),f(2n,s+3n)),f(1n,s+4n)),f(1n,s+5n));let pos=plus(plus(f(6n,s*(s+3n)),f(4n,s*(s+4n))),f(5n,s*(s+5n)));check(eq(force,pos)&&force[0]>0n,"source_positive_split");U=plus(mul(f(16n),U),force)}
 let scale=16n**BigInt(M-D),lo=mul(U,f(1n,scale)),hi=mul(plus(U,f(1n,BigInt(8*M+1)**2n)),f(1n,scale)),z=lo[0]/lo[1];check(z===hi[0]/hi[1],"BBP_prefix_enclosure");
 const S=16n**BigInt(D+8);
 function atanInterval(q){let p=q,i=0n,L=0n,H=0n;while(p*(2n*i+1n)<=S){let a=S/(p*(2n*i+1n));if(i%2n===0n){L+=a;H+=a+1n}else{L-=a+1n;H-=a}i++;p*=q*q}return [L-1n,H+1n]}
 const a=atanInterval(5n),c=atanInterval(239n),div=4n*16n**8n;
 check((4n*a[0]-c[1])/div===z&&(4n*a[1]-c[0])/div===z,"Machin_independent_prefix_enclosure");
 const tape=z.toString(16).padStart(D,"0").split("").map(x=>parseInt(x,16));check(tape.slice(0,12).map(x=>x.toString(16)).join("")==="3243f6a8885a","prefix_known");
 function groups(digits,B,L,start,cyclic,b){
   const m=new Map();
   for(let i=0;i<B;i++){let j=digits[cyclic?start+(i%B):start+i];let v="";for(let k=1;k<=L;k++)v+=String.fromCharCode(65+digits[cyclic?start+((i+k)%B):start+i+k]);if(!m.has(v))m.set(v,Array.from({length:b},()=>[]));m.get(v)[j].push(i)}
   return m;
 }
 function stats(g,B,b,doMatch=true){let energy=f(-1n),match=0,dist=0n,H=0;let usedL=new Set(),usedR=new Set();
   for(let cells of g.values()){
      let cs=cells.map(x=>x.length),N=cs.reduce((s,x)=>s+x,0);energy=plus(energy,f(BigInt(b*cs.reduce((s,x)=>s+x*x,0)),BigInt(B*N)));
      for(let j=0;j<b;j++){let q=cs[j]/N;if(q)H-=cs[j]/B*Math.log(q);dist+=abs(BigInt(b*cs[j]-N));let t=Math.min(cs[j],cs[(j+1)%b]);match+=t;
      if(doMatch)for(let i=0;i<t;i++){let l=cells[j][i],r=cells[(j+1)%b][i];check(!usedL.has(l)&&!usedR.has(r),"partial_bijection_edges");usedL.add(l);usedR.add(r)}}
   }
   const tau=f(BigInt(B-match),BigInt(B)),tv=f(dist,2n*BigInt(b*B)),cb=f(BigInt(Math.floor(b*b/4)),BigInt(b));
   check(le(f(0n),energy)&&le(energy,f(BigInt(b-1))),"energy_range");
   check(le(mul(tau,tau),energy),"rotation_cost_square_bound");
   check(le(tau,mul(f(2n),tv))&&le(tv,mul(cb,tau)),"rotation_TV_sandwich");
   check(le(energy,mul(mul(f(BigInt(2*(b-1))),cb),tau)),"rotation_energy_upper");
   if(doMatch)check(usedL.size===match&&usedR.size===match,"maximal_matching_size");
   return {energy,tau,H,distinct:g.size};
 }
 function increment(g,g0,B,b){let d=f(0n);for(let [v,children] of g){let parent=g0.get(v.slice(0,-1));let a=children.map(c=>c.length),c=parent.map(c=>c.length),N=a.reduce((s,x)=>s+x,0),P=c.reduce((s,x)=>s+x,0);
   let sq=f(0n);for(let j=0;j<b;j++){let r=sub(f(BigInt(a[j]),BigInt(N)),f(BigInt(c[j]),BigInt(P)));sq=plus(sq,mul(r,r))}
   d=plus(d,mul(f(BigInt(b*N),BigInt(B)),sq));
 }return d}
 const hb=x=>x===0||x===1?0:-x*Math.log(x)-(1-x)*Math.log(1-x);
 let rows=[];
 for(let B of [8,16,32,64,128,256]){
   let prev,prevG,first=null,vals=[];
   const levels=[0,1,2,3,4,5,6,7,8,16,Math.floor(B/2)].filter((v,i,a)=>v<B&&a.indexOf(v)===i).sort((a,b)=>a-b);
   for(let L of levels){
     let g=groups(tape,B,L,B,false,16),p=stats(g,B,16);
     if(prev){check(le(prev.energy,p.energy),"monotone_refinement");if(L===prev.L+1)check(eq(sub(p.energy,prev.energy),increment(g,prevG,B,16)),"martingale_difference_exact")}
     if(first===null&&p.distinct===B)first=L;
     let cyclic=stats(groups(tape,B,L,B,true,16),B,16,false);
     const eps=L/B;
     check(cyclic.H<=Math.log(B)/(L+1)+1e-11,"cyclic_entropy_capacity_numeric");
     check(Math.abs(p.H-cyclic.H)<=eps*Math.log(16)+hb(eps)+1e-11,"conditional_entropy_continuity_numeric");
     check(p.H<=Math.log(B)/(L+1)+eps*Math.log(16)+hb(eps)+1e-11,"native_entropy_capacity_numeric");
     check(num(p.energy)+1e-11>=16*Math.exp(-p.H)-1,"entropy_collision_numeric");
     for(let h of [1,2,3,5,7,17]){
       let re=0,im=0;for(let n=B;n<2*B;n++){let x=0,fac=1/16;for(let j=0;j<12;j++){x+=fac*tape[n+j];fac/=16}let t=2*Math.PI*h*x;re+=Math.cos(t)/B;im+=Math.sin(t)/B}
       check(2*Math.abs(Math.sin(Math.PI*h/16))*Math.hypot(re,im)<=2*num(p.tau)+2*Math.PI*h*16**(-L-1)+1e-10,"signed_matching_Weyl_numeric")
     }
     if(L<=5||L===Math.floor(B/2))vals.push({L,defect_fraction:num(mul(p.energy,f(1n,15n))),rotation_unmatched:num(p.tau),distinct:p.distinct,conditional_entropy_nats:p.H});
     prev={...p,L};prevG=g;
   }check(first!==null,"finite_injectivity_observed");rows.push({B,first_observed_unique_depth:first,levels:vals});
 }
 function debruijn(b,k){let a=Array(b*k+1).fill(0),s=[];function rec(t,p){if(t>k){if(k%p===0)for(let j=1;j<=p;j++)s.push(a[j])}else{a[t]=a[t-p];rec(t+1,p);for(let j=a[t-p]+1;j<b;j++){a[t]=j;rec(t+1,t)}}}rec(1,1);return s}
 let controls=[];
 for(let [b,k] of [[2,3],[2,8],[3,4],[4,4],[16,2],[16,3]]){let d=debruijn(b,k),B=d.length;check(B===b**k,"debruijn_length");for(let L=0;L<=k+1;L++){let g=groups(d,B,L,0,true,b),p=stats(g,B,b);check(eq(p.energy,L<k?f(0n):f(BigInt(b-1))),"debruijn_sharp_horizon");check(eq(p.tau,L<k?f(0n):f(1n)),"debruijn_exact_rotation")}controls.push({b,k,B})}
 // Same static shift; biased/locked and pairwise-independent but triple-constrained tapes.
 for(let b of [2,4,16]){let d=Array(64).fill(0);for(let L of [0,1,5,16]){let p=stats(groups(d,64,L,0,true,b),64,b);check(eq(p.energy,f(BigInt(b-1)))&&eq(p.tau,f(1n)),"constant_lock_bright")}}
 // All 2^8 cyclic binary tapes, all depths through 7: verifies graph and conditional entropy bounds without fitting.
 for(let mask=0;mask<256;mask++){let d=Array.from({length:8},(_,i)=>(mask>>i)&1),prev=null,pg=null;
 for(let L=0;L<8;L++){let g=groups(d,8,L,0,true,2),p=stats(g,8,2,false);check(p.H<=Math.log(8)/(L+1)+1e-11,"exhaustive_capacity_numeric");if(prev){check(le(prev.energy,p.energy),"exhaustive_monotone");check(eq(sub(p.energy,prev.energy),increment(g,pg,8,2)),"exhaustive_martingale_exact")}prev=p;pg=g}}
 return {scope:"standalone V8; exact rational checks except keys ending numeric; two exact prefix enclosure algorithms, not independent investigators; no selected asymptotic proof",certified_hex_digits:D,BBP_steps:M,counts,rows,controls};
})();
console.log(JSON.stringify(receipt,null,2));
