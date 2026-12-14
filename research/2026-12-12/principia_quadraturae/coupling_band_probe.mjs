// Zero-independent rigorous outward rational intervals for the completed Weil coupling band.
function couplingBandProbe(){
 const ck=(b,m)=>{if(!b)throw Error(m)},S=10n**36n;
 const min=a=>a.reduce((x,y)=>x<y?x:y),max=a=>a.reduce((x,y)=>x>y?x:y);
 const abs=a=>a<0n?-a:a;
 const fd=(a,b)=>{ck(b>0n,"denominator");return a>=0n?a/b:-((-a+b-1n)/b)};
 const cd=(a,b)=>-fd(-a,b);
 const Q=(a,b=1n)=>[fd(BigInt(a)*S,BigInt(b)),cd(BigInt(a)*S,BigInt(b))];
 const add=(u,v)=>[u[0]+v[0],u[1]+v[1]],neg=u=>[-u[1],-u[0]],sub=(u,v)=>add(u,neg(v));
 const mul=(u,v)=>{let w=u.flatMap(x=>v.map(y=>x*y));return [fd(min(w),S),cd(max(w),S)]};
 const div=(u,v)=>{ck(v[0]>0n,"positive divisor");return mul(u,[fd(S*S,v[1]),cd(S*S,v[0])])};
 const scal=(u,a,b=1n)=>mul(u,Q(a,b)),one=Q(1n),zero=Q(0n);
 const absI=u=>u[0]>=0n?u:u[1]<=0n?neg(u):[0n,max([abs(u[0]),abs(u[1])])];
 const positive=u=>[max([0n,u[0]]),max([0n,u[1]])];
 const sq=u=>mul(u,u);
 const overlap=(a,b)=>a[0]<=b[1]&&b[0]<=a[1];
 const contains=(u,v)=>u[0]<=v[0]&&u[1]>=v[1];
 const expCache=new Map();
 function expNegPoint(x){
  ck(x>=0n,"negative exp domain");
  if(expCache.has(x))return expCache.get(x);
  if(x>=128n*S)return [0n,1n]; // e>2, 2^-128<10^-36
  let u=[x,x],m=0;while(u[1]>S/2n){u=scal(u,1n,2n);m++}
  let term=one,sum=one,lower,upper;
  for(let k=1;k<=40;k++){
   term=scal(mul(term,u),1n,BigInt(k));sum=k%2?sub(sum,term):add(sum,term);
   if(k===39)lower=sum[0];if(k===40)upper=sum[1];
  }
  let z=[lower,upper];for(let k=0;k<m;k++)z=sq(z);
  expCache.set(x,z);return z;
 }
 const expNeg=u=>{ck(u[0]>=0n,"nonnegative interval");return [expNegPoint(u[1])[0],expNegPoint(u[0])[1]]};
 const cosh=u=>{let e=expNeg(absI(u));return scal(add(e,div(one,e)),1n,2n)};
 function logUnit(u){
  ck(u[0]>=S&&u[1]<=2n*S,"unit log domain");
  let t=div(sub(u,one),add(u,one)),t2=sq(t),pow=t,sum=zero;
  for(let k=0;k<44;k++){sum=add(sum,scal(pow,2n,BigInt(2*k+1)));pow=mul(pow,t2)}
  let tail=div(scal(pow,2n,89n),sub(one,t2));return [sum[0],sum[1]+tail[1]];
 }
 const log2=logUnit(Q(2));
 function logPoint(x){
  ck(x>0n,"positive log");
  let a=x,b=S,n=0;
  while(a>=2n*b){b*=2n;n++}
  while(a<b){a*=2n;n--}
  return add(logUnit(Q(a,b)),scal(log2,BigInt(n)));
 }
 const logI=u=>[logPoint(u[0])[0],logPoint(u[1])[1]];
 const logN=n=>logPoint(BigInt(n)*S);
 function atanInverse(n){
  let x=Q(1,n),xx=sq(x),p=x,total=zero,lo,hi;
  for(let k=0;k<=40;k++){let v=scal(p,1n,BigInt(2*k+1));total=k%2?sub(total,v):add(total,v);p=mul(p,xx);if(k===39)lo=total[0];if(k===40)hi=total[1]}
  return [lo,hi];
 }
 const pi=sub(scal(atanInverse(5n),16n),scal(atanInverse(239n),4n));
 let harmonic=zero;for(let i=1;i<=16;i++)harmonic=add(harmonic,Q(1n,BigInt(i)));
 // Standard Euler-Maclaurin alternating remainder, as in the frozen hierarchy.
 let gamma=sub(harmonic,logN(16));
 gamma=add(sub(add(sub(gamma,Q(1n,32n)),Q(1n,12n*16n**2n)),Q(1n,120n*16n**4n)),Q(1n,252n*16n**6n));
 gamma=[gamma[0]-Q(1n,240n*16n**8n)[1],gamma[1]];
 const contact=add(add(add(gamma,scal(pi,1n,2n)),scal(log2,3n)),logI(pi));
 function isqrt(x){if(!x)return 0n;let a=1n<<BigInt(Math.ceil(x.toString(2).length/2));for(;;){let b=(a+x/a)/2n;if(b>=a)return a;a=b}}
 function primeBase(n){let v=n,p=0;for(let d=2;d*d<=v;d++){if(v%d)continue;p=d;while(v%d===0)v/=d;return v===1?p:0}return n}
 let tape=[];
 for(let n=2;n<=64;n++){
  let p=primeBase(n);if(!p)continue;
  let k=isqrt(BigInt(n)*S*S),inv=[fd(S*S,k+1n),cd(S*S,k)];
  tape.push({n,p,l:logN(n),w:mul(logN(p),inv),wrong:scal(logN(p),1n,BigInt(n))});
 }
 ck(tape.every(a=>a.n!==6)&&tape.some(a=>a.n===4&&a.p===2)&&tape.some(a=>a.n===49&&a.p===7),"genuine prime powers");
 const fake6={n:6,p:6,l:logN(6),w:mul(logN(6),[fd(S*S,isqrt(6n*S*S)+1n),cd(S*S,isqrt(6n*S*S))])};
 function tent(t,l){return positive(sub(l,absI(t)))}
 function primeBand(t,l,mode="true"){
  ck(add(absI(t),l)[1]<logN(65)[0],"complete active tape");
  let v=zero;for(let a of mode==="fake6"?[...tape,fake6]:tape){
   let w=mode==="wrong"?a.wrong:a.w;
   v=sub(v,mul(w,add(tent(sub(t,a.l),l),tent(add(t,a.l),l))));
  }return v;
 }
 function expD(t,d){return expNeg(scal(absI(t),BigInt(d),2n))}
 const J=96,d0=BigInt(4*J+1);
 // Sum_{j>=J}(4j+1)^-2 <= d0^-2+(4d0)^-1.
 const tail=add(Q(16n,d0*d0),Q(4n,d0));
 function Ktrunc(t,l,mode="true"){
  let v=sub(scal(mul(cosh(scal(t,1n,2n)),sub(cosh(scal(l,1n,2n)),one)),16n),mul(contact,tent(t,l)));
  v=add(v,primeBand(t,l,mode));
  for(let j=0;j<J;j++){let d=4*j+1;
   v=add(v,scal(sub(sub(scal(expD(t,d),2n),expD(add(t,l),d)),expD(sub(t,l),d)),4n,BigInt(d*d)));
  }return v;
 }
 function gtrunc(t){
  let r=absI(t);ck(r[1]<logN(65)[0],"complete g tape");
  let v=add(scal(sub(cosh(scal(r,1n,2n)),one),-8n),scal(mul(r,contact),1n,2n));
  for(let a of tape)v=add(v,mul(a.w,positive(sub(r,a.l))));
  for(let j=0;j<J;j++){let d=4*j+1;v=add(v,scal(sub(expD(r,d),one),4n,BigInt(d*d)))}
  return v;
 }
 function K(t,l,mode="true"){let v=Ktrunc(t,l,mode);return [v[0]-tail[1],v[1]+tail[1]]}
 const fstr=u=>u.map(x=>x.toString()),dec=u=>u.map(x=>Number(x)/Number(S));
 let cells=0,twos=0,undetermined=0,mutants=0,derivatives=0,rows=[],witnesses=[];
 for(let ell of [Q(1n,4n),Q(1n,2n)]){
  const diag=K(zero,ell);ck(diag[0]>0n,"positive diagonal interval");
  let tested=0,pass=0;
  for(let j=0;j<=40;j++){
   let t=Q(j,16),v=Ktrunc(t,ell),w=sub(sub(scal(gtrunc(t),2n),gtrunc(add(t,ell))),gtrunc(sub(t,ell)));
   ck(overlap(v,w),"direct band versus independent primitive difference");
   cells++;
   if(j===0)continue;
   let z=K(t,ell);tested++;
   if(absI(z)[1]<diag[0]){pass++;twos++}else undetermined++;
   if([1,4,8,16,28,40].includes(j))rows.push({ell:dec(ell)[0],t:j/16,diag:fstr(diag),band:fstr(z),sign:absI(z)[1]<diag[0]?"CERTIFIED":"UNRESOLVED"});
  }
  ck(overlap(K(zero,ell,"fake6"),diag)&&overlap(K(zero,ell,"wrong"),diag),"same diagonal controls");
  let t=Q(7,4),fake=sub(primeBand(t,ell,"fake6"),primeBand(t,ell)),wrong=sub(primeBand(t,ell,"wrong"),primeBand(t,ell));
  ck(fake[1]<0n&&wrong[0]>0n,"offdiagonal fake six and wrong density");
  mutants+=2;witnesses.push({ell:dec(ell)[0],fake6_delta:fstr(fake),wrong_halfdensity_delta:fstr(wrong),tested,pass});
 }
 // Source derivative jump using the prime band alone. Determine a safe
 // dyadic radius by checking all other breakpoints against the center.
 const ell=Q(1,4);
 for(let n=2;n<=12;n++){
  let center=logN(n),h=Q(1,16);
  let corners=tape.flatMap(a=>[sub(a.l,ell),a.l,add(a.l,ell)].map((x,i)=>({x,n:a.n,i})));
  for(;;){
   let good=corners.every(c=>c.n===n&&c.i===1||absI(sub(center,c.x))[0]>2n*h[1]);
   if(good)break;h=scal(h,1n,2n);ck(h[0]>S/1000000000000n,"separation budget");
  }
  let diff=div(sub(add(primeBand(add(center,h),ell),primeBand(sub(center,h),ell)),scal(primeBand(center,ell),2n)),h);
  let p=tape.find(a=>a.n===n),expected=p?scal(p.w,2n):zero;
  ck(overlap(diff,expected),"exact derivative jump");derivatives++;
  if(n===6){let fake=div(sub(add(primeBand(add(center,h),ell,"fake6"),primeBand(sub(center,h),ell,"fake6")),scal(primeBand(center,ell,"fake6"),2n)),h);
   ck(overlap(fake,scal(fake6.w,2n))&&fake[0]>0n&&diff[1]<Q(1n,1000000n)[0],"composite jump source control");mutants++}
 }
 // Rational finite positive Toeplitz bank and matched growing-mode countermodel.
 let modelChecks=0;
 for(let n=2;n<=24;n++){
  // K(k)=(1-eps) 2^-|k| + eps cosh(k log2).
  // Exact positive definiteness via lower bound of baseline and a norm bound
  // for the perturbation; normalization K(0)=1 is unchanged.
  const eps=Q(1n,12n*BigInt(n)*2n**BigInt(n));
  const at=k=>add(mul(sub(one,eps),Q(1n,2n**BigInt(k))),mul(eps,scal(add(Q(2n**BigInt(k)),Q(1n,2n**BigInt(k))),1n,2n)));
  ck(overlap(at(0),one),"matched diagonal");
  ck(sub(scal(sub(one,eps),1n,3n),mul(eps,Q(BigInt(n)*2n**BigInt(n))))[0]>0n,"positive finite bank margin");
  ck(at(2*n+16)[0]>S,"late reciprocal growth");
  modelChecks++;
 }
 return {scale:S.toString(),J,tail:fstr(tail),cells,twos,undetermined,mutants,derivatives,modelChecks,rows,witnesses};
}
console.log(JSON.stringify(couplingBandProbe(),null,2));
