// Exact modular crossing, hexagon, braid and monodromy checks on the literal BBP phases.
function probe(){
 const ok=(v,m)=>{if(!v)throw Error(m)};
 const mod=(a,b)=>(a%b+b)%b;
 function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a}
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),frac=a=>Q(mod(a[0],a[1]),a[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const grades=Array.from({length:25},(_,i)=>[BigInt(Math.floor(i/5)-2),BigInt(i%5-2)]);
 const sum=(g,h)=>[g[0]+h[0],g[1]+h[1]];
 const pair=(g,h)=>g[0]*h[1];
 const sym=(g,h)=>pair(g,h)+pair(h,g);
 let U=Q(0),prev=Q(0),clocks=0,hexagons=0,yb=0,echoes=0,orderChecks=0;
 for(let n=1n;n<=64n;n++){
   const force=[Q(4n,8n*n-7n),Q(-2n,8n*n-4n),Q(-1n,8n*n-3n),Q(-1n,8n*n-2n)].reduce(add,Q(0));
   U=frac(add(mul(Q(16),U),force));const [a,q]=U;
   const phase=e=>mod(a*e,q);
   ok(eq(U,frac(add(mul(Q(16),prev),force))),"clock law");
   ok(gcd(a,q)===1n,"reduced raw phase");
   for(const g of grades)for(const h of grades){
     let j=3n,theta=0n;
     // D(am) K_h D(am)^-1 K_h^-1, right-to-left.
     j-=h[1];theta-=a*g[0]*j;j+=h[1];theta+=a*g[0]*j;
     ok(j===3n&&mod(theta,q)===phase(pair(g,h)),"Weyl crossing");
     ok(mod(phase(pair(g,h))+phase(pair(h,g)),q)===phase(sym(g,h)),"double crossing");
     echoes++;
     for(const k of grades.filter((_,i)=>i%6===0)){
       ok(phase(pair(sum(g,h),k))===mod(phase(pair(g,k))+phase(pair(h,k)),q),"hexagon 1");
       ok(phase(pair(g,sum(h,k)))===mod(phase(pair(g,h))+phase(pair(g,k)),q),"hexagon 2");
       hexagons+=2;
       function word(seq){let x=[g,h,k],v=0n;for(let i of seq){v=mod(v+phase(pair(x[i],x[i+1])),q);[x[i],x[i+1]]=[x[i+1],x[i]]}return [v,x];}
       let l=word([0,1,0]),rr=word([1,0,1]);
       ok(l[0]===rr[0]&&l[1].every((v,i)=>v===rr[1][i]),"Yang Baxter");
       yb++;
     }
   }
   for(let h of [-19n,-7n,0n,1n,5n,16n,64n]){
     let d=q/gcd(q,h);
     ok(mod(a*h*d,q)===0n && gcd(a*h/gcd(q,h),d)===1n,"exact monodromy order");
     orderChecks++;
   }
   prev=U;clocks++;
 }
 // Exhaust the finite charge radical, not the enormous actual denominators.
 let radicalCases=0,radicalTests=0;
 for(let q=1n;q<=29n;q++)for(let a=0n;a<q;a++)if(gcd(a,q)===1n){
   for(let m=0n;m<q;m++)for(let n=0n;n<q;n++){
     ok((mod(a*m,q)===0n&&mod(a*n,q)===0n)===(m===0n&&n===0n),"transparent grade");
     radicalTests++;
   }radicalCases++;
 }
 return {clocks,hexagons,yb,echoes,orderChecks,radicalCases,radicalTests};
}
console.log(JSON.stringify(probe(),null,2));
