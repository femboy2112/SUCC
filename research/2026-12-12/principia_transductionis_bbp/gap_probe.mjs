// Exact weighted circular gap-action and equally weighted quantile identities.
function probe(){
 const ok=(v,m)=>{if(!v)throw Error(m)};
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b===0n)throw Error("div0");if(b<0n){a=-a;b=-b};let g=gcd(a,b);return [a/g,b/g]};
 const add=(a,b)=>Q(a[0]*b[1]+a[1]*b[0],a[1]*b[1]),sub=(a,b)=>add(a,Q(-b[0],b[1])),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),sq=a=>mul(a,a),cube=a=>mul(a,sq(a)),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],le=(a,b)=>a[0]*b[1]<=b[0]*a[1],sum=a=>a.reduce(add,Q(0));
 const B2=t=>add(sub(sq(t),t),Q(1,6));
 let cases=0,weightedPairs=0,quantileChecks=0,minimizers=0;
 for(let L=2;L<=23;L++)for(let B=1;B<=17;B++)for(let seed=0;seed<4;seed++){
  const counts=new Map();
  for(let j=0;j<B;j++){let a=(j*j*7+j*13+seed*(j+3))%L;counts.set(a,(counts.get(a)||0)+(seed===0?1:1+(j+seed)%4));}
  const xs=[...counts.keys()].sort((a,b)=>a-b),m=xs.length,total=[...counts.values()].reduce((a,b)=>a+b,0);
  const w=xs.map(a=>Q(counts.get(a),total));
  let J=Q(0);
  for(let i=0;i<m;i++)for(let j=0;j<m;j++){J=add(J,mul(mul(w[i],w[j]),B2(Q(Math.abs(xs[i]-xs[j]),L))));weightedPairs++}
  const y=xs.map(x=>Q(x-xs[0],L));y.push(Q(1));
  const ell=[],mid=[];let cum=Q(0);
  for(let i=0;i<m;i++){
    if(i>0)cum=add(cum,w[i]);
    ell.push(sub(y[i+1],y[i]));
    mid.push(sub(cum,div(add(y[i],y[i+1]),Q(2))));
  }
  const mean=sum(ell.map((a,i)=>mul(a,mid[i])));
  const gap=sum(ell.map(cube)),bias=sum(ell.map((a,i)=>mul(a,sq(sub(mid[i],mean)))));
  ok(eq(J,add(div(gap,Q(6)),mul(Q(2),bias))),"gap integral");
  const a=Q(1,m),excess=sum(ell.map(x=>mul(sq(sub(x,a)),add(x,mul(Q(2),a)))));
  ok(eq(J,add(Q(1,6*m*m),add(div(excess,Q(6)),mul(Q(2),bias)))),"exact capacity floor");
  ok(le(Q(1,6*m*m),J),"lower bound");
  const uniform=ell.every(x=>eq(x,a))&&w.every(x=>eq(x,a));
  ok(eq(J,Q(1,6*m*m))===uniform,"equality characterization");
  if(uniform)minimizers++;
  if(seed===0){
    const arr=[];for(let x of xs)for(let k=0;k<counts.get(x);k++)arr.push(x);
    const q=arr.map((x,i)=>sub(Q(x,L),Q(i,B))),center=div(sum(q),Q(B)),varq=div(sum(q.map(x=>sq(sub(x,center)))),Q(B));
    ok(eq(J,add(Q(1,6*B*B),mul(Q(2),varq))),"quantile variance");quantileChecks++;
  }
  cases++;
 }
 return {cases,weightedPairs,quantileChecks,minimizers};
}
console.log(JSON.stringify(probe(),null,2));
