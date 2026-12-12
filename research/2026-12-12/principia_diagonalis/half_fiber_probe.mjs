// Exact finite arithmetic checks; node, no dependencies.
function probe(){
  const assert=(ok,m)=>{if(!ok)throw Error(m)};
  const mod=(x,m)=>(x%m+m)%m;
  const T=x=>x%2n?(3n*x+1n)/2n:x/2n;
  const inv3=M=>(M%3n===1n?2n*M+1n:M+1n)/3n;
  const fiber=(y,M)=>[2n*y,mod((2n*y-1n)*inv3(M),M)];
  let fibers=0, wordChecks=0, walshChecks=0, matrixChecks=0, fourBitFibers=0;
  for(let N=1;N<=12;N++){
    const M=1n<<BigInt(N), half=M/2n, seen=new Set();
    for(let y=0n;y<half;y++){
      const [a,b]=fiber(y,M);
      assert(a%2n===0n&&b%2n===1n&&a!==b,"opposite parity");
      assert(mod(T(a),half)===y&&mod(T(b),half)===y,"two preimages");
      seen.add(String(a));seen.add(String(b));fibers++;
    }
    assert(BigInt(seen.size)===M,"all residues");
    // Pairing toggles first chronological bit and preserves all later bits.
    for(let z=0n;z<M;z++){
      const y=mod(T(z),half),[a,b]=fiber(y,M),p=z%2n?a:b;
      let x=z,w=p;
      assert(x%2n!==w%2n,"first bit");
      x=T(x);w=T(w);
      for(let j=1;j<N;j++){assert(x%2n===w%2n,"later bit");x=T(x);w=T(w)}
      wordChecks++;
    }
    if(N>=4){
      for(let y=0n;y<(M>>4n);y++){
        let prev=[y];
        for(let j=N-4;j<N;j++)prev=prev.flatMap(x=>fiber(x,1n<<BigInt(j+1)));
        assert(new Set(prev.map(String)).size===16,"16 preimages");
        for(let x of prev){for(let i=0;i<4;i++)x=T(x);assert(mod(x,M>>4n)===y,"4 shifts")}
        fourBitFibers++;
      }
    }
  }
  const sign=(x,h)=>{let z=x&h,s=1;while(z){s=-s;z&=z-1}return s};
  for(let N=1;N<=8;N++)for(let h=0;h<(1<<N);h++)for(let x=0;x<(1<<N);x++){
    assert(sign(x^1,h)===(h&1?-1:1)*sign(x,h),"Walsh sibling");
    assert(sign(x^((1<<N)-1),h)===sign((1<<N)-1,h)*sign(x,h),"Walsh mirror");
    walshChecks++;
  }
  // Integer matrices 2G, exact conformal Lorentz identity and chronological products.
  const mul=(a,b)=>[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]];
  const eq=(a,b)=>a.every((x,i)=>x===b[i]);
  const det=a=>a[0]*a[3]-a[1]*a[2];
  const eta=[1n,0n,0n,-1n];
  const A=e=>[2n,BigInt(2*e-1),BigInt(2*e-1),2n];
  for(let e=0;e<2;e++)assert(eq(mul(mul(A(e),eta),A(e)),[3n,0n,0n,-3n]),"Lorentz");
  for(let N=1;N<=10;N++)for(let word=0;word<(1<<N);word++){
    let P=[1n,0n,0n,1n],k=0;
    for(let j=0;j<N;j++){const e=(word>>j)&1;k+=e;P=mul(A(e),P)}
    const u=3n**BigInt(k),v=3n**BigInt(N-k);
    assert(eq(P,[(u+v)/2n,(u-v)/2n,(u-v)/2n,(u+v)/2n]),"product");
    assert(det(P)===3n**BigInt(N),"determinant");
    matrixChecks++;
  }
  let positiveEndpointChecks=0;
  for(let y=1n;y<=1024n;y++){
    assert(((2n*y-1n)%3n===0n)===(y%3n===2n),"positive sibling gate");
    positiveEndpointChecks++;
  }
  return {fibers,wordChecks,walshChecks,matrixChecks,fourBitFibers,positiveEndpointChecks};
}
console.log(JSON.stringify(probe(),null,2));
