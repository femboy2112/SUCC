// Exact BigInt checks for the SUCC/FUCC rotation; node verify_succ_fucc_rotation.js
function verifySuccFuccRotation(){
 const assert=(c,m)=>{if(!c)throw Error(m)};
 const mod=(x,d)=>(x%d+d)%d;
 const pow=(a,n)=>a**BigInt(n);
 const C=x=>x%2n?(3n*x+1n)/2n:x/2n;
 const replay=(x,m)=>{let w="",s=0,c=0n,A=1n;for(let j=0;j<m;j++){let b=x%2n;w+=String(b);s+=Number(b);c=(b?3n*c:c)+b*A;x=C(x);A*=2n}return {x,w,s,c}};
 function acc(M,k,v){const t=(M.get(k)||0n)+v;if(t)M.set(k,t);else M.delete(k)}
 const equal=(F,G)=>F.size===G.size&&[...F].every(([k,v])=>G.get(k)===v);
 const dot=(F,G)=>[...F].reduce((s,[k,v])=>s+v*(G.get(k)||0n),0n);
 function E(F,d){return new Map([...F].map(([k,v])=>[k*d,v]))}
 function M(F,c){return new Map([...F].map(([k,v])=>[k+c,v]))}
 function adjE(F,d){return new Map([...F].filter(([k])=>k%d===0n).map(([k,v])=>[k/d,v]))}
 const forward=(F,A,B,c)=>adjE(M(E(F,B),c),A);
 const backward=(G,A,B,c)=>adjE(M(E(G,A),-c),B);
 function inverse(a,m){if(m===1n)return 0n;let r=m,s=a,t=0n,u=1n;while(s){const q=r/s;[r,s]=[s,r-q*s];[t,u]=[u,t-q*u]}assert(r===1n,"not coprime");return mod(t,m)}
 const basis=x=>new Map([[x,1n]]);
 function sum(F,G){let H=new Map(F);for(const [k,v] of G)acc(H,k,v);return H}
 const f=new Map(Array.from({length:91},(_,j)=>[BigInt(j+1),BigInt((j*17)%13-6)]).filter(([k,v])=>v));
 const g=new Map(Array.from({length:53},(_,j)=>[BigInt(j+1),BigInt((j*11)%9-4)]).filter(([k,v])=>v));
 let words=[{s:0,c:0n,w:""}],A=1n;
 let branch=0,adjoint=0,wordChecks=0,bankChecks=0,pointChecks=0,boostChecks=0,markedChecks=0,rotations=0,rowChecks=0;
 const counts=[];
 for(let m=0;m<=10;m++){
   let forwardBank=new Map(),backwardBank=new Map();
   let inRes=new Set(),marked=new Map(),fProjection=new Map();
   let bank=Array.from({length:m+1},()=>new Map());
   for(const {s,c,w} of words){
     const B=pow(3n,s);
     acc(bank[s],c,1n);
     const r0=mod(-inverse(B,A)*c,A),r=r0||A;
     const y=(B*r+c)/A;
     assert(B*r+c===A*y&&r>=1n&&r<=A&&y>=1n&&y<=B,"minimal positive cylinder");
     assert(!inRes.has(r),"source cylinder collision");inRes.add(r);
     const outRes=mod(inverse(A,B)*c,B)||B;
     assert(y===outRes,"reciprocal output cylinder");
     const fw=forward(f,A,B,c),bw=backward(g,A,B,c);
     assert([...fw.keys()].every(n=>n>0n)&&[...bw.keys()].every(n=>n>0n),"positive boundary");
     assert(dot(fw,g)===dot(f,bw),"adjoint law");adjoint++;
     forwardBank=sum(forwardBank,fw);backwardBank=sum(backwardBank,bw);
     // Exact branch partial-isometry products on basis points; all distinct marks.
     for(const t of [0n,1n,3n]){
       const x=r+A*t,yy=y+B*t;
       const rr=replay(x,m);
       assert(rr.x===yy&&rr.w===w&&rr.c===c&&rr.s===s,"actual word/cylinder");
       assert(equal(forward(basis(x),A,B,c),basis(yy))&&equal(backward(basis(yy),A,B,c),basis(x)),"reciprocal branch");
       assert(equal(backward(forward(basis(x),A,B,c),A,B,c),basis(x)),"branch initial projector");
       assert(equal(forward(backward(basis(yy),A,B,c),A,B,c),basis(yy)),"branch final projector");
       // x_* = c/(A-B); centered boost B/A. Avoid division even at m=0.
       if(A!==B){
         const u=(A-B)*x-c,v=(A-B)*yy-c;
         assert(A*v===B*u,"centered boost");
         const xi=7n;assert(v*A*xi===u*B*xi,"dual pairing after reciprocal boost");boostChecks++;
       }
       wordChecks++;
     }
     if(A>1n)assert(forward(basis(r+1n),A,B,c).size===0,"wrong binary aperture");
     if(B>1n)assert(backward(basis(y+1n),A,B,c).size===0,"wrong ternary aperture");
     for(const [yy,v] of fw){
       const key=w+":"+yy;
       assert(!marked.has(key),"marked collision");marked.set(key,v);
       const x=(A*yy-c)/B;
       assert(f.get(x)===v,"marked inverse");
       acc(fProjection,x,v);markedChecks++;
     }
     branch++;
   }
   assert(BigInt(inRes.size)===A,"incomplete binary partition");
   assert(equal(fProjection,f),"marked isometry input recovery");
   assert([...marked.values()].reduce((s,v)=>s+v*v,0n)===dot(f,f),"marked norm");
   // Apply the signal bank as one multiplier, not one operator per word.
   let ff=new Map(),gg=new Map();
   for(let s=0;s<bank.length;s++){
     const B=pow(3n,s);
     const multiply=(X,sign)=>{let H=new Map();for(const [a,v] of X)for(const [c,k] of bank[s])acc(H,a+sign*c,v*k);return H};
     ff=sum(ff,adjE(multiply(E(f,B),1n),A));
     gg=sum(gg,adjE(multiply(E(g,A),-1n),B));
   }
   assert(equal(ff,forwardBank)&&equal(gg,backwardBank),"compiled bank vs individual words");
   let directF=new Map(),directG=new Map();
   for(const [x,v] of f)acc(directF,replay(x,m).x,v);
   for(const [y,v] of g){
     let pred=new Set([y]);
     for(let j=0;j<m;j++){let next=new Set();for(const z of pred){next.add(2n*z);if((2n*z-1n)%3n===0n)next.add((2n*z-1n)/3n)}pred=next}
     for(const x of pred)acc(directG,x,v);
   }
   assert(equal(ff,directF)&&equal(gg,directG),"bank vs literal forward/backward maps");bankChecks++;
   for(let y=1n;y<=32n;y++){
     let pred=0n;for(const {s,c} of words)if((A*y-c)%pow(3n,s)===0n)pred++;
     let d=new Set([y]);for(let j=0;j<m;j++){let k=new Set();for(const z of d){k.add(2n*z);if((2n*z-1n)%3n===0n)k.add((2n*z-1n)/3n)}d=k}
     assert(pred===BigInt(d.size),"row multiplicity");rowChecks++;
   }
   // Construct quarter-turn on source + admitted marked output; compare four steps.
   const V=F=>{let H=new Map();for(const [x,v] of F){const rr=replay(x,m);H.set(rr.w+":"+rr.x,v)}return H};
   const VT=G=>{let H=new Map();for(const [k,v] of G){let [w,ys]=k.split(":");let c=0n,s=0,a=1n;for(const ch of w){let b=BigInt(ch);c=(b?3n*c:c)+b*a;a*=2n;s+=Number(b)}const y=BigInt(ys),B=pow(3n,s);assert((a*y-c)%B===0n,"illegal output mark");const x=(a*y-c)/B;assert(x>0n,"bad mark");acc(H,x,v)}return H};
   const neg=F=>new Map([...F].map(([k,v])=>[k,-v]));
   const J=([F,G])=>[neg(VT(G)),V(F)];
   let p=[f,V(g)],q=J(J(p));assert(equal(q[0],neg(p[0]))&&equal(q[1],neg(p[1])),"quarter-turn square");q=J(J(q));assert(equal(q[0],p[0])&&equal(q[1],p[1]),"four rotations");rotations++;
   for(const [x,v] of f){const r=replay(x,m);assert(marked.get(r.w+":"+r.x)===v,"literal marked source");pointChecks++}
   counts.push({m,words:words.length,preimagesOfOne:words.filter(({s,c})=>(A-c)%pow(3n,s)===0n).length});
   if(m===10)break;
   words=words.flatMap(({s,c,w})=>[{s,c,w:w+"0"},{s:s+1,c:3n*c+A,w:w+"1"}]);A*=2n;
 }
 // Distinct inputs 3 and 10 merge at 5 without marks. Signed cancellation.
 const h=new Map([[3n,1n],[10n,-1n]]);
 const P=F=>sum(adjE(F,2n),adjE(M(E(F,3n),1n),2n));
 assert(P(h).size===0&&dot(h,h)===2n,"unmarked loss control");
 assert(equal(P(basis(3n)),basis(5n))&&equal(P(basis(10n)),basis(5n)),"known merge");
 return {branches:branch,adjoint_identities:adjoint,word_lift_checks:wordChecks,compiled_bank_checks:bankChecks,marked_point_checks:pointChecks,centered_boost_checks:boostChecks,marked_coefficients:markedChecks,quarter_turn_checks:rotations,row_multiplicity_checks:rowChecks,unmarked_collision_controls:1,counts};
}
console.log(JSON.stringify(verifySuccFuccRotation(),null,2));
