function probe(){
  const assert=(x,msg)=>{if(!x)throw Error(msg)};
  const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
  const F=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]};
  const add=(x,y)=>F(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
  const sub=(x,y)=>add(x,[-y[0],y[1]]);
  const mul=(x,y)=>F(x[0]*y[0],x[1]*y[1]);
  const eq=(x,y)=>x[0]===y[0]&&x[1]===y[1];
  const sum=xs=>xs.reduce(add,F(0));
  const prod=xs=>xs.reduce((a,b)=>a*b,1n);
  const comb=(n,k)=>{let x=1n;for(let i=1;i<=k;i++)x=x*BigInt(n-i+1)/BigInt(i);return x};
  const d=[0n,3n,4n,5n], w=[F(4),F(-2),F(-1),F(-1)], v=[F(23,6),F(-1,3),F(-7,2),F(0)];
  const R=(a,ws=w)=>sum(ws.map((c,i)=>mul(c,F(1,a+d[i]))));
  const Q=a=>prod(d.map(x=>a+x));
  const C=(a,j,ws)=>sum(Array.from({length:j+1},(_,k)=>mul(F((-1n)**BigInt(k)*comb(j,k)),R(a+8n*BigInt(k),ws))));
  const moments=ws=>[0n,1n,2n,3n].map(k=>{const f=sum(ws.map((c,i)=>mul(c,F(d[i]**k))));assert(f[1]===1n,"integer moment");return Number(f[0])});
  const m=moments(w), m3=moments(v);assert(JSON.stringify(m)==="[0,-15,-59,-243]","source moment");assert(JSON.stringify(m3)==="[0,-15,-59,-233]","mutant moment");
  let massChecks=0, sourceChecks=0;
  for(let a=1n;a<=64n;a++){
    assert(eq(sub(R(a),R(a,v)),F(10,Q(a))),"three-pole difference");
    assert(eq(R(a),F(15n*a*a+121n*a+240n,Q(a))),"four-pole numerator");
    sourceChecks++;
    for(let j=0;j<=6;j++){
      const delta=sub(C(a,j,w),C(a,j,v));
      const rhs=sum(Array.from({length:j+1},(_,k)=>F(10n*((-1n)**BigInt(k))*comb(j,k),Q(a+8n*BigInt(k)))));
      assert(eq(delta,rhs)&&delta[0]>0n&&C(a,j,v)[0]>0n,"extruded grade delta");
      massChecks++;
    }
  }
  const primes=Array.from({length:98},(_,i)=>i+2).filter(p=>Array.from({length:Math.floor(Math.sqrt(p))-1},(_,i)=>i+2).every(q=>p%q)).map(BigInt);
  let inventoryChecks=0;
  const closures={};
  for(let k=1;k<=4;k++){
    const positive=[],negative=[];
    const visit=(s,i,P,K)=>{
      if(s.length===k){
        const D=sub(F(1),sum(s.map(p=>F(1,p))));
        assert(eq(D,F(K,P))&&D[1]===P,"prime register");
        if(K===1n)positive.push(Number(P));if(K===-1n)negative.push(Number(P));
        inventoryChecks++;return;
      }
      for(let j=i;j<primes.length;j++)visit([...s,primes[j]],j+1,P*primes[j],K*primes[j]-P);
    };
    visit([],0,1n,1n);
    closures[k]={positive:positive.sort((a,b)=>a-b),negative:negative.sort((a,b)=>a-b)};
  }
  assert(JSON.stringify(closures)==='{"1":{"positive":[2],"negative":[]},"2":{"positive":[6],"negative":[]},"3":{"positive":[42],"negative":[30]},"4":{"positive":[1806],"negative":[858,1722]}}',"closures");
  const pairs=new Set();for(let t=0;t<12;t++)pairs.add(`${t%3},${t%4}`);
  assert(pairs.size===12,"CRT");
  for(let t=0;t<12;t++){assert((t+3)%4===(t+4-1)%4,"reverse");assert((t+4)%3===(t+1)%3,"forward")}
  const read=p=>[p.reduce((a,b)=>a+b,0),p[0]-p[2],p[1]-p[3],p[0]-p[1]+p[2]-p[3]];
  const plus=read([3,1,3,1]),minus=read([1,3,1,3]);
  assert(JSON.stringify(plus)==="[8,0,0,4]"&&JSON.stringify(minus)==="[8,0,0,-4]","square blind control");
  const a=[0,3,4,5];assert((a[0]-a[2])*(a[1]-a[3])*5===(a[0]-a[3])*(a[1]-a[2])*8,"cross ratio");
  const mod12=Array(12).fill(0), hits=Array(12).fill(0);
  for(let t=0;t<3;t++)for(let i=0;i<4;i++){const x=(8*t+[1,4,5,6][i])%12;mod12[x]+=[4,-2,-1,-1][i];hits[x]++}
  assert(JSON.stringify(mod12)==="[-2,3,-1,0,-2,3,-1,0,-2,3,-1,0]","actual address residues");
  const affine=(n,len)=>{let A=1n,b=F(0);for(let k=0;k<len;k++){A*=16n;b=add(mul(F(16),b),R(8n*BigInt(n+k)-7n))}return [A,b]};
  let blockChecks=0;
  for(let n=1;n<=32;n++){
    const direct=affine(n,12);
    for(const size of [3,4]){
      let A=1n,b=F(0);for(let k=0;k<12;k+=size){const [c,d]=affine(n+k,size);A*=c;b=add(mul(F(c),b),d)}
      assert(A===direct[0]&&eq(b,direct[1]),"chronological block grouping");blockChecks++;
    }
  }
  assert(!eq(R(1n),R(9n)),"actual chronological maps not equal");
  const joint=Array.from({length:3},()=>Array(4).fill(2));
  joint[0][0]++;joint[0][1]--;joint[1][0]--;joint[1][1]++;
  assert(joint.every(row=>row.reduce((a,b)=>a+b,0)===8)&&[0,1,2,3].every(i=>joint.reduce((a,row)=>a+row[i],0)===6),"joint marginal control");
  return {inventoryChecks,closures,sourceChecks,massChecks,sourceMoments:m,mutantMoments:m3,crtStates:pairs.size,squareReadouts:[plus,minus],mod12,hits,blockChecks,jointMarginalControl:joint};
}
console.log(JSON.stringify(probe()));
