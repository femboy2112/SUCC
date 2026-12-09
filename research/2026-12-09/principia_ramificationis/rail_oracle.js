"use strict";
function railOracle(){
 const check=(x,m)=>{if(!x)throw Error(m)},mod=(a,m)=>(a%m+m)%m;
 let paths=0,words=0,unique=0,entropy=0,phase=0,controls=0;const rows=[];
 // Exhaustively compare brute force internal carry paths with unique backward division.
 for(const q of [2,3,4])for(const L of [1,2,3]){
  const P=q**L,D=[];
  function visit(j){if(j<L){for(let d=-1;d<=3*q-1;d++){D.push(d);visit(j+1);D.pop();}return;}
   const A=D.reduce((s,d)=>q*s+d,0),all=[];
   function brute(ms){if(ms.length<L+1){for(let m=0;m<3;m++)brute([...ms,m]);return;}let c=[];for(let r=0;r<L;r++){let d=D[r]-q*ms[r]+ms[r+1];if(d<0||d>=q)return;c.push(d);}
    const C=c.reduce((s,d)=>q*s+d,0);check(A===C+P*ms[0]-ms[L],"telescoping");all.push([ms[L],C,ms[0]].join(":"));paths++;}
   brute([]);let back=[];
   for(let end=0;end<3;end++){let m=end,C=0,scale=1,ok=true;for(let j=L-1;j>=0;j--){let z=D[j]+m,c=mod(z,q);m=(z-c)/q;if(m<0||m>2){ok=false;break;}C+=scale*c;scale*=q;}if(ok)back.push([end,C,m].join(":"));}
   check(all.sort().join("|")===back.sort().join("|"),"brute vs reverse");check(all.length<=3,"three boundary branches");words++;unique++;
  }visit(0);
 }
 // Raw current entropy can be log q per symbol while output digits use only half alphabet.
 for(const q of [4,8,16,256])for(const L of [1,2,3].filter(L=>q**L<=4096)){
  const hist=new Map();let total=0;
  function cwalk(cs){if(cs.length<L){for(let d=1;d<=q/2;d++)cwalk([...cs,d]);return;}function mwalk(ms){if(ms.length<L+1){for(let m=0;m<2;m++)mwalk([...ms,m]);return;}
    const D=cs.map((d,j)=>d+q*ms[j]-ms[j+1]),key=D.join(",");
    for(let j=0;j<L;j++){check(Math.floor(D[j]/q)===ms[j],"recover carry");if(j<L-1)check(D[j]-q*ms[j]+Math.floor(D[j+1]/q)===cs[j],"recover all but last digit");}
    hist.set(key,(hist.get(key)||0)+1);total++;
   }mwalk([]);}cwalk([]);
  let H=0;for(const n of hist.values()){let p=n/total;H-=p*Math.log(p);}
  check(H>=L*Math.log(q)-(Math.log(q/2))-1e-9&&H<=(L*Math.log(q)+Math.log(2))+1e-9,"raw entropy rate bounds");entropy++;rows.push({q,L,rawEntropyRate:H/L,canonicalRate:Math.log(q/2),target:Math.log(q)});
 }
 // Phase-code success vs entropy and fidelity bounds; exact counts, numeric sqrt/log.
 for(const q of [2,4,16,256])for(const kind of [0,1,2,3,4]){
  const v=Array.from({length:q},(_,i)=>kind===0?1:kind===1?(i===0?1:0):kind===2?(i%2===0?1:0):kind===3?i+1:(i*i+3)%13);
  let N=v.reduce((a,b)=>a+b,0),p=v.map(x=>x/N),F=p.reduce((a,x)=>a+Math.sqrt(x/q),0)**2,K=p.reduce((a,x)=>a+(x?x*Math.log(x*q):0),0),tv=.5*p.reduce((a,x)=>a+Math.abs(x-1/q),0);
  check(1-F<=K+1e-10,"KL lower");check(K<=8*q*(1-F)+1e-9,"KL upper");check(tv*tv<=1-F+1e-10,"TV fidelity");phase+=3;
  if(kind===0)check(Math.abs(F-1)<1e-12,"uniform distinguishability");if(kind===1)check(Math.abs(F-1/q)<1e-12,"orthogonal path false-pass");controls++;
 }
 return {paths,words,unique,entropy,phase,controls,rows,scope:"Exact carry brute force and synthetic integer counts. Entropy and phase-code inequalities evaluated numerically only; theorem proof is analytic."};
}
console.log(JSON.stringify(railOracle(),null,2));
