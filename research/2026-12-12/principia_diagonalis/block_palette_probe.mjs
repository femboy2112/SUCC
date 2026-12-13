// Exact direct boundary-state replay of the geometric charge and palette bounds.
function blockPaletteProbe(){
 const ck=(b,m)=>{if(!b)throw Error(m)};
 const abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){let t=a%b;a=b;b=t}return a};
 const lcm=(a,b)=>a/gcd(a,b)*b;
 const B=w=>{let v=0n,P=1n;for(let e of w){v=3n**BigInt(e)*v+BigInt(e)*P;P*=2n}return v};
 const word=(j,l)=>Array.from({length:l},(_,i)=>(j>>(l-i-1))&1);
 function check(X,Y,bs){
  let r=bs.length,C=(X**BigInt(r)-Y**BigInt(r))/(X-Y),D=(X-Y)*C,n=0n;
  for(let b of bs)n=Y*n+b*X**BigInt(bs.indexOf(b)); // recompute with actual indices below
  n=0n;for(let i=0;i<r;i++)n=Y*n+bs[i]*X**BigInt(i);
  const qC=C/gcd(C,n),q=D/gcd(D,n);
  let N=n,disp=1n,min=bs.reduce((a,b)=>a<b?a:b),max=bs.reduce((a,b)=>a>b?a:b),R=max-min;
  for(let b of bs){
    let d=N-n;
    disp=lcm(disp,D/gcd(D,d));
    ck((Y*N+D*b)%X===0n,"literal block rotation");
    N=(Y*N+D*b)/X;
  }
  ck(N===n&&disp===qC&&qC===q/gcd(q,X-Y),"block displacement charge");
  if(R){ck(qC*R>=X+Y,"range");if(qC*R===X+Y&&new Set(bs.map(b=>String(b%X))).size===new Set(bs.map(String)).size)ck(r%2===0&&bs.every((b,i)=>b===bs[i%2])&&bs[0]!==bs[1],"equality");}
  return {C,q,qC,R};
 }
 let checks=0,palettes=0,wide=0,maxBits=0;
 for(let l=2;l<=8;l++)for(let k=1;k<l;k++){
  const X=2n**BigInt(l),Y=3n**BigInt(k);if(X<=Y)continue;
  const bs=[];for(let i=0;i<2**l;i++){let w=word(i,l);if(w.reduce((a,b)=>a+b,0)===k)bs.push(B(w))}
  for(let i=0;i<bs.length;i++)for(let j=0;j<bs.length;j++){
   check(X,Y,[bs[i],bs[j]]);checks++;
   if(i===j)continue;
   for(let r of [3,7,16]){
    const delta=bs[j]-bs[i],C=(X**BigInt(r)-Y**BigInt(r))/(X-Y);
    if(gcd(C,delta)!==1n)continue;
    const es=Array.from({length:r},(_,n)=>n%3===0?0:1);
    let out=check(X,Y,es.map(e=>e?bs[j]:bs[i])),H=0n;
    for(let k=0;k<r;k++)if(es[k])H+=X**BigInt(k)*Y**BigInt(r-1-k);
    ck(out.qC===C/gcd(C,H)&&out.qC>=X+Y,"two-block palette");palettes++;
   }
  }
 }
 for(let l of [20,34,55,89]){
  let X=2n**BigInt(l),k=1;while(3n**BigInt(k+1)<X)k++;
  let Y=3n**BigInt(k),u=Array(l-k-1).fill(0).concat([1,0],Array(k-1).fill(1)),v=u.slice();
  [v[l-k-1],v[l-k]]=[v[l-k],v[l-k-1]];
  const b=B(u),c=B(v);
  ck(c-b===2n**BigInt(l-k-1)*3n**BigInt(k-1),"wide swap");
  for(let r of [2,3,8,27,101]){
   let out=check(X,Y,Array.from({length:r},(_,j)=>j%5===0?b:c));
   ck(out.qC>=X+Y,"wide alphabet");
   if(out.R>=X+Y)wide++;
   maxBits=Math.max(maxBits,out.qC.toString(2).length);
  }
 }
 return {checks,palettes,wide,maxBits};
}
console.log(JSON.stringify(blockPaletteProbe(),null,2));
