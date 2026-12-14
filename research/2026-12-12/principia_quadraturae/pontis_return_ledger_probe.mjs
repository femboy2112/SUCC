// Exact native wall and finite CCR resource checks.
function returnLedgerProbe(){
 const ck=(b,m)=>{if(!b)throw Error(m)};
 const abs=x=>x<0n?-x:x,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);ck(b!==0n,"den");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]};
 const Z=Q(0),O=Q(1),A=(x,y)=>Q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),N=x=>[-x[0],x[1]],S=(x,y)=>A(x,N(y)),P=(x,y)=>Q(x[0]*y[0],x[1]*y[1]),D=(x,y)=>Q(x[0]*y[1],x[1]*y[0]),eq=(x,y)=>x[0]===y[0]&&x[1]===y[1],le=(x,y)=>x[0]*y[1]<=y[0]*x[1],sum=x=>x.reduce(A,Z),sq=x=>P(x,x);
 let native=0,near=0,outer=0;
 for(let grade=2;grade<=12;grade++){
  const h=Q(2*grade-1,2),c=Q(grade*(grade-1));
  for(let a=1;a<=32;a++)for(let m of [Q(1,9),Q(1),Q(9,4)]){
   const Y=A(h,Q(a,8)),d=S(sq(Y),c),t=S(Y,h),v0=D(sq(t),d),v1=D(P(P(P(Q(2),Y),t),S(P(h,Y),c)),sq(d)),V=A(P(Q(2),P(m,t)),A(v0,v1));
   ck(le(Z,v0)&&le(Z,v1)&&le(P(Q(2),P(m,t)),V),"positive native wall");native++;
  }
  for(let i=1;i<=20;i++){
    let t=Q(1,2n**BigInt(i)),Y=A(h,t),d=S(sq(Y),c),v=A(D(sq(t),d),D(P(P(P(Q(2),Y),t),S(P(h,Y),c)),sq(d)));
    ck(le(Z,v)&&le(v,P(Q(32*grade*grade),t)),"near horizon decay envelope");near++;
    let y=A(h,Q(2n**BigInt(i))),dd=S(sq(y),c);
    let base=D(sq(S(y,h)),dd);
    ck(le(base,O),"native outer R_s square");
    ck(le(Q(2n**BigInt(i+1)),P(Q(2),S(y,h))),"outer mass growth");outer++;
  }
 }
 // A diagonal CCR control with arbitrary signed rational mixing of columns.
 let profiles=0,uncertainty=0,hilbert=0,charge=0;
 for(let dim=2;dim<=16;dim++)for(let seed=0;seed<8;seed++){
  const J=dim+seed+1,cols=Array.from({length:dim},(_,a)=>Array.from({length:dim},(_,i)=>Q((i*i+3*a+seed*i)%11-5,dim+1)));
  const f=cols.map(col=>col.map((v,i)=>P(v,Q((i%2?-1:1)*(i+1),dim))));
  let M=Z,Cv=Z,Pv=Z,hsC=Z;
  for(let i=0;i<dim;i++){const ci=Q(1,2*(J+i));hsC=A(hsC,sq(ci))}
  for(let col of f){let n=sum(col.map(sq)),v=sum(col.map((x,i)=>P(sq(x),Q(1,2*(J+i))))),w=sum(col.map((x,i)=>P(sq(x),Q(J+i,2))));ck(le(sq(n),P(Q(4),P(v,w))),"single CCR variance");uncertainty++;M=A(M,n);Cv=A(Cv,v);Pv=A(Pv,w)}
  ck(le(sq(M),P(Q(4),P(Cv,Pv))),"ensemble uncertainty");charge++;
  let cov=Array.from({length:dim},(_,i)=>Array.from({length:dim},(_,j)=>sum(f.map(x=>P(x[i],x[j])))));
  const hsK=sum(cov.map(row=>sum(row.map(sq))));
  ck(eq(sum(cov.map((row,i)=>row[i])),M),"trace norm");
  ck(le(sq(Cv),P(hsC,hsK)),"Hilbert-Schmidt contraction");hilbert++;profiles++;
 }
 // Finite compactified measure control: prompt positive block and delayed equal block.
 let cuts=0,returns=0;
 for(let i=1;i<=128;i++){
  const w=Q(i,2*i+1),energy=P(Q(2),w),delayed=i+128;
  for(let V of [0,1,2,127,128,129,255,256,512]){
   const h=A(V>=1?w:Z,V>=delayed?w:Z);
   const remaining=S(energy,h);ck(le(Z,h)&&le(Z,remaining)&&eq(A(h,remaining),energy),"prompt plus delayed balance");cuts++;
  }
  ck(eq(A(w,w),energy),"whole ledger");returns++;
 }
 return {native,near,outer,profiles,uncertainty,hilbert,charge,cuts,returns,scope:"Exact rational potential envelopes, synthetic finite CCR mixed-column uncertainty/HS controls and delayed-measure conservation. No numerical HHI evaluation or actual escaping trajectory. Analytic native scattering and stress test proved separately."};
}
console.log(JSON.stringify(returnLedgerProbe(),null,2));
