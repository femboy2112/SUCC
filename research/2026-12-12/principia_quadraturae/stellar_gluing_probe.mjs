// Exact integral harmonic-proxy pressure release, original integer common-future gluing.
function stellarSheet(){
 const ck=(x,m)=>{if(!x)throw Error(m)};
 const T=x=>x%2?(3*x+1)/2:x/2;
 const M=2**29, A=1n<<40n, B=BigInt(M);
 function weights(n){
  let raw=Array.from({length:n},(_,i)=>A/BigInt(i+1)),s=raw.reduce((a,b)=>a+b,0n),out=raw.map(a=>Number(B*a/s));
  let rem=M-out.reduce((a,b)=>a+b,0);ck(rem>=0&&rem<n,"harmonic rounding");
  for(let i=0;i<rem;i++)out[i]++;return out
 }
 function metrics(P,Q){let e=0,d=0,b=0,l=0;for(let i=0;i<P.length;i++){if(!P[i]&&!Q[i])continue;l++;if(!Q[i])e+=P[i];d+=Math.max(P[i]-Q[i],0);if(Q[i])b+=Q[i];}return {e,d,b,l}}
 let rows=[],certChecks=0,merges=0,releaseChecks=0,steps=0,treeChecks=0;
 for(let H of [64,256,1024,4096,16384,65536]){
  const Ks=[Math.floor(Math.sqrt(H)),Math.floor(H**(7/8))],p0=weights(H),q0=Ks.map(K=>weights(K));
  let par=Int32Array.from({length:H},(_,i)=>i),sz=new Int32Array(H).fill(1),P=Float64Array.from(p0),Qs=q0.map(q=>Float64Array.from({length:H},(_,i)=>q[i]||0)),owner=new Map(),current=Int32Array.from({length:H},(_,i)=>i+1);
  const root=i=>{while(par[i]!==i){par[i]=par[par[i]];i=par[i]}return i};
  const d0=Qs.map(Q=>metrics(P,Q));let d=d0.map(x=>x.d),e=d0.map(x=>x.e),nregion=H;
  function unite(i,j,di,dj,w){
    let a=root(i),b=root(j);if(a===b)return;
    let x=i+1,y=j+1;for(let k=0;k<di;k++)x=T(x);for(let k=0;k<dj;k++)y=T(y);
    ck(x===w&&y===w,"actual merge certificate");certChecks++;
    if(sz[a]<sz[b])[a,b]=[b,a];
    for(let t=0;t<Qs.length;t++){
      const Q=Qs[t],u=P[a]-Q[a],v=P[b]-Q[b],rel=Math.max(u,0)+Math.max(v,0)-Math.max(u+v,0);
      ck(rel===Math.min(Math.max(u,0),Math.max(-v,0))+Math.min(Math.max(v,0),Math.max(-u,0)),"merge relief");
      d[t]-=rel;const old=(Q[a]===0?P[a]:0)+(Q[b]===0?P[b]:0);
      Q[a]+=Q[b];Q[b]=0;const ne=Q[a]===0?P[a]+P[b]:0;ck(old>=ne,"access relief");e[t]-=old-ne;releaseChecks++;
    }
    P[a]+=P[b];P[b]=0;par[b]=a;sz[a]+=sz[b];nregion--;merges++;
  }
  for(let k=0;k<=128;k++){
   for(let i=0;i<H;i++){
    const w=current[i];ck(Number.isSafeInteger(w)&&w>0,"positive actual state");let v=owner.get(w);
    if(v)unite(i,v[0],k,v[1],w);else owner.set(w,[i,k]);
   }
   if([0,4,8,16,32,64,128].includes(k)){
    for(let t=0;t<Ks.length;t++){
      const Q=Qs[t],a=metrics(P,Q);ck(a.e===e[t]&&a.d===d[t]&&a.b===M&&a.l===nregion,"full metric replay");
      let cong=d[t]-e[t],peak=0,maxMass=0;
      for(let j=0;j<H;j++)if(P[j]||Q[j]){if(Q[j])peak=Math.max(peak,P[j]/Q[j]);maxMass=Math.max(maxMass,P[j]);}
      rows.push({H,K:Ks[t],depth:k,regions:nregion,defectUnits:d[t],missingUnits:e[t],congestionUnits:cong,peakDensity:peak,largestComponentMass:maxMass/M});
    }
    treeChecks++;
   }
   if(k<128){for(let i=0;i<H;i++){let x=T(current[i]);ck(Number.isSafeInteger(x)&&x>0&&x<=2147483647,"int32 state");current[i]=x;steps++}}
  }
 }
 return {denom:M,rows,certChecks,merges,releaseChecks,steps,treeChecks}
}
console.log(JSON.stringify(stellarSheet(),null,2));
