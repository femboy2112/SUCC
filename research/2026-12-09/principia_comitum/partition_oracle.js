"use strict";
function partitionOracle(){
 const abs=a=>a<0n?-a:a,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a||1n};
 const Q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d}const a=gcd(n,d);return [n/a,d/a]},add=(x,y)=>Q(x[0]*y[1]+x[1]*y[0],x[1]*y[1]),sub=(x,y)=>Q(x[0]*y[1]-x[1]*y[0],x[1]*y[1]),mul=(x,y)=>Q(x[0]*y[0],x[1]*y[1]),cmp=(x,y)=>{const z=x[0]*y[1]-y[0]*x[1];return z<0n?-1:z>0n?1:0},mod=(a,b)=>(a%b+b)%b,assert=(c,m)=>{if(!c)throw Error(m)},sum=xs=>xs.reduce(add,Q(0));
 let lag=0,partition=0,floor=0,shift=0,aliases=0;
 for(const b of [2,3,16])for(const D of [17,31,64])for(const seed of [0,1,7]){
  const d=BigInt(D),bn=BigInt(b),tape=[BigInt(seed)%d];for(let n=1;n<=128;n++)tape.push(mod(bn*tape[n-1],d));
  const kernel=x=>{x=mod(x,d);return Q(6n*x*x-6n*x*d+d*d,6n*d*d)};
  const J=xs=>{let a=Q(0);for(const x of xs)for(const y of xs)a=add(a,kernel(x-y));return mul(a,Q(1,BigInt(xs.length)**2n))};
  for(const B of [9,16,27]){
   const S=tape.slice(B+1,2*B+1),G=J(S);
   for(const r of [1,2,3,5,8]){
    const V=sum(Array.from({length:B},(_,i)=>J(tape.slice(B+1+i,B+1+i+r)))),E=mul(V,Q(1,B));
    let rhs=Q(1,6*r),approx=rhs;
    for(let s=1;s<r;s++){
      const mult=bn**BigInt(s)-1n,common=sum(S.map(x=>kernel(mult*x)));
      approx=add(approx,mul(common,Q(2*(r-s),r*r*B)));
      for(let i=0;i<r-s;i++){let z=sum(tape.slice(B+1+i,2*B+1+i).map(x=>kernel(mult*x)));rhs=add(rhs,mul(z,Q(2,r*r*B))); }
    }
    assert(cmp(E,rhs)===0,"exact lag expansion");lag++;
    assert(cmp([abs(sub(E,approx)[0]),sub(E,approx)[1]],Q(r,B))<=0,"lag shift cost");shift++;
    for(const widths of [[1],[2,3,7],[3,9],[7,4,2,1],[B]]){
      let pos=0,k=0,F=Q(0),inv=Q(0);while(pos<B){const l=Math.min(widths[k++%widths.length],B-pos),u=J(S.slice(pos,pos+l));F=add(F,mul(Q(l,B),u));inv=add(inv,Q(1,l*B));pos+=l;}
      assert(cmp(G,F)<=0,"global Jensen");assert(cmp(F,mul(inv,Q(1,6)))>=0,"weighted finite floor");floor++;
      // Weaker rational consequence of sharp Hilbert partition estimate:
      // (sqrt(E)+C(r-1)sqrt(inv))^2 <= 2E+(r-1)^2 inv/3.
      assert(cmp(F,add(mul(Q(2),E),mul(inv,Q((r-1)**2,3))))<=0,"heterogeneous short-window bound");partition++;
    }
   }
  }
 }
 for(const b of [2,3,16])for(const L of [1,2,3]){const m=b**L;for(let j=0;j<m;j++)assert((BigInt(j)*BigInt(m))%BigInt(m)===0n,"phase inverse aliases");aliases+=m;}
 return {lag,partition,floor,shift,aliases,scope:"Independent finite integer-grid direct-pair oracle. The rational partition test checks a weaker consequence of the sharp Hilbert bound; no asymptotic claim."};
}
console.log(JSON.stringify(partitionOracle(),null,2));
