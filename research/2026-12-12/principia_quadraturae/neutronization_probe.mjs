// Exact reversible two-rail normal form, variable-clock quotient and harmonic mixture tests.
function neutronizationProbe(){
 const ck=(b,m)=>{if(!b)throw Error(m)};
 const T=n=>n%2?(3*n+1)/2:n/2;
 function C(n){let x=3*n+1,k=0;while(x%2===0){x/=2;k++}return [x,k]}
 function decode(n){let a=0,j=0,r=n;while(r%2===0){r/=2;a++}while(r%8===5){r=(r-1)/4;j++}return {r,a,j}}
 const F=r=>decode(C(r)[0]).r;
 const power=n=>{let p=1,k=0;while(p*2<=n){p*=2;k++}return k};
 let normal=0,commute=0,clock=0,growth=0,meeting=0;
 let maxTag=0;
 for(let n=1;n<=131072;n++){
  const {r,a,j}=decode(n),u=n/2**a,[y,k]=C(u),[yr,kr]=C(r);
  ck([1,3,7].includes(r%8)&&r<=n&&n===2**a*(4**j*r+(4**j-1)/3),"unique rail chart");
  ck(y===yr&&k===kr+2*j&&kr<=2,"same native endpoint");normal++;
  ck(decode(T(n)).r===(n%2?F(r):r),"variable clock semiconjugacy");commute++;
  ck(a+k<=power(n)+2,"single odd return cost");
  let x=u,z=r,steps=a;
  for(let d=0;d<=5;d++){
   let [next,gap]=C(x);steps+=gap;
   ck(next===C(z)[0]&&steps<=power(n)+2*(d+1),"lift and telescoping cost");
   x=next;z=F(z);clock++;
  }
  maxTag=Math.max(maxTag,a+2*j);
 }
 let growthRows=[];
 for(let d=1;d<=12;d++){
  const M=2**(d+3);let count=0;
  for(let r=1;r<M;r+=2){
   if(![1,3,7].includes(r%8))continue;
   let x=r,ok=true;
   for(let i=0;i<d;i++){let y=F(x);if(y<=x){ok=false;break}x=y}
   const plus=r+1,den=2**(d+1);
   const expected=plus%(2*den)===0||(plus%den===0&&((plus/den)*(d%2?3:1))%4===1);
   ck(ok===expected,"exact expanding run cylinders");growth++;
   count+=Number(ok);
  }
  ck(count===3,"three expansion residue classes");growthRows.push({d,M,count});
 }
 // Directly compare finite accelerated and reduced cospans, including zero clocks.
 for(let n=1;n<=48;n++)for(let z=1;z<=48;z++){
  function report(v){let {r,a}=decode(v);let x=v/2**a,y=r,odd=[x],core=[y];for(let i=0;i<6;i++){x=C(x)[0];y=F(y);odd.push(x);core.push(y)}return {odd,core}}
  const A=report(n),B=report(z);
  for(let d=0;d<6;d++){
   const hit=(a,b,k)=>a.slice(0,k+1).some(v=>b.slice(0,k+1).includes(v));
   ck(!hit(A.odd,B.odd,d)||hit(A.core,B.core,d),"projection");
   ck(!hit(A.core,B.core,d)||hit(A.odd,B.odd,d+1),"one return lift");meeting+=2;
  }
 }
 const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
 const abs=a=>a<0n?-a:a;
 const reduce=(a,b)=>{let g=gcd(abs(a),b);return [a/g,b/g]};
 const show=(a,b)=>reduce(a,b).join("/");
 let harmonic=0,exactRows=[];
 for(let H of [1,2,3,4,7,8,16,32,64,128,256,512]){
  let L=1n;for(let n=1n;n<=BigInt(H);n++)L=L/gcd(L,n)*n;
  let S=0n,R=0n;
  for(let n=1;n<=H;n++){S+=L/BigInt(n);if([1,3,7].includes(n%8))R+=L/BigInt(n)}
  // reference total ideal unnormalized mass = (8/3)*R/L
  ck(8n*R>=3n*S&&8n*R-3n*S<=7n*L,"exact harmonic volume bound");
  let num=0n;
  // On actual support, P= L/(n S), Q*pi=3L/(8 R*r*2^(a+2j)).
  // L divisible by r, n, but not necessarily r*2^(a+2j).
  // This latter integer <= n <= H, so it also divides L.
  for(let n=1;n<=H;n++){
   const {r,a,j}=decode(n),t=BigInt(r*2**(a+2*j));
   ck(L%t===0n,"exact common denominator");
   let d=8n*R*(L/BigInt(n))-3n*S*(L/t);
   if(d>0n)num+=d;harmonic++;
  }
  const den=8n*R*S;
  ck(num<=S*(8n*R-3n*S),"joint TV mixture bound");
  exactRows.push({H,tv:show(num,den),bound:show(8n*R-3n*S,8n*R)});
 }
 // Larger finite diagnostic; these decimal values are not interval certificates.
 let profiles=[];
 for(let H of [256,1024,4096,16384,65536,131072]){
  let hh=0,ss=0,logGain=0,tagA=0,tagJ=0,oldEnd=new Map();
  for(let n=1;n<=H;n++){
   let w=1/n;hh+=w;
   if([1,3,7].includes(n%8))ss+=w;
   const {r,a,j}=decode(n);logGain+=w*Math.log2(n/r);tagA+=w*a;tagJ+=w*j;
   const y=C(r)[0];oldEnd.set(y,(oldEnd.get(y)||0)+w);
  }
  let E=0,U=0,E1=0,U1=0;
  for(let y=1;y<=H;y+=2)if(y%3){let w=y%3===1?2:4;E+=w/y;U+=1/y;if(y%3===1){E1+=w/y;U1+=1/y}}
  let tv=0,keys=new Set(oldEnd.keys());
  for(let y=1;y<=H;y+=2)if(y%3)keys.add(y);
  for(let y of keys){let v=y<=H&&y%2&&y%3?(y%3===1?2:4)/(y*E):0;tv+=Math.abs((oldEnd.get(y)||0)/hh-v)}
  profiles.push({H,cores:[...Array(H).keys()].filter(i=>[1,3,7].includes((i+1)%8)).length,railMixtureBound:1-3*hh/(8*ss),meanA:tagA/hh,meanJ:tagJ/hh,meanLogGainBits:logGain/hh,endpointWeightedTV:tv/2,wrongUniformSpeciesTV:Math.abs(E1/E-U1/U)});
 }
 return {normal,commute,clock,growth,meeting,harmonic,maxTag,growthRows,exactRows,profiles};
}
console.log(JSON.stringify(neutronizationProbe(),null,2));
