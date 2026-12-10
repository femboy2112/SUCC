"use strict";
function echoProbe(){
 const assert=(x,m)=>{if(!x)throw Error(m)},mod=(a,b)=>(a%b+b)%b,abs=a=>a<0n?-a:a,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a||1n};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]},add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),eq=(a,b,m)=>assert(a[0]===b[0]&&a[1]===b[1],m),v2=x=>{if(!x)return Infinity;let v=0;while(x%2n===0n){x/=2n;v++}return v},lcm=(a,b)=>a/gcd(a,b)*b;
 const inv=(a,m)=>{if(m===1n)return 0n;let b=m,x=1n,y=0n;a=mod(a,m);while(b){const q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}assert(a===1n,"unit");return mod(x,m)},pow=(a,n,m)=>{if(n<0n){a=inv(a,m);n=-n;}let r=1n;for(a=mod(a,m);n;n>>=1n,a=a*a%m)if(n&1n)r=r*a%m;return r},red=(a,m)=>mod(a[0]*inv(a[1],m),m),pow16=k=>16n**BigInt(k);
 const lp=[[7,60],[4,-30],[3,-15],[2,-15]],lm=[[6,-60],[5,-30],[4,-30],[1,15]];
 const gp=n=>lp.map(([a,c])=>Q(c,8*n-a)).reduce(add,Q(0)),gm=n=>lm.map(([a,c])=>Q(c,(8*n-a)*(a===1?2:1))).reduce(add,Q(0));
 let timing=0,fold=0,depth=0,witness=0,grid=0,sign=0,branch=0;
 for(const alpha of [Q(1,5),Q(1,2),Q(15,17),Q(9,10)])for(const t of [Q(1),Q(5,3),Q(12)]){
  const hit=div(t,sub(Q(1),alpha)),ret=mul(add(Q(1),alpha),hit);
  eq(sub(hit,t),mul(alpha,hit),"outward null");eq(sub(ret,hit),mul(alpha,hit),"return null");eq(div(ret,t),div(add(Q(1),alpha),sub(Q(1),alpha)),"echo");timing+=3;
 }
 const Kmax=64,ap=[Q(0)],am=[Q(0)],bp=[Q(0)],bm=[Q(0)];
 for(let K=1;K<=Kmax;K++){
  for(const [f,u,g] of [[ap,bp,gp],[am,bm,gm]]){
   f.push(add(f[K-1],div(g(K),Q(pow16(K)))));
   u.push(sub(u[K-1],mul(Q(pow16(K-1)),g(1-K))));
   assert(v2(f[K][0])-v2(f[K][1])===v2(BigInt(K))-4*K,"forward conductor");
   assert(v2(u[K][0])-v2(u[K][1])===v2(BigInt(K))+4*K,"backward valuation");depth+=2;
  }
 }
 // Independent literal source pulse scan: inspect integer row addresses, not folded coefficient table.
 // For every eligible p, K, scan all actual positive and negative rows through Kp and use
 // a native p-primary unscaled coordinate at each chosen lag. Sparse modular sum, no full R_n giant numerator.
 const rows=[];
 for(const p of [101,103,107,109,131,137,263,269,521,523,541,547]){
  const P=BigInt(p),f=p%4===1?ap:am,u=p%4===1?bp:bm;
  for(const K of [1,2,3,4,8,16,32,64].filter(K=>8*K+7<p)){
   const N=K*p,qs=[0,Math.floor(K/2),K],results=[];
   // scan by actual integer rows, for both signed rails, independently
   let a=0n,b=0n;
   for(let n=1;n<=N;n++)for(const [j,c]of lp){const A=8*n-j;if(A%p===0){assert(A%(p*p)!==0,"depth one");a=mod(a+BigInt(c)*inv(BigInt(A/p),P)*pow(16n,-BigInt(n),P),P);}}
   for(let n=-N+1;n<=0;n++)for(const [j,c]of lp){const A=8*n-j;if(A%p===0){assert(A%(p*p)!==0,"depth one negative");b=mod(b-BigInt(c)*inv(BigInt(A/p),P)*pow(16n,-BigInt(n),P),P);}}
   assert(a===red(f[K],P)&&b===red(u[K],P),"full fold");fold+=2;
   for(const ell of qs){
    const n=N-ell;let aa=0n,bb=0n;for(const [j,c]of lp){
     // All lane multiples are enumerated via residue arithmetic, direct independent formula.
     for(let m=1;m<=8*K;m++){
      if((m*p+j)%8===0){const s=(m*p+j)/8;if(s<=n){aa=mod(aa+BigInt(c)*inv(BigInt(m),P)*pow(16n,BigInt(n-s),P),P);}}
      if((-m*p+j)%8===0){const s=(-m*p+j)/8;if(s>=-n+1&&s<=0){bb=mod(bb+BigInt(c)*inv(BigInt(m),P)*pow(16n,BigInt(-n-s),P),P);}}
     }
    }
    const F=mul(f[K],Q(pow16(K-ell))),U=div(u[K],Q(pow16(K-ell)));
    assert(aa===red(F,P)&&bb===red(U,P),"unscaled lag fold");fold+=2;
    const rd=v2(F[1]);assert(rd===Math.max(0,4*ell-v2(BigInt(K))),"renewed conductor");depth++;
    // matched dyadic seed witness, at the top lag: p-primary charge unchanged
    if(ell===K){for(const s of [Q(1,256),Q(3,4096),Q(-7,16)]){
      const eta=p%4===1?1:-1,C=add(ap[K],am[K]);const sh=add(ap[K],s);
      const expr=mod(aa-BigInt(eta)*red(sh,P)-(eta===-1?red(C,P):0n),P);
      assert(expr===mod(-BigInt(eta)*red(s,P),P),"integral boundary witness");witness++;
    }}
    results.push({ell,charge:String(aa),denomDepth:rd});
   }
   if([101,263,547].includes(p)&&[1,8,16,64].includes(K))rows.push({p,K,results});
  }
 }
 // Independent finite conditional grid oracle. Test exact reduced target denominator,
 // retain odd labels and the older binary depth. No enumerate exponential grids.
 for(const [f,u]of [[ap,bp],[am,bm]])for(const [K0,K1] of [[1,2],[1,4],[1,16],[2,32],[4,64]]){
  const d=f[K1][1],r=v2(d),r0=Math.max(3,v2(f[K0][1])),O=lcm(lcm(d/(2n**BigInt(r)),f[K0][1]/(2n**BigInt(v2(f[K0][1])))),u[K1][1]);
  const M=O*2n**BigInt(r),m0=O*2n**BigInt(r0),H=2n**BigInt(r-r0);
  assert(M%m0===0n&&f[K0][1]%1n===0n&&m0%f[K0][1]===0n&&m0%u[K1][1]===0n,"older labels retained");
  const base=1n; // inverse p representative with fixed residue 1 mod m0
  const a=f[K1][0],dO=d/(2n**BigInt(r)),stride=mod(-a*(m0/dO)/(2n**BigInt(r0)),H);
  assert(gcd(stride,H)===1n,"grid generator unit");grid++;
  for(const j of [0n,1n,2n,H/2n,H-1n]){
   const invp=base+j*m0,old=mod(-f[K0][0]*invp,f[K0][1]),top=mod(-a*invp,d),top0=mod(-a*base,d);
   assert(old===mod(-f[K0][0]*base,f[K0][1]),"prior invariant");assert(mod(top-top0,d)===mod(stride*j,H)*(d/H),"fresh grid");grid+=2;
   if(r-r0>=1){assert(mod(-a*(invp+M/2n),d)===mod(top+d/2n,d),"sign flip");sign++;}
  }
  // use first min(8, fresh depth) high bits in a separate finite grid; branch cells exact even with nonzero shift.
  const q=Math.min(8,r-r0),G=2**q;if(q>=4){const cnt=Array.from({length:G/16},()=>Array(16).fill(0));for(let j=0;j<G;j++){const y=(j*3)%G,a=Math.floor(16*y/G),f=(16*y)%G/16;cnt[f][a]++;}assert(cnt.every(v=>v.every(x=>x===1)),"reverse grid branches");branch++;}
 }
 return {timing,fold,depth,witness,grid,sign,branch,rows,scope:"Exact rational/modular arithmetic. The prime scans inspect actual lane rows, with separate lag pulse enumeration; finite residue grid tests do not establish GRH or chronological full-phase cancellation."};
}
console.log(JSON.stringify(echoProbe(),null,2));
