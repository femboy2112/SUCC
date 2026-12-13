// Exact finite controls; no selected-orbit or universal convergence inference.
function probe(){
  const assert=(v,msg)=>{if(!v)throw Error(msg)};
  const mod=(x,m)=>((x%m)+m)%m;
  const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return Math.abs(a)};
  let affineCases=0, affinePairs=0, graphPairs=0, graphModuli=0, liftCases=0, pathCases=0;
  for(let a=1;a<=16;a++)for(let b=1;b<=16;b++)if(gcd(a,b)===1)for(let M=1;M<=64;M++) {
    const c=7; let x0=0;while((a*x0+c)%b!==0)x0++;const y0=(a*x0+c)/b;
    const X=new Map(),Y=new Map(),pairs=new Set();
    for(let h=0;h<M;h++){const x=mod(x0+b*h,M),y=mod(y0+a*h,M);if(!X.has(x))X.set(x,new Set());if(!Y.has(y))Y.set(y,new Set());X.get(x).add(y);Y.get(y).add(x);pairs.add(x+":"+y)}
    assert(pairs.size===M,"joint collision");
    assert(X.size===M/gcd(M,b)&&Y.size===M/gcd(M,a),"marginal rank");
    assert([...X.values()].every(s=>s.size===gcd(M,b)),"forward ambiguity");
    assert([...Y.values()].every(s=>s.size===gcd(M,a)),"reverse ambiguity");
    affineCases++;affinePairs+=M;
  }
  const reachable=(x,M,a=3)=>{const inv=(M+1)/2,seen=new Set([x]),todo=[x];for(let j=0;j<todo.length;j++){let z=todo[j];for(const y of [mod(inv*z,M),mod(inv*(a*z+1),M)])if(!seen.has(y)){seen.add(y);todo.push(y)}}return seen};
  for(let M=1;M<=151;M+=2){
    let isUnit=x=>M%3!==0||x%3!==0,inv=(M+1)/2;
    for(let x=0;x<M;x++){
      const seen=reachable(x,M),orbit=new Set([x]);let z=mod(inv*x,M);while(!orbit.has(z)){orbit.add(z);z=mod(inv*z,M)}
      for(let y=0;y<M;y++){let predicted=isUnit(y)||(!isUnit(x)&&orbit.has(y));assert(seen.has(y)===predicted,`SCC mismatch M=${M},${x},${y}`);graphPairs++}
    }graphModuli++;
  }
  const T=(n,a=3)=>n%2?(a*n+1)/2:n/2;
  for(let l=0;l<=7;l++){
    const P=2**l;
    for(let x0=0;x0<P;x0++){
      let z=x0,w=[],s=0;for(let j=0;j<l;j++){w.push(z%2);s+=z%2;z=T(z)}
      for(const M of [1,3,5,9,15,27,35,45]){
        let inv=(M+1)/2;
        for(let r=0;r<M;r++){
          let h=0;while(mod(x0+P*h,M)!==r)h++;
          let x=x0+P*h;if(x===0)x+=P*M;
          let predicted=r;
          for(const bit of w){assert(x%2===bit,"CRT word legality");x=T(x);predicted=mod(inv*(bit?3*predicted+1:predicted),M)}
          assert(mod(x,M)===predicted,"CRT path endpoint");
          liftCases++;
        }
      }
      for(const h of [1,3,11,40]){
        let x=x0+P*h,y=x+P*13,xx=x,yy=y;
        for(let j=0;j<l;j++){assert(xx%2===w[j]&&yy%2===w[j],"marked path");xx=T(xx);yy=T(yy)}
        assert(yy-xx===3**s*13,"uncancelled valuation transport");pathCases++;
      }
    }
  }
  assert(!reachable(1,3).has(0)&&reachable(0,3).has(1),"strict ternary diode");
  assert(reachable(1,5).has(0)&&!reachable(1,5,5).has(0),"multiplier mutation");
  const cycle=[13,33,83,208,104,52,26,13];
  assert(cycle.slice(0,-1).every((x,i)=>T(x,5)===cycle[i+1]),"5x+1 control");
  assert(T(1)===2&&T(2)===1,"no strict global ranking");
  for(let x=0;x<100;x++)assert((2*x)/2===x,"path cancellation");
  return {affineCases,affinePairs,graphModuli,graphPairs,liftCases,pathCases,controls:["ternary diode","5x+1 prime mutation","5x+1 nontrivial cycle","1↔2 ranking obstruction","multiply/divide cancellation"]};
}
console.log(JSON.stringify(probe(), null, 2));
