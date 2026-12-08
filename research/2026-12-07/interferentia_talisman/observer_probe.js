// Run node observer_probe.js
function observerProbe(){
 const ok=(x,s)=>{if(!x)throw Error(s)},abs=x=>x<0n?-x:x;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 const lcm=(a,b)=>a/gcd(a,b)*b,mod=(x,m)=>((x%m)+m)%m;
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);ok(b!==0n,"denominator");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,R(-b[0],b[1])),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),div=(a,b)=>R(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],str=a=>`${a[0]}/${a[1]}`;
 const pow2=m=>1n<<BigInt(m);
 function pop(n){return n.toString(2).replaceAll("0","").length}
 const Q=m=>pow2(3*m-pop(BigInt(m)));
 const D=n=>(2n*n-1n)*(4n*n-1n)*(8n*n-7n)*(8n*n-3n),P=n=>120n*n*n-89n*n+16n;
 function J(n){return [2n*n-1n,4n*n-1n,8n*n-7n,8n*n-3n].reduce(lcm,1n)}
 let latticeChecks=0,below=0,above=0,mutations=0;const thresholdRows=[];
 for(const k of [8,16,32,64,128,256])for(const n of [pow2(k),pow2(k)+1n]){
   const j=J(n),p=P(n),d=D(n),top=4n*j/(n*n);
   ok(p*j%d===0n,"literal integer numerator");const a=p*j/d;
   ok(a>=1n&&a<=top,"genuine numerator interval");
   let last=top,m=0,first=0;
   while(true){m++;const q=Q(m),count=1n+(top-a)/q+(a-1n)/q;
     ok(count<=last&&count>=1n,"nested deficit");
     const low=mod(a,q)||q,enumerated=low<=top?1n+(top-low)/q:0n;
     ok(count===enumerated,"exact lattice cardinality");latticeChecks++;
     if(count===1n&&!first)first=m;
     last=count;
     if(q>top){ok(count===1n,"strict uniqueness");above++;break}
   }
   const weak=Math.floor(k/2),q=Q(weak);
   ok(a+q<=top&&mod(a+q,q)===mod(a,q),"subcritical rival");
   below++;
   for(let v=1;v<=weak;v++){ok(q%Q(v)===0n,"lower signature preservation");mutations++}
   thresholdRows.push({nPower:k,plusOne:n===pow2(k)+1n,intervalBits:top.toString(2).length,leastUniqueActual:first,safeOrder:m,weakOrder:weak,weakCount:String(1n+(top-a)/q+(a-1n)/q)})
 }
 function rank(M){M=M.map(row=>row.map(x=>R(x)));let r=0;const c=M[0]?.length||0;
  for(let j=0;j<c&&r<M.length;j++){let k=r;while(k<M.length&&!M[k][j][0])k++;if(k===M.length)continue;
   [M[k],M[r]]=[M[r],M[k]];let p=M[r][j];M[r]=M[r].map(x=>div(x,p));
   for(let i=0;i<M.length;i++)if(i!==r){let a=M[i][j];M[i]=M[i].map((x,l)=>sub(x,mul(a,M[r][l])))}r++;
  }return r
 }
 const row=n=>{const t=BigInt(n);return n%2?[1n,t,t*t,0n,0n,0n]:[0n,0n,0n,1n,t,t*t]};
 let rankChecks=0,separators=0,reconstruction=0;
 for(let mask=0;mask<64;mask++){
  const clocks=[1,2,3,4,5,6].filter(n=>mask&(1<<(n-1))),r=rank(clocks.map(row));ok(r===clocks.length,"rank");
  rankChecks++;
  for(const n of [1,2,3,4,5,6])if(!clocks.includes(n)){
   const cs=clocks.filter(a=>a%2===n%2);
   const g=t=>t%2===n%2?cs.reduce((a,b)=>a*BigInt(t-b),1n):0n;
   ok(cs.length<=2&&clocks.every(t=>g(t)===0n)&&g(n)!==0n,"unresolved parity witness");separators++;
  }
 }
 for(let n=7;n<=16;n++){
  const nodes=[1,2,3,4,5,6].filter(t=>t%2===n%2);let result=R(0);
  for(const t of nodes){let q=R(P(BigInt(t)));for(const u of nodes)if(u!==t)q=mul(q,R(n-u,t-u));result=add(result,q)}
  ok(eq(result,R(P(BigInt(n)))),"exact polynomial continuation");reconstruction++;
 }
 let scalarNatural=0,linearNatural=0,recovered=0;
 for(let mask=0;mask<16;mask++){
  const f=x=>(mask>>x)&1;if(f(0)!==0)continue;scalarNatural++;
  let good=true;for(let x=0;x<4;x++)for(let y=0;y<4;y++)if(f(x^y)!==(f(x)^f(y)))good=false;
  if(good){linearNatural++;const v=f(1)+2*f(2);
   for(let x=0;x<4;x++)ok(f(x)===(((v&1)*(x&1))^(((v>>1)&1)*((x>>1)&1))),"unique double-dual point");
   recovered++
  }
 }
 ok(scalarNatural===8&&linearNatural===4,"pair naturality load-bearing");
 // Actual deterministic report: first hexadecimal digit of raw frac(U_n) <8.
 let u=R(0),actual=[];
 for(let n=1;n<=8;n++){const t=BigInt(n);let f=add(add(R(4,8*n-7),R(-2,8*n-4)),add(R(-1,8*n-3),R(-1,8*n-2)));u=add(mul(R(16),u),f);actual.push(16n*mod(u[0],u[1])<8n*u[1]?1:0)}
 let paths=0,expectChecks=0,varianceChecks=0,naiveBias=0;const samplingRows=[];
 for(const [name,data] of [["actual",actual],["alternating",[0,1,0,1,0,1,0,1]],["one-block",[0,0,0,0,1,1,1,1]]]){
  let total=0n,weighted=0n,errSq=0n,nonempty=0n,naive=R(0);const truth=BigInt(data.reduce((a,b)=>a+b,0)),N=BigInt(data.length),scale=12n,den=4n**N;
  for(let mask=0;mask<2**data.length;mask++){
    let path=1n,last=-1,est=0n,num=0n,cnt=0n;
    for(let n=0;n<data.length;n++){
      const p=last<0?2:last?3:1,t=(mask>>n)&1;
      path*=BigInt(t?p:4-p);
      if(t){est+=BigInt(data[n])*48n/BigInt(p);cnt++;num+=BigInt(data[n]);last=data[n]}
    }
    total+=path;weighted+=path*est;errSq+=path*(est-scale*truth)**2n;
    if(cnt){nonempty+=path;naive=add(naive,R(path*num,cnt))}
    paths++;
  }
  ok(total===den&&weighted===den*scale*truth,"predictable inclusion unbiased");expectChecks++;
  ok(errSq<=den*scale*scale*3n*truth,"variance bound");varianceChecks++;
  const naiveMean=div(naive,R(nonempty)),target=R(truth,N);
  if(!eq(naiveMean,target))naiveBias++;
  samplingRows.push({name,record:data,targetMean:str(target),correctedMean:str(R(weighted,den*scale*N)),naiveConditionalMean:str(naiveMean),sumErrorVariance:str(R(errSq,den*scale*scale))})
 }
 ok(naiveBias>0,"naive-selection hostile fixture");
 return{latticeChecks,below,above,mutations,thresholdRows,rankChecks,separators,reconstruction,scalarNatural,linearNatural,recovered,paths,expectChecks,varianceChecks,naiveBias,samplingRows}
}
console.log(JSON.stringify(observerProbe(),null,2));
