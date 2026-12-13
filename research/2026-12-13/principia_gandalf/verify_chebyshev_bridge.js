// Exact BigInt controls; run with node verify_chebyshev_bridge.js.
function verifyChebyshevBridge() {
  const assert=(x,msg)=>{if(!x)throw Error(msg)};
  const pow=(a,n)=>a**BigInt(n);
  function mul(a,b){let c=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return c;}
  function ppow(a,k){let b=[1n];while(k){if(k%2)b=mul(a,b);k=Math.floor(k/2);if(k)a=mul(a,a);}return b;}
  function cheb2(j){let a=[0n,1n];for(let k=0;k<j;k++){a=mul(a,a).map(x=>2n*x);a[0]-=1n;}return a;}
  const at1=a=>a.reduce((s,x)=>s+x,0n);
  const der=a=>a.reduce((s,x,i)=>s+BigInt(i)*x,0n);
  let full=0,rails=0,words=0,crt=0,arithmetic=0;
  for(let n=0;n<=5;n++){
    let f=[1n],g=[1n];
    for(let j=0;j<n;j++){const t=cheb2(j); f=mul(f,t);g=mul(g,ppow(t,Number(pow(3n,n-1-j))));}
    const a=cheb2(n);
    assert(at1(f)===1n&&at1(g)===1n,"normalization");
    assert(BigInt(g.length-1)===pow(3n,n)-pow(2n,n),"degree");
    assert(der(f)===(pow(4n,n)-1n)/3n,"variance");
    assert(der(g)===pow(4n,n)-pow(3n,n),"signal");
    assert(der(a)-der(g)===pow(3n,n),"derivative gap");full++;
  }
  let v=0n,g=0n,a=1n;
  for(let n=0;n<=128;n++){
    assert(v===(a-1n)/3n&&g===a-pow(3n,n),"rail recurrence");
    if(n)assert(3n*v+1n===a&&v%2n===1n,"inverse rail");
    v=4n*v+1n;g=3n*g+a;a*=4n;rails++;
  }
  for(let m=0;m<=10;m++)for(let w=0;w<2**m;w++){
    const bits=Array.from({length:m},(_,j)=>(w>>j)&1);
    let suffix=bits.reduce((a,b)=>a+b,0),c=0n,q=0n,jet1=0n,jet3=0n;
    for(let j=0;j<m;j++){
      const b=bits[j];suffix-=b;
      c=pow(3n,b)*c+BigInt(b)*pow(2n,j);q+=BigInt(b)*pow(2n,j);
      let d=1n;for(let k=0;k<Math.floor(j/2);k++)d*=4n;
      const count=BigInt(b)*pow(2n,j%2);
      jet1+=count*d;jet3+=count*pow(3n,suffix)*d;
    }
    assert(q===jet1&&c===jet3,"word analytic jets");words++;
  }
  function T(x){return x%2n===0n?x/2n:(3n*x+1n)/2n;}
  for(let n=1;n<=12;n++)for(let t=0;t<=16;t++){
    let x=1n+pow(4n,n)*BigInt(t);const y0=x;
    for(let i=0;i<n;i++){assert(x%4n===1n,"word cylinder");x=T(T(x));}
    assert(x===1n+pow(3n,n)*BigInt(t),"trivial cycle cylinder");
    assert(pow(4n,n)*x===pow(3n,n)*y0+pow(4n,n)-pow(3n,n),"signal");arithmetic++;
  }
  // finite circle relation: enumerate all pairs of exponents, compare to common-lift image.
  for(const M of [2,3,4,5,6,7,8,9,12,16,21,24,27,32,36,49])for(let n=1;n<=5;n++){
    const mm=BigInt(M),A=pow(4n,n),B=pow(3n,n);
    const pairs=new Set();
    for(let t=0n;t<mm;t++)pairs.add(`${A*t%mm},${B*t%mm}`);
    assert(pairs.size===M,"injective joint lift");
    let found=0;
    for(let x=0n;x<mm;x++)for(let y=0n;y<mm;y++)if((A*y-B*x)%mm===0n){
      assert(pairs.has(`${x},${y}`),"fiber relation");found++;
    }
    assert(found===M,"fiber size");crt++;
  }
  return {full_polynomial_cases:full,exact_rail_levels:rails,marked_word_jet_cases:words,actual_shortened_cylinder_cases:arithmetic,finite_circle_fiber_cases:crt};
}
console.log(JSON.stringify(verifyChebyshevBridge(),null,2));
