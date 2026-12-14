// Independent endpoint-ray cross-grade compiler, exact residue coverage and literal lift replay.
function crossGradeSurvey(){
 const ck=(b,m)=>{if(!b)throw Error(m)};
 const P=Array.from({length:20},(_,i)=>3**i);
 const T=x=>x%2n?(3n*x+1n)/2n:x/2n;
 const replay=(n,w,l)=>{for(let j=0;j<l;j++){ck(Number(n%2n)===((w>>j)&1),"guard");n=T(n)}return n};
 let levels=[[],[],[{r:3,z:8,s:2,w:3}]],results=[],checks=0,fixtures=[];
 for(let l=2;l<18;l++){
  const X=2**l;levels[l+1]=[];
  for(const a of levels[l])for(let b=0;b<2;b++){
   let y=a.z+P[a.s]*b,e=y%2,z=(e?3*y+1:y)/2;
   levels[l+1].push({r:a.r+X*b,z,s:a.s+e,w:a.w+(e<<l)});
  }
 }
 for(let l=2;l<=18;l++){
  let X=2**l;
  for(const a of levels[l]){
   const h=(((-a.r)*(X%3))%3+3)%3;
   a.l=l;a.X=X;a.G=P[a.s];a.n=a.r+X*h;a.y=a.z+a.G*h;
   ck(a.n%12===3&&a.n<3*X&&a.y<3*a.G,"marked rays");
  }
 }
 for(let [p,L] of [[4,6],[6,8],[8,10],[10,12],[12,14],[14,16],[16,18]]){
  let upper=levels[p],bank=Array.from({length:L+1},()=>[]);
  for(let l=2;l<=L;l++)for(let v of levels[l])bank[v.s].push(v);
  let denom=BigInt(P[L-2]),total=0n,eventual=0n,rules=0,kept=0,full=0,maxshift=0,gradeRules=0;
  for(let s=2;s<=p;s++){
   const us=upper.filter(a=>a.s===s),index=Array.from({length:L+1},()=>new Map());
   if(!us.length)continue;
   for(let t=2;t<=L;t++)for(let v of bank[t]){
    let key=v.y%P[Math.min(t,s)+1],a=index[t].get(key);
    if(!a)index[t].set(key,a=[]);a.push(v)
   }
   for(let u of us){
    const all=new Map(),uniform=new Map();
    for(let t=2;t<=L;t++)for(let v of index[t].get(u.y%P[Math.min(t,s)+1])??[]){
     // Intersect the two endpoint rays, independent of the earlier h-coordinate solver.
     const Y=Math.max(u.y,v.y),G=P[Math.max(t,s)+1],k0=(Y-u.y)/(3*u.G),j0=(Y-v.y)/(3*v.G);
     ck(Number.isInteger(k0)&&Number.isInteger(j0)&&k0>=0&&j0>=0,"endpoint intersection");
     const N=u.n+3*u.X*k0,Z=v.n+3*v.X*j0,A=u.X*G/u.G,B=v.X*G/v.G;
     const d=Math.max(0,t-s),period=P[d];
     ck(k0<period&&N%12===3&&Z%12===3&&A%12===0&&B%12===0,"source rays");
     if(A<B||(A===B&&N<=Z))continue;
     const shift=N>Z?0:Math.floor((Z-N)/(A-B))+1;
     ck(N+A*shift>Z+B*shift&&(shift===0||N+A*(shift-1)<=Z+B*(shift-1)),"minimal threshold");
     rules++;if(p!==v.l||s!==t)gradeRules++;maxshift=Math.max(maxshift,shift);
     let key=d+","+k0,c={d,k0,shift,N,Z,A,B,Y,G,u,v};
     if(!all.has(key)||all.get(key).shift>shift)all.set(key,c);
     if(!shift&&!uniform.has(key))uniform.set(key,c);
    }
    function weight(m,verify){
     let sum=0n,keep=new Set();
     for(let c of [...m.values()].sort((a,b)=>a.d-b.d||a.k0-b.k0)){
      if(Array.from({length:c.d+1},(_,j)=>j+","+(c.k0%P[j])).some(k=>keep.has(k)))continue;
      keep.add(c.d+","+c.k0);sum+=denom/BigInt(P[c.d]);
      if(verify)for(let h of [0,1,19]){
       const n=BigInt(c.N)+BigInt(c.A)*BigInt(h),z=BigInt(c.Z)+BigInt(c.B)*BigInt(h),y=BigInt(c.Y)+BigInt(c.G)*BigInt(h);
       ck(z<n&&z%12n===3n&&n%12n===3n,"strict same-lane lift");
       ck(replay(n,c.u.w,p)===y&&replay(z,c.v.w,c.v.l)===y,"two literal histories");checks++;
      }
     }
     return [sum,keep.size]
    }
    const [a,k]=weight(uniform,true),[b]=weight(all,false);
    total+=a;eventual+=b;kept+=k;if(a===denom)full++;
   }
  }
  function frac(n,d){let a=n,b=d;while(b)[a,b]=[b,a%b];return `${n/a}/${d/a}`}
  let D=denom*BigInt(upper.length);
  results.push({p,L,upper:upper.length,rules,gradeRules,kept,full,maxshift,uniform:frac(total,D),eventual:frac(eventual,D)});
 }
 for(let h of [0n,1n,17n,1000000n]){
  let n=63n+6912n*h,z=27n+3072n*h,y=182n+19683n*h;
  ck(replay(n,63,8)===y&&replay(z,3+8+16+32+64+128+512,10)===y,"growing fixture");
  ck(z<n&&y>n,"actual growing source");fixtures.push([String(n),String(z),String(y)]);
 }
 return {results,checks,fixtures};
}
console.log(JSON.stringify(crossGradeSurvey(),null,2));
