// Run: node ledger_probe.js. Exact prime-log entropy identities and finite causal records.
function ledgerProbe(){
 const ok=(v,s)=>{if(!v)throw Error(s)};
 const add=(a,b)=>{const r=new Map(a);for(const [p,c] of b)r.set(p,(r.get(p)||0n)+c);return r};
 const neg=a=>new Map([...a].map(([p,c])=>[p,-c]));
 const sub=(a,b)=>add(a,neg(b)),eq=(a,b)=>[...new Set([...a.keys(),...b.keys()])].every(p=>(a.get(p)||0n)===(b.get(p)||0n));
 function factor(a,w,out){for(let p=2;p*p<=a;p++)while(a%p===0){out.set(p,(out.get(p)||0n)+w);a/=p}if(a>1)out.set(a,(out.get(a)||0n)+w)}
 function ent(rows,fn){const m=new Map();for(const r of rows){const k=JSON.stringify(fn(r));m.set(k,(m.get(k)||0)+1)}const out=new Map();factor(rows.length,BigInt(rows.length),out);for(const c of m.values())factor(c,-BigInt(c),out);return out}
 const h2=N=>new Map([[2,BigInt(N)]]);
 const logq=(N,m)=>new Map([[2,BigInt(N*m)]]);
 const mi=(r,a,b,c)=>sub(add(ent(r,x=>[a(x),c(x)]),ent(r,x=>[b(x),c(x)])),add(ent(r,x=>[a(x),b(x),c(x)]),ent(r,c)));
 const cond=(r,a,c)=>sub(ent(r,x=>[a(x),c(x)]),ent(r,c));
 const Z=()=>[];
 let signed=0,synergy=0,prefixSteps=0,stageChecks=0,escaped=0,carryChecks=0,carryCases=0;
 const summary=[];
 for(let m=1;m<=4;m++){
   const q=2**m;
   for(const mode of ["constant","copy","one_lock","sum_lock"]){
     const rows=[];for(let a=0;a<q;a++)for(let b=0;b<q;b++)for(let c=0;c<q;c++){
       let s=mode==="constant"?1:mode==="copy"?a:mode==="one_lock"?(-a+q)%q:(3*q-a-b-c)%q;
       rows.push({a:[a,b,c],s,y:(a+b+c+s)%q});
     }
     const S=r=>r.s,C=r=>r.y,A=r=>r.a;
     const lq=logq(rows.length,m),zero=new Map;
     for(let i=0;i<3;i++){
       const Ai=r=>r.a[i],G=r=>r.a.filter((_,j)=>j!==i);
       const h=cond(rows,Ai,G),I=mi(rows,Ai,S,G),retain=mi(rows,C,r=>[S(r),G(r)],Z);
       ok(eq(h,lq)&&eq(ent(rows,C),add(sub(h,I),retain)),"signed information balance");signed++;
       if(mode==="sum_lock"){
         ok(eq(I,lq)&&eq(mi(rows,Ai,S,Z),zero),"conditional synergy");synergy++;
       }
     }
     if(mode==="sum_lock"){
       ok(eq(mi(rows,A,S,Z),lq)&&eq(ent(rows,C),zero),"single shared lock message");
       for(let j=0;j<=m;j++){
         let unit=2**(m-j),correct=0;
         const stage=r=>Math.floor(r.s/unit);
         for(const r of rows)if(stage(r)*unit===r.s)correct++;
         ok(correct*unit===rows.length&&eq(ent(rows,stage),logq(rows.length,j)),"finite stage and causal record cost");stageChecks++;
       }
     }else ok(eq(ent(rows,C),lq),"normal-like finite output");
   }
 }
 for(let m=2;m<=8;m++){
   const q=2**m,j0=Math.floor(m/2),tail=2**(m-j0),front=2**j0,rows=[];
   for(let a=0;a<q;a++)for(let b=0;b<front;b++)rows.push({a,s:b*tail+(a%tail)});
   const A=r=>r.a,S=r=>r.s;
   ok(eq(mi(rows,A,S,Z),logq(rows.length,m-j0)),"escaped suffix rate");escaped++;
   let previous=new Map;
   for(let j=1;j<=m;j++){
     const z=2**(m-j),Aj=r=>Math.floor(r.a/z),Sj=r=>Math.floor(r.s/z),
       Ap=r=>Math.floor(Aj(r)/2),Sp=r=>Math.floor(Sj(r)/2),a=r=>Aj(r)%2,s=r=>Sj(r)%2;
     const I=mi(rows,Aj,Sj,Z);
     const increment=add(add(mi(rows,a,Sp,Ap),mi(rows,Ap,s,Sp)),mi(rows,a,s,r=>[Ap(r),Sp(r)]));
     ok(eq(sub(I,previous),increment)&&eq(I,logq(rows.length,Math.max(0,j-j0))),"exact prefix information flow");prefixSteps++;
     previous=I;
   }
   summary.push({m,fixedIndependentPrefix:j0,sharedSuffix:m-j0,rows:rows.length});
 }
 // All four quarter-bin subphases with two fixed representative bin moduli.
 for(const q of [2,4]){
   const rows=[];
   for(let a=0;a<4;a++)for(let b=0;b<4;b++)for(let c=0;c<4;c++)for(let s=0;s<4;s++)
   for(let k=0;k<q;k++){
     const A=[k,(k+1)%q,(2*k+1)%q],S=(q-k)%q,carry=Math.floor((a+b+c+s)/4),C=(A.reduce((x,y)=>x+y,0)+S+carry)%q;
     rows.push({a:A,s:S,y:C,carry});ok(carry>=0&&carry<=3,"four-input carry range");carryChecks++;
   }
   // Exact signed entropy identity including correction.
   for(let i=0;i<3;i++){
     const Ai=r=>r.a[i],G=r=>r.a.filter((_,j)=>j!==i),S=r=>r.s,C=r=>r.y;
     const L=r=>[S(r),G(r)],La=r=>[Ai(r),L(r)],Lc=r=>[C(r),L(r)];
     const seam=sub(cond(rows,C,La),cond(rows,Ai,Lc));
     ok(eq(ent(rows,C),add(add(sub(cond(rows,Ai,G),mi(rows,Ai,S,G)),mi(rows,C,L,Z)),seam)),"nonzero carry signed balance");carryCases++;
   }
 }
 return {signed,synergy,prefixSteps,stageChecks,escaped,carryChecks,carryCases,summary};
}
console.log(JSON.stringify(ledgerProbe(),null,2));
