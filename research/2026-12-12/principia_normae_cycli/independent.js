/* Independent inverse-word and exact quotient/count controls. Run: node independent.js */
const run = function run(){
  const C={};const check=(x,k)=>{if(!x)throw Error(k);C[k]=(C[k]||0)+1};
  const step=x=>{let y=3n*x+1n,a=0;while(y%2n===0n){y/=2n;a++}return [y,a]};
  let steps=0,neg=0,pos=0,max=0;
  for(let i=3n;i<=2001n;i+=2n){
    let x=i,w=[],K=0;
    for(let j=0;j<10000;j++){
      let [y,a]=step(x);w.push(a);K+=a;
      // Inverse-compose the word from the cycle state 1. Do not use the forward C_m recurrence.
      let A=1n,B=1n;
      for(let k=w.length-1;k>=0;k--){A=(1n<<BigInt(w[k]))*A-B;B*=3n;}
      let diff=i*B-A;
      check(diff===(1n<<BigInt(K))*(y-1n),"inverse word completion");
      check(diff%(1n<<BigInt(K+1))===0n,"binary cylinder congruence");
      check(y===1n?A===i*B:5n*diff>4n*i*B,"real gap");
      // Reduce inverse rational independently by cancelling common 3 factors.
      let n=A,d=B;while(d>1n&&n%3n===0n){n/=3n;d/=3n;}
      check(y===1n?d===1n:d*(i+1n)>(1n<<BigInt(w.length)),"inverse denominator bound");
      if(y!==1n){if(A<0n)neg++;if(A>0n)pos++}
      x=y;steps++;
      if(x===1n){max=Math.max(max,w.length);break}
    }
    check(x===1n,"direct seed control");
  }
  // Independently enumerate the neutral equivalence chain by walking backwards
  // until the 3 factor is absent, then forwards to the last neutral vertex.
  let maxLength=0;
  for(let u=1n;u<=50000n;u++){
    let q=u;while(q%3n===0n)q=q/3n*4n;
    let y=2n*q+1n,found=false,len=0;
    for(;;){
      if((y-1n)/2n===u)found=true;
      let [z,a]=step(y);
      if(a!==2)break;
      y=z;len++;
    }
    check(found,"neutral chain contains source");
    let r=q,t=0;while(r%2n===0n){r/=2n;t++}
    check((y-1n)/2n===r*2n**BigInt(t%2)*3n**BigInt(Math.floor(t/2)),"neutral quotient endpoint");
    check(len===Math.floor(t/2),"neutral chain length");maxLength=Math.max(maxLength,len);
  }
  // Check the exact count-only cycle exclusion with a different enumeration
  // (all K satisfying the multiplicative upper bound, without bit_length).
  let possible=[],scanned=0;
  const L=1001n;
  check(9n*(3n*L+1n)<32n*L,"finite k range");
  for(let r=1;r<=35;r++){
    let up=(3n*L+1n)**BigInt(r),down=(3n*L)**BigInt(r);
    for(let k=0;k<2*r;k++){
      let m=r+k,P=3n**BigInt(m);
      let K=r+2*k;
      // First K with 2^K>3^m.
      while((1n<<BigInt(K))<=P)K++;
      let n=(1n<<BigInt(K))*down;
      if(n<=P*up)possible.push({a1:r,m,K,k,H:K-r-2*k});
      check(r>=35||n>P*up,"count-only cycle exclusion");
      scanned++;
    }
  }
  check(JSON.stringify(possible)===JSON.stringify([{a1:35,m:41,K:65,k:6,H:18}]),"first unexcluded class");
  return {checks:Object.values(C).reduce((a,b)=>a+b,0),counts:C,seeds:1000,steps,max,neg,pos,maxNeutralChain:maxLength,countClassesScanned:scanned,possible};
};
console.log(JSON.stringify(run(),null,2));
