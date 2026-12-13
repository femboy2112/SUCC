// Actual positive shortened Collatz delayed retrieval; finite controls, no convergence inference.
function native(){
 const ok=(v,m)=>{if(!v)throw Error(m)};
 const T=x=>x%2n?(3n*x+1n)/2n:x/2n;
 const mod=(x,m)=>(x%m+m)%m;
 let ensembles=0,seeds=0,clocks=0,codeChecks=0,delayedPairs=0;
 for(let k=1;k<=7;k++){
  let D=3n**BigInt(k),m=0;while(2n**BigInt(m)<D)m++;
  for(let L of [k,k+1,k+5,k+17,k+64]){
   let pow=2n**BigInt(L),codes=new Set(),shortCodes=new Set(),initial=new Set(),atK=new Set(),atL=new Set();
   let p=3n**BigInt(L);
   for(let h=1n;h<=D;h++){
    let x=pow*h-1n; initial.add(mod(x,D).toString());
    for(let j=0;j<=L;j++){
     ok(x===3n**BigInt(j)*2n**BigInt(L-j)*h-1n,"exact native path");
     if(j===k)atK.add(mod(x,D).toString());
     if(j===L){atL.add(mod(x,D).toString());break;}
     ok(x%2n===1n,"common odd prefix"); x=T(x);clocks++;
    }
    let code="",at=x;
    for(let j=0;j<m;j++){code+=(at%2n).toString();at=T(at)}
    codes.add(code);shortCodes.add(code.slice(0,m-1));codeChecks++;
    if(h===1n||h===2n){ok(x===p*h-1n,"endpoint");}
    seeds++;
   }
   ok(initial.size===Number(D)&&atK.size===1&&atL.size===1,"ternary erasure");
   ok(codes.size===Number(D)&&shortCodes.size===2**(m-1),"binary retrieval cardinality");
   let a=pow-1n,b=2n*pow-1n;
   for(let j=0;j<L;j++){ok(a%2n===b%2n,"no early binary distinction");a=T(a);b=T(b);}
   ok(a%2n!==b%2n,"delayed return");delayedPairs++;ensembles++;
  }
 }
 return {ensembles,seeds,clocks,codeChecks,delayedPairs};
}
console.log(JSON.stringify(native(),null,2));
