/* Exact focused controls, node probe.js */
const run = function run(){
 let checks=0;const ok=(v,m)=>{if(!v)throw Error(m);checks++};
 // finite-control interpreter, HALT absorbing in time evolution; both branches explicit.
 const direct=(p,s)=>{let [l,x,y]=s,i=p[l];if(i[0]==="H")return s;let c=i[1]===0?x:y;if(i[0]==="I")return [i[2],x+(i[1]===0?1:0),y+(i[1]===1?1:0)];return c===0?[i[2],x,y]:[i[3],x-(i[1]===0?1:0),y-(i[1]===1?1:0)]};
 const key=s=>s.join(","),parse=k=>k.split(",").map(Number),add=(m,k,v)=>m.set(k,(m.get(k)||0)+v);
 // Independent generating-function implementation, each control sector polynomial; no direct step call.
 function analytic(p,dist){
   let out=new Map();
   for(let l=0;l<p.length;l++){
     let i=p[l],poly=new Map();
     for(let [k,v] of dist){let [j,x,y]=parse(k);if(j===l)add(poly,`${x},${y}`,v)}
     if(i[0]==="H"){for(let [k,v] of poly)add(out,`${l},${k}`,v);continue}
     // multiplication by z_i, coefficient evaluation at 0, divided difference
     let z=new Map(),nonzero=new Map();
     for(let [k,v] of poly){let r=k.split(",").map(Number);
       if(i[0]==="I"){r[i[1]]++;add(out,`${i[2]},${r.join(",")}`,v);}
       else if(r[i[1]]===0)add(z,r.join(","),v);
       else {r[i[1]]--;add(nonzero,r.join(","),v)}
     }
     if(i[0]==="D"){for(let [k,v] of z)add(out,`${i[2]},${k}`,v);for(let [k,v] of nonzero)add(out,`${i[3]},${k}`,v)}
   }return out;
 }
 function compare(a,b){ok(a.size===b.size&&[...a].every(([k,v])=>b.get(k)===v),"polynomial intertwiner")}
 let program=[["D",0,2,1],["I",1,0],["H"]];let runs=0;
 for(let x=0;x<40;x++)for(let y=0;y<16;y++){let s=[0,x,y],m=new Map([[key(s),1]]);for(let n=0;n<2*x+1;n++){s=direct(program,s);m=analytic(program,m);compare(m,new Map([[key(s),1]]));}ok(key(s)===`2,0,${x+y}`,"addition");runs++}
 // Exhaustive deterministic random-like programs with arbitrary jumps, mixture and observable duality.
 let state=712367;const rnd=n=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return state%n};
 let programs=0,duality=0;
 for(let t=0;t<128;t++){
   let p=Array.from({length:5},(_,i)=>i===4?["H"]:rnd(2)===0?["I",rnd(2),rnd(5)]:["D",rnd(2),rnd(5),rnd(5)]);
   let m=new Map();for(let j=0;j<24;j++)add(m,key([rnd(5),rnd(9),rnd(9)]),1+j);
   let effect=s=>s[0]*7+s[1]*s[1]-3*s[2];
   for(let n=0;n<24;n++){
     let d=new Map(),left=0;for(let [k,v] of m){let s=direct(p,parse(k));add(d,key(s),v);left+=v*effect(s)}
     let a=analytic(p,m);compare(a,d);let right=[...a].reduce((sum,[k,v])=>sum+v*effect(parse(k)),0);ok(left===right,"state effect duality");duality++;m=a;
   }programs++;
 }
 // Shortened Collatz transfer via even/odd polynomial substitution in w, then z=w^2.
 let collatz=0;
 for(let N=1;N<=250;N++){
   let p=new Map(),target=new Map(),even=new Map(),odd=new Map();
   for(let n=1;n<=N;n++){let v=1+(n*n+N)%11;add(p,n,v);add(target,n%2===0?n/2:(3*n+1)/2,v);add(n%2===0?even:odd,n,v)}
   let w=new Map();for(let [n,v] of even)add(w,n,v);for(let [n,v] of odd)add(w,3*n+1,v);
   let z=new Map();for(let [n,v] of w){ok(n%2===0,"polynomial even power");add(z,n/2,v)}
   compare(z,target);collatz++;
 }
 // Killed transfer: generate exact first passage to 1 using mixture of actual seeds, no finite state cutoff.
 const T=n=>n%2===0?n/2:(3*n+1)/2;
 let live=new Map(),stopped=new Map(),count=0;
 for(let x=2;x<=1000;x++)add(live,x,1);
 for(let k=1;k<=200;k++){let next=new Map();for(let [x,w] of live){let y=T(x);if(y===1)add(stopped,k,w);else add(next,y,w)}live=next;}
 let individual=new Map();
 for(let x=2;x<=1000;x++){let y=x;for(let k=1;k<=200;k++){y=T(y);if(y===1){add(individual,k,1);count++;break}}}
 compare(stopped,individual);ok([...live.values()].reduce((a,b)=>a+b,0)+count===999,"mass conservation");
 // rational principal-angle identity: c=(u²-v²)/(u²+v²), s=2uv/(u²+v²), gamma=u/v
 let angles=0;
 for(let u=2n;u<=60n;u++)for(let v=1n;v<u;v++){let d=u*u+v*v,c=u*u-v*v,s=2n*u*v;
   ok(s*v===(d-c)*u,"cot half-angle");ok(d*2n*v*v===(d-c)*(u*u+v*v),"guard susceptibility");angles++}
 // Radix spectral rails: U multiplies h by b, L kills primitive h, L U = I.
 let rails=0;for(let b=2;b<=16;b++)for(let h=-200;h<=200;h++){
 let U=x=>b*x,L=x=>x%b===0?x/b:null;
 ok(L(U(h))===h,"LU identity");let f=L(h);ok((f===null?null:U(f))===(h%b===0?h:null),"primitive defect");rails++;
 }
 return {checks,additionRuns:runs,programs,duality,collatzPolynomials:collatz,collatzStoppedBy200:count,angles,rails,firstPassageHistogram:[...stopped].sort((a,b)=>a[0]-b[0])}
};
console.log(JSON.stringify(run(),null,2));
