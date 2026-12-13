// Exact finite regression probe; Node.js, no dependencies.
function probe(){
  const mod=(x,m)=>((x%m)+m)%m;
  const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a};
  const F=(a,b=1n)=>{const g=gcd(a,b);return [a/g,b/g]};
  const add=([a,b],[c,d])=>F(a*d+b*c,b*d);
  const neg=([a,b])=>[-a,b];
  const scale=([a,b],c,d=1n)=>F(a*c,b*d);
  const step=(x,a=3n,b=1n)=>x%2n===0n?x/2n:(a*x+b)/2n;
  const check=(b,label)=>{if(!b)throw Error(label)};
  const decode=(word)=>{
    let z=0n,M=1n;
    for(let j=word.length-1;j>=0;j--){
      M*=2n;
      if(word[j]==="0")z=2n*z;
      else{
        const inv3=(M%3n===1n?2n*M+1n:M+1n)/3n;
        z=mod((2n*z-1n)*inv3,M);
      }
    }
    return z;
  };
  let words=0, shifts=0;
  for(let n=1;n<=12;n++){
    const seen=new Set();
    for(let k=0;k<2**n;k++){
      const w=k.toString(2).padStart(n,"0");let z=decode(w);
      seen.add(z.toString());
      for(let j=0;j<n;j++){
        check(z%2n===BigInt(w[j]),"parity");
        z=step(z);
        check(mod(z,1n<<BigInt(n-j-1))===decode(w.slice(j+1)),"shift");
        shifts++;
      }
      words++;
    }
    check(seen.size===2**n,"bijection");
  }
  let p=F(0n);
  const N=96n,m=256n;
  for(let n=1n;n<=N;n++){
    let r=add(add(F(4n,8n*n-7n),F(-2n,8n*n-4n)),add(F(-1n,8n*n-3n),F(-1n,8n*n-2n)));
    check(r[0]>0n && r[0]<8n*r[1],"forcing bounds");
    p=add(p,scale(r,1n,16n**n));
  }
  const hi=add(p,F(8n,15n*16n**N));
  const floorScaled=([a,b])=>a*(1n<<m)/b;
  const prefix=floorScaled(p);
  check(prefix===floorScaled(hi),"BBP bracket");
  const word=prefix.toString(2).padStart(Number(m),"0");
  const seed=decode(word);
  let z=seed;
  let sourceShifts=0;
  for(let j=0;j<word.length;j++){
    check(z%2n===BigInt(word[j]),"source parity");
    z=step(z);
    check(mod(z,1n<<BigInt(word.length-j-1))===decode(word.slice(j+1)),"source shift");
    sourceShifts++;
  }
  check(decode("01")===2n && step(2n)===1n && step(1n)===2n,"periodic control");
  let y=13n;
  const cycle=[13n,33n,83n,208n,104n,52n,26n];
  for(const c of cycle){check(y===c,"5x+1 control");y=step(y,5n)}
  check(y===13n,"5x+1 closes");
  let a=1n,b=0n;
  for(let j=0;j<8;j++){[a,b]=[a-b,a+b]}
  check(a===16n&&b===0n,"Gaussian eighth power");
  return {words,shifts,sourceShifts,hexPrefix:prefix.toString(16).padStart(64,"0"),seedResidue:seed.toString(16).padStart(64,"0")};
}
console.log(JSON.stringify(probe(),null,2));
