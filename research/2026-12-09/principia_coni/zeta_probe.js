// Exact profinite Euler-projector and actual finite-shell diagnostics. node zeta_probe.js
console.log(JSON.stringify((function zetaCompletionProbe(){
 const ok=(c,s)=>{if(!c)throw Error(s)},b=16n,abs=x=>x<0n?-x:x,mod=(x,m)=>(x%m+m)%m,gcd=(a,d)=>{a=abs(a);d=abs(d);while(d)[a,d]=[d,a%d];return a},lcm=(a,d)=>a/gcd(a,d)*d;
 function inv(a,m){if(m===1n)return 0n;let r=m,s=mod(a,m),t=0n,u=1n;while(s){let k=r/s;[r,s]=[s,r-k*s];[t,u]=[u,t-k*u]}ok(r===1n,"inverse");return mod(t,m)}
 function fac(L){let n=L,f=[];for(let p=2;p*p<=n;p++){if(n%p)continue;let a=0;while(n%p===0){n/=p;a++}f.push([p,a])}if(n>1)f.push([n,1]);return f}
 const counts={finiteWeights:0,characterSurvivals:0,semigroupMeetCases:0,traceCases:0,projectorEntries:0,sourceTransitions:0,crtVertices:0,projectionCells:0,crossDecompositions:0,lockChecks:0};
 const gs=(L)=>Array.from({length:L},(_,i)=>i+1).filter(d=>L%d===0);
 function weights(L,s){const ds=gs(L),f=fac(L);let den=BigInt(L)**BigInt(s),out=new Map();for(let d of ds){let n=1n;for(let [p,A] of f){let a=0,v=d;while(v%p===0){v/=p;a++}let P=BigInt(p);n*=a===A?1n:(P**BigInt(s*(A-a))-P**BigInt(s*(A-a-1)))}out.set(d,n);counts.finiteWeights++}ok([...out.values()].reduce((a,c)=>a+c,0n)===den,"normalized finite Euler weights");return {ds,den,out}}
 for(const L of [8,12,18,24,45,60,72,105]){
  const w={};for(const s of [1,2,3,4,5,6]){let W=weights(L,s);w[s]=W;
   for(const d of W.ds){let sum=W.ds.filter(e=>e%d===0).reduce((a,e)=>a+W.out.get(e),0n);ok(sum*BigInt(d)**BigInt(s)===W.den,"character eigenvalue");counts.characterSurvivals++}
   let trace=0n,diag=0n;for(let k=0;k<L;k++){let d=BigInt(L)/gcd(BigInt(L),BigInt(k));trace+=W.den/(d**BigInt(s))}for(let d of W.ds)diag+=W.out.get(d)*BigInt(d);
   ok(trace===diag,"trace as expected dimension");counts.traceCases++;
  }
  for(const s of [1,2,3])for(const t of [1,2,3]){let V=new Map(w[s+t].ds.map(d=>[d,0n]));
   for(const d of w[s].ds)for(const e of w[t].ds){let f=Number(gcd(BigInt(d),BigInt(e)));V.set(f,V.get(f)+w[s].out.get(d)*w[t].out.get(e));counts.semigroupMeetCases++}
   for(const [d,v] of V)ok(v===w[s+t].out.get(d),"meet law / semigroup");
  }
  for(const d of gs(L))for(const e of gs(L)){let f=Number(gcd(BigInt(d),BigInt(e))),expected=L*d*e/f; // check product kernel coefficient by counting common intermediate residues
   for(let y=0;y<L;y++){let N=0;for(let x=0;x<L;x++)if(x%d===0&&(x-y)%e===0)N++;ok(N*d*e===((y%f===0)?L*f:0),"finite projector meet");counts.projectorEntries++}
  }
 }
 // Actual terminal source, directly reconstructed from the literal signed lanes.
 const Bs=[64,256,1024,2048],rows=[],terms=[[1,60],[4,-30],[5,-15],[6,-15]];
 let a=0n,D=1n;
 for(let n=1;n<=2*Bs.at(-1)+1;n++){let d=1n;for(const [j] of terms)d=lcm(d,BigInt(8*n-8+j));let c=0n;for(const [j,w] of terms)c+=BigInt(w)*(d/BigInt(8*n-8+j));let g=gcd(c,d);c/=g;d/=g;let dn=lcm(D,d);a=b*a*(dn/D)+c*(dn/d);D=dn;rows.push({a,D});counts.sourceTransitions++}
 const phase=(a,d)=>2*Math.PI*Number((mod(a,d)<<52n)/d)/2**52;
 const result=[];
 for(const B of Bs){
  const N=2*B+1,T=rows[N-1],g=gcd(T.a,T.D),a=T.a/g,q=T.D/g;let Q=1n,E=q;
  for(const p of [3n,5n])while(E%p===0n){E/=p;Q*=p}
  const c=mod(a*inv(E,Q),Q),u=mod(a*inv(Q,E),E),z=(a-c*E-u*Q)/q,S=b**BigInt(B),w=mod(z+c*inv(Q,S),S),lock=mod(c*inv(Q,S),S);
  const A=[],F=[],Z=[],C=[],vInv=inv(b,Q);let p=c,L=1n;
  for(let t=1;t<=B;t++){L*=b;p=p*vInv%Q;let f=w%L,fl=lock%L;ok(mod(p*L+f*Q-z*Q-c,Q*L)===0n,"actual CRT vertex");counts.crtVertices++;
   ok(mod(p*L+fl*Q-c,Q*L)===0n,"dyadic lock vertex");counts.lockChecks++;
   let x=phase(p,Q),y=phase(f,L),v=phase(z*Q+c,Q*L),cl=phase(fl,L);
   A.push([Math.cos(x),Math.sin(x)]);F.push([Math.cos(y),Math.sin(y)]);Z.push([Math.cos(v),Math.sin(v)]);C.push([Math.cos(cl),Math.sin(cl)]);
  }
  function mean(V){let re=0,im=0;for(const [x,y] of V){re+=x;im+=y}return[re/B,im/B]}
  function mul(x,y){return[x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]]}
  const W=mean(Z),Lw=mean(A.map((x,i)=>mul(x,C[i])));
  const powers=[];
  // Exact finite membership and numerical projection diagnostics; m=1,...,B-1.
  for(let m=1;m<B;m++){
   const ar=new Float64Array(m),ai=new Float64Array(m),fr=new Float64Array(m),fi=new Float64Array(m),zr=new Float64Array(m),zi=new Float64Array(m),cr=new Float64Array(m),ci=new Float64Array(m),ns=new Uint32Array(m);
   for(let i=0;i<B;i++){let r=i%m;ns[r]++;ar[r]+=A[i][0];ai[r]+=A[i][1];fr[r]+=F[i][0];fi[r]+=F[i][1];zr[r]+=Z[i][0];zi[r]+=Z[i][1];cr[r]+=C[i][0];ci[r]+=C[i][1]}
   let ap=0,fp=0,zp=0,cp=0,pr=0,pi=0,lr=0,li=0;
   for(let j=0;j<m;j++){let d=ns[j]*B;ok(ns[j]===Math.floor((B-1-j)/m)+1,"residue cell counts");counts.projectionCells++;ap+=(ar[j]**2+ai[j]**2)/d;fp+=(fr[j]**2+fi[j]**2)/d;zp+=(zr[j]**2+zi[j]**2)/d;cp+=(cr[j]**2+ci[j]**2)/d;pr+=(ar[j]*fr[j]-ai[j]*fi[j])/d;pi+=(ar[j]*fi[j]+ai[j]*fr[j])/d;lr+=(ar[j]*cr[j]-ai[j]*ci[j])/d;li+=(ar[j]*ci[j]+ai[j]*cr[j])/d}
   const rem=[W[0]-pr,W[1]-pi],rlock=[Lw[0]-lr,Lw[1]-li];
   ok(Math.hypot(pr,pi)<=Math.sqrt(ap*fp)+1e-10&&Math.hypot(rem[0],rem[1])<=Math.sqrt(Math.max(0,(1-ap)*(1-fp)))+1e-9,"Cauchy bounds");ok(Math.hypot(rlock[0],rlock[1])<=Math.sqrt(Math.max(0,(1-ap)*(1-cp)))+1e-9,"lock Cauchy");counts.crossDecompositions++;
   ok(ap>=-1e-12&&ap<=1+1e-12&&zp>=W[0]**2+W[1]**2-1e-10,"projection range");
   powers.push({ap,fp,zp,cp,pr,pi,lr,li});
  }
  for(const c0 of [0.5,1,2,4]){
   const s=1+c0/Math.log(B);let z0=0,ap=0,fp=0,zp=0,cp=0,pr=0,pi=0,lr=0,li=0;
   for(let m=1;m<B;m++){const w=m**(-s),v=powers[m-1];z0+=w;ap+=w*v.ap;fp+=w*v.fp;zp+=w*v.zp;cp+=w*v.cp;pr+=w*v.pr;pi+=w*v.pi;lr+=w*v.lr;li+=w*v.li}
   const tailLo=B**(1-s)/(s-1),tailHi=tailLo+B**(-s),qLo=tailLo/(z0+tailLo),qHi=tailHi/(z0+tailHi),qhat=(qLo+qHi)/2;
   result.push({B,c:c0,s,tailLo:qLo,tailHi:qHi,asymptoticTail:Math.exp(-c0),primaryPower:qhat+(1-qhat)*ap/z0,lowPrimaryPower:ap/z0,lowComplementPower:fp/z0,lowFullPhasePower:zp/z0,lowLockedComplementPower:cp/z0,actualGroupedW:Math.hypot(...W),lockedGroupedW:Math.hypot(...Lw),lowPredictedSigned:Math.hypot(pr,pi)/z0,lowResidualSigned:Math.hypot(W[0]-pr/z0,W[1]-pi/z0),lockedLowResidual:Math.hypot(Lw[0]-lr/z0,Lw[1]-li/z0)});
  }
 }
 return {counts,rows:result,notes:"Finite Euler weights, character survival, projector composition, source/CRT and membership tests exact integer. Phase/correlation and zeta tail ratios are floating diagnostics; integral-tail formulas are analytic bounds before rounding. Lock changes the complement, not an alternative literal zero-seed source."}
})(),null,2));
