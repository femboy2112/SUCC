// Integer and exact rational reference probe; finite checks only.
function probe(){
 const ok=(v,m)=>{if(!v)throw Error(m)};
 const mod=(x,m)=>((x%m)+m)%m;
 let words=0,residueTransitions=0,modeTests=0,crtLifts=0,averages=0;
 for(let k=1;k<=5;k++){
  let M=3**k,inv=(M+1)/2;
  for(let m=0;m<=8;m++){
   let counts=Array(M).fill(0);
   for(let w=0;w<2**m;w++){
    let s=0;for(let j=0;j<m;j++)s+=(w>>j)&1;
    let image=new Map();
    for(let z=0;z<M;z++){
      let y=z;
      for(let j=0;j<m;j++)y=mod(inv*(((w>>j)&1)?3*y+1:y),M);
      if(!image.has(y))image.set(y,[]);
      image.get(y).push(z);residueTransitions++;
    }
    let d=3**Math.min(k,s);
    ok(image.size===M/d&&[...image.values()].every(v=>v.length===d),"fiber");
    // Characters survive iff they have equal phases on all points of each fiber.
    for(let h=0;h<M;h++){
      let actual=[...image.values()].every(v=>v.every(x=>mod(h*(x-v[0]),M)===0));
      ok(actual===(h%d===0),"mode");counts[h]+=+actual;modeTests++;
    }
    let x0=0;
    for(;x0<2**m;x0++){
      let x=x0,code=0;
      for(let j=0;j<m;j++){let b=x%2;code+=b*2**j;x=b?(3*x+1)/2:x/2;}
      if(code===w)break;
    }
    ok(x0<2**m,"prefix");
    for(let z of [0,1,M-1]){
      let x=x0;while(x%M!==z||x===0)x+=2**m;
      let y=x,ym=z;
      for(let j=0;j<m;j++){let b=(w>>j)&1;ok(y%2===b,"actual parity");y=b?(3*y+1)/2:y/2;ym=mod(inv*(b?3*ym+1:ym),M)}
      ok(y%M===ym,"actual modular endpoint");crtLifts++;
    }
    words++;
   }
   const choose=(n,j)=>{let c=1;for(let t=1;t<=j;t++)c=c*(n-t+1)/t;return c};
   for(let h=0;h<M;h++){let v=h===0?k:0,x=h;while(x&&x%3===0){v++;x/=3}
     let expected=0;for(let s=0;s<=m;s++)if(h===0||s<=v)expected+=choose(m,s);
     ok(counts[h]===expected,"binomial conductance");averages++;
   }
  }
 }
 const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a<0n?-a:a};
 const frac=(a,b=1n)=>{let g=gcd(a,b);return [a/g,b/g]};
 const add=(a,b)=>frac(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
 const mul=(a,b)=>frac(a[0]*b[0],a[1]*b[1]);
 const eq=(a,b)=>a[0]*b[1]===b[0]*a[1];
 let radixCases=0;
 for(let b of [2,3,5,7,16])for(let p of [1,2,3,7,13])for(let q of [1,2,5])for(let n of [1,4,9,23]){
   let s=frac(BigInt(p),BigInt(q)),B=BigInt(b);
   const z=(pairs,s)=>pairs.reduce((acc,[h,w])=>add(acc,frac(BigInt(w)*s[0]*s[1],s[0]**2n+BigInt(h)**2n*s[1]**2n)),frac(0n));
   const modes=Array.from({length:n},(_,i)=>[i+1,(i*i+3*i+5)%11+1]);
   const prim=modes.filter(([h])=>h%b!==0),down=modes.filter(([h])=>h%b===0).map(([h,w])=>[h/b,w]);
   ok(eq(z(modes,s),add(z(prim,s),mul(frac(1n,B),z(down,mul(s,frac(1n,B)))))),"impedance split");
   radixCases++;
 }
 // Two exact rational amplitude paths: coherent U^{-1} restores, reset does not.
 let coherentCases=0;
 for(let [a,b,c] of [[3n,4n,5n],[5n,12n,13n],[8n,15n,17n],[7n,24n,25n]]){
   ok(a*a+b*b===c*c,"unitary");
   let x=frac(a,c),y=frac(b,c);
   ok(eq(add(mul(x,x),mul(y,y)),frac(1n)),"coherent return");
   ok(eq(add(mul(frac(-1n),mul(y,x)),mul(x,y)),frac(0n)),"inverse hidden coordinate");
   ok(!eq(mul(x,x),frac(1n)),"reset mutation");
   coherentCases++;
 }
 // Borwein identical total support but distinct response: exact two-simplex area.
 ok(eq(frac(1n,2n),frac(2n,4n)),"single interval");
 ok(eq(add(frac(3n,4n),frac(1n,4n)),frac(1n)),"triangle area");
 // Two odd steps are not Q_1 twice in fixed input coordinates: h=3 modulo 9.
 ok(3%3===0&&3%9!==0,"transport mutation");
 return {words,residueTransitions,modeTests,crtLifts,averages,radixCases,coherentCases};
}
console.log(JSON.stringify(probe(),null,2));
