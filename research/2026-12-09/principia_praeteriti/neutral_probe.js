// Two-sided neutral quadratic zero replay.
console.log(JSON.stringify((function neutralProbe(){
 const A=(c,s)=>{if(!c)throw Error(s)},b=16n,abs=x=>x<0n?-x:x,gcd=(x,y)=>{x=abs(x);y=abs(y);while(y)[x,y]=[y,x%y];return x},mod=(x,m)=>(x%m+m)%m;
 const inv=(x,m)=>{let r=m,s=mod(x,m),t=0n,u=1n;while(s){let k=r/s;[r,s]=[s,r-k*s];[t,u]=[u,t-k*u]}A(r===1n,"inverse");return mod(t,m)};
 const q=(x,y=1n)=>{A(y!==0n,"denominator");if(y<0n){x=-x;y=-y}let d=gcd(x,y);return[x/d,y/d]},add=(x,y)=>q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),mul=(x,y)=>q(x[0]*y[0],x[1]*y[1]),neg=x=>[-x[0],x[1]],eq=(x,y)=>x[0]===y[0]&&x[1]===y[1],v=x=>{if(x===0n)return Infinity;let k=0;while(x%2n===0n){x/=2n;k++}return k},res=(x,M)=>mod(x[0]*inv(x[1],M),M);
 const lanes={1:[[60n,1n,7n],[-30n,1n,4n],[-15n,1n,3n],[-15n,1n,2n]],"-1":[[-60n,1n,6n],[-30n,1n,5n],[-30n,1n,4n],[15n,2n,1n]]};
 function g(x,sg,derivative=false){return lanes[sg].reduce((s,[c,d,a])=>add(s,derivative?q(-8n*c,d*(8n*x-a)**2n):q(c,d*(8n*x-a))),q(0n))}
 function poly(x){return q(-60n*(30720n*x**6n-93952n*x**5n+111840n*x**4n-65764n*x**3n+19857n*x*x-2848n*x+144n),(2n*x-1n)*(4n*x-3n)*(4n*x-1n)*(8n*x-7n)*(8n*x-5n)*(8n*x-3n)*(8n*x-1n))}
 // Exact rational identities at rational points; formal identity is proved by polynomial multiplication in paper.
 let counts={kernelIdentities:0,neutralPolynomialChecks:0,derivativeZeroCongruences:0,deepNeutralValuations:0,deepChiralValuations:0,mutationControls:0,integerRailChecks:0};
 for(let k=-50;k<=50;k++){let t=q(BigInt(k),97n),t2=mul(t,t),t3=mul(t,t2),t4=mul(t2,t2),t5=mul(t3,t2),t6=mul(t3,t3),t8=mul(t4,t4),AA=add(add(q(1n),mul(q(-2n),t)),mul(q(2n),t2)),BB=add(q(1n),mul(q(-2n),t2)),den=add(q(1n),mul(q(-16n),t8)),iv=x=>q(x[1],x[0]),plus=add(add(mul(q(60n),t6),mul(q(-30n),t3)),add(mul(q(-15n),t2),mul(q(-15n),t))),minus=add(add(q(15n,2n),mul(q(-30n),t4)),add(mul(q(-30n),t3),mul(q(-60n),t5)));
  A(eq(mul(plus,iv(den)),mul(q(-15n,2n),add(mul(t,iv(AA)),mul(t,iv(BB))))),"plus reversed kernel");
  A(eq(mul(minus,iv(den)),mul(q(-15n,2n),add(mul(add(t,q(-1n)),iv(AA)),mul(t,iv(BB))))),"minus reversed kernel");counts.kernelIdentities+=2;
  let x=BigInt(k);A(eq(poly(x),add(g(x,1),g(x,-1))),"sum polynomial");counts.neutralPolynomialChecks++;
 }
 let d=q(0n);for(let L=1;L<=96;L++){let j=BigInt(L-1);d=add(d,mul(q(b**j),add(g(-j,1,true),g(-j,-1,true))));A(d[1]%2n===1n&&res(d,b**BigInt(L))===0n,"derivative negative rail");counts.derivativeZeroCongruences++}
 for(let k of [0,1,2,3,4,5,6,7,8,12,16,24,32,48,64,96,128])for(let u of [-17n,-3n,-1n,1n,3n,17n]){
  let x=(1n<<BigInt(k))*u,bits=2*k+10,M=1n<<BigInt(bits),L=Math.ceil(bits/4),s=0n,c=0n;
  for(let j=0;j<L;j++){let z=x-BigInt(j),w=b**BigInt(j),p=res(g(z,1),M),m=res(g(z,-1),M);s=mod(s+w*mod(p+m,M),M);c=mod(c+w*mod(p-m,M),M)}
  A(v(s)===2+2*k,"double zero");counts.deepNeutralValuations++;A(v(c)===1+k,"single signed zero");counts.deepChiralValuations++;
  if(k>0){A(v(mod(s+4n*x,M))===2+k,"zero-preserving linear mutation");counts.mutationControls++}
 }
 // Rational real and 2-adic neutral states from actual forward and backward recurrences.
 let D=new Map([[0,q(0n)]]);for(let n=1;n<=128;n++)D.set(n,add(mul(q(b),D.get(n-1)),poly(BigInt(n))));
 for(let n=0;n>-128;n--)D.set(n-1,mul(q(1n,b),add(D.get(n),neg(poly(BigInt(n))))));
 function num(q){let [a,d]=q,sa=abs(a).toString(2),sd=d.toString(2),ka=Math.min(48,sa.length),kd=Math.min(48,sd.length);return (a<0n?-1:1)*Number("0b"+sa.slice(0,ka))/Number("0b"+sd.slice(0,kd))*2**(sa.length-ka-sd.length+kd)}
 for(let n=-128;n<=128;n++){let [a,d]=D.get(n);A(d%2n===1n,"neutral rational integrality");A(n===0?a===0n:v(a)===2+2*v(BigInt(n)),"integer valuation");A(n===0?a===0n:n<0?a<0n:a>0n,"neutral real orientation");counts.integerRailChecks++}
 const rows=[-128,-64,-32,-16,16,32,64,128].map(n=>({n,nTimesNeutral:num(mul(q(BigInt(n)),D.get(n)))}));
 return {counts,rows,notes:"All valuation and rational assertions exact. n-times-neutral numbers floating display only. High-precision derivative residues corroborate the analytic dilogarithm proof; finite tests are not its justification."}
})(),null,2));
