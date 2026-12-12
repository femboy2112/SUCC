// Exact integer/Fraction-style FUCC spiral regression; Node.js, no dependencies.
function spiralProbe(){
 const assert=(ok,m)=>{if(!ok)throw Error(m)};
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
 const f=(a,b=1n)=>{const g=gcd(a,b);return [a/g,b/g]};
 const eq=([a,b],[c,d])=>a*d===b*c;
 const sub=([a,b],[c,d])=>f(a*d-b*c,b*d);
 const mul=([a,b],[c,d])=>f(a*c,b*d);
 const mod=(a,m)=>(a%m+m)%m;
 const val=(a,p)=>{if(!a)throw Error("zero valuation");let j=0;while(a%p===0n){a/=p;j++}return j};
 const T=x=>x%2n?(3n*x+1n)/2n:x/2n;
 const C=x=>{let K=0n,M=1n;for(let j=0;j<2000;j++){if(x===1n)return f(3n*K+2n,3n*M);K=2n*K+x%2n;M*=2n;x=T(x)}throw Error("finite trajectory cap")};
 let railChecks=0,couplingChecks=0,pairs=0,residuePermutations=0,pruning=0;
 for(let y=1n;y<=127n;y+=2n){
   if(y%3n===0n){for(let k=1;k<=12;k++)assert(((1n<<BigInt(k))*y-1n)%3n!==0n,"sterile");continue}
   const k0=y%3n===1n?2:1;
   let x=((1n<<BigInt(k0))*y-1n)/3n;
   const cy=C(y);
   let xs=[];
   for(let t=0;t<27;t++){
     let k=k0+2*t,M=1n<<BigInt(k),d=3n*x+1n;
     assert(d===M*y&&x%2n===1n&&val(d,2n)===k,"inverse return");
     let z=x;for(let j=0;j<k;j++){assert(z%2n===(j===0?1n:0n),"prefix");z=T(z)}
     assert(z===y,"endpoint");
     const cx=C(x),center=sub(cx,f(1n,2n));
     assert(eq(center,mul(cy,f(1n,M))),"readout");
     assert(eq(mul(f(3n*x+1n,3n),center),mul(f(y,3n),cy)),"reciprocal product");
     xs.push(x);x=4n*x+1n;railChecks++;couplingChecks++;
   }
   for(let i=0;i<27;i++)for(let j=i+1;j<27;j++){
     assert(val(xs[j]-xs[i],3n)===val(BigInt(j-i),3n),"3adic isometry");pairs++;
   }
   for(let r=1;r<=5;r++){
     let L=3n**BigInt(r),seen=new Set(),dead=0n;
     let x=mod(xs[0],L);
     for(let t=0n;t<L;t++){seen.add(x.toString());if(x%3n===0n)dead++;x=mod(4n*x+1n,L)}
     assert(BigInt(seen.size)===L&&x===mod(xs[0],L),"residue full period");residuePermutations++;
     assert(dead===L/3n,"pruning");pruning++;
   }
 }
 // Complete word exact inverse endpoint congruence: enumerate gap words and solve
 // 2^K y - B = 3^m x. Every endpoint residue is a unit.
 let words=0,lifts=0;
 for(let m=1;m<=4;m++)for(let i=0;i<4**m;i++){
   let gaps=Array.from({length:m},(_,j)=>1+((i>>(2*j))&3));
   let B=0n,K=0;
   for(let j=0;j<m;j++){B=3n*B+(1n<<BigInt(K));K+=gaps[j]}
   const M=3n**BigInt(m),P=1n<<BigInt(K);
   let r=0n;while(mod(P*r-B,M)!==0n)r++;
   assert(r%3n!==0n,"unit endpoint");
   let y=r;if(y%2n===0n)y+=M;
   for(let j=0;j<3;j++,y+=2n*M){
     let x=(P*y-B)/M;
     if(x<=0n)continue;
     let z=x;
     for(let k of gaps){let u=3n*z+1n;assert(z%2n===1n&&val(u,2n)===k,"gap legality");z=u/(1n<<BigInt(k))}
     assert(z===y,"multi endpoint");lifts++;
   }words++;
 }
 return {railChecks,couplingChecks,ternaryDistancePairs:pairs,residuePermutations,pruning,multiGapWords:words,multiGapLifts:lifts};
}
console.log(JSON.stringify(spiralProbe(),null,2));
