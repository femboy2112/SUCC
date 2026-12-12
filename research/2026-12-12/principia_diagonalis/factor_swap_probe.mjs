// Exact factor-substitution and inverse-fiber quotient checks.
function swapProbe(){
 const ck=(p,m)=>{if(!p)throw Error(m)};
 const v2=n=>{ck(n>0n,"positive valuation");let k=0;while(!(n&1n)){n>>=1n;k++}return k};
 const A=n=>{const z=3n*n+1n,k=v2(z);return [z>>BigInt(k),k]};
 const R=n=>4n*n+1n,B=n=>3n*n+1n;
 const peel=n=>{let c=n,a=0;while(c%4n===1n){c=(c-1n)/4n;a++}return [c,a]};
 const root=n=>{while(n%8n===5n)n=(n-1n)/4n;return n};
 let peelChecks=0,swapChecks=0,quotientChecks=0,holonomyChecks=0,highExits=0,upperPairs=0,extra=0,shortRuns=0;
 const extraByRun=[0,0,0,0,0];
 const examples=[];
 for(let n=1n;n<131072n;n+=2n){
  let [c,a]=peel(n),[y,k]=A(n),f=4n**BigInt(a);
  ck(n===f*c+(f-1n)/3n,"base-four suffix");
  ck(k===2*a+Number(c%2n===1n),"gap from core");
  ck(y===(c%2n===0n?B(c):B(c)/2n),"core result");
  let q=root(n),d=Math.floor((k-1)/2);
  ck(n===4n**BigInt(d)*q+(4n**BigInt(d)-1n)/3n&&A(q)[0]===y&&A(q)[1]===k-2*d&&[1,2].includes(A(q)[1]),"canonical root");
  ck(q%8n!==5n&&root(q)===q&&root(A(q)[0])===root(y),"quotient");
  let Q=root(A(q)[0]);
  if(q>1n){
    if(A(q)[1]===2||Q!==A(q)[0])ck(Q<q,"compressed descent");
    else ck(Q>q,"unpruned growth");
  }else ck(Q===1n,"quotient root");
  peelChecks++;quotientChecks++;
  let a1=(n-1n)/4n;
  if(n%4n===1n){ck(3n*n+1n===4n*B(a1),"factor substitution");if(a1%2n===0n)ck(y===B(a1)&&k===2,"even guard");else ck(A(a1)[0]===y,"odd guard");swapChecks++}
  ck(R(B(n))-B(R(n))===1n,"commutator");holonomyChecks++;
  let r=v2(n+1n)-1;
  if(r===0)continue;
  let u=(n+1n)>>BigInt(r+1),z=2n*3n**BigInt(r)*u-1n, [Y,K]=A(z);
  let eligible=u%4n===3n**BigInt(r-1)%4n;
  ck(eligible===(K>=3),"complementary exit pairing");
  if(eligible){
    let lower=(n-1n)/2n,upper=n;
    for(let j=0;j<r+1;j++){lower=A(lower)[0];upper=A(upper)[0]}
    ck(lower===upper,"high-exit reduction");
    highExits++;upperPairs++;
    if(r<=3){ck((z-1n)/4n<n,"direct short-run descent");shortRuns++}
  }else {
    ck(K===2,"reference exit");
    if(r<=4&&Y%8n===5n){
      ck(root(Y)<=((Y-1n)/4n)&&root(Y)<n,"extra reduction");
      extra++;extraByRun[r]++;
      if(examples.length<8)examples.push([String(n),r,String(z),String(Y),String(root(Y))]);
    }
  }
 }
 let roots=0,trajectories=0,clockChecks=0,maxQuotient=0;
 for(let n=1n;n<=4095n;n+=2n){
  let x=root(n),y=n;
  for(let j=0;j<2048;j++){
   ck(root(y)===x,"semiconjugacy replay");clockChecks++;
   if(x===1n){ck(A(y)[0]===1n,"capture quotient");maxQuotient=Math.max(maxQuotient,j);trajectories++;break}
   y=A(y)[0];x=root(A(x)[0]);ck(j<2047,"finite cap");
  }
  if(root(n)===n)roots++;
 }
 ck(highExits===16384,"dyadic census");
 ck(extra===3840,"additional residue census");
 return {peelChecks,swapChecks,quotientChecks,holonomyChecks,highExits,upperPairs,extra,extraByRun,shortRuns,roots,trajectories,clockChecks,maxQuotient,examples};
}
console.log(JSON.stringify(swapProbe(),null,2));
