function directionisProbe(){
 const A=(v,s)=>{if(!v)throw Error(s)};
 const mod=(a,m)=>(a%m+m)%m;
 const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a};
 const lcm=(a,b)=>a/gcd(a,b)*b;
 const inv=(a,m)=>{if(m===1n)return 0n;let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}A(r===1n,"inverse");return mod(x,m)};
 const counts={toyVertices:0,toyWords:0,sourceSteps:0,terminalSplits:0,lockAliases:0,actualVertices:0,lockVertices:0,blockReconstruct:0,reverseDecodes:0,forwardDecodes:0,entropyLedgers:0,directionKL:0,predictorDecodes:0,negativeControls:0};
 const rnd=x=>Math.round(x*1e9)/1e9;
 function H(m,n){let h=0;for(const k of m.values()){let p=k/n;h-=p*Math.log(p)}return h}
 function add(m,k){m.set(k,(m.get(k)||0)+1)}
 function cond(rows,x,y){let c=new Map(),d=new Map();for(const r of rows){let j=JSON.stringify(y(r));add(c,j);add(d,JSON.stringify([j,x(r)]))}return H(d,rows.length)-H(c,rows.length)}
 function pack(xs,b){let v=0,m=1;for(const x of xs){v+=x*m;m*=b}return v}
 // Compute two equivalent chain decompositions of directional KL.
 // All histograms are exact integer counts, logarithms use doubles.
 function ledger(rows,M,originalL,tag){
  if(!rows.length)return null;
  const K=rows[0].a.length,C=r=>[r.label,r.c],L=r=>r.label;
  const ha=cond(rows,r=>r.a,L),hz=cond(rows,r=>r.z,L);
  const hc=cond(rows,r=>r.c,L),hac=cond(rows,r=>r.a,C);
  const anchor=ha-hac,mi=hac-cond(rows,r=>r.a,r=>[C(r),r.f]);
  let dir=0,kl=0,preview=0,instant=0;
  for(let i=0;i<K;i++){
   const ap=r=>[C(r),r.a.slice(0,i)],past=r=>[C(r),r.a.slice(0,i),r.f.slice(0,i)];
   const h0=cond(rows,r=>r.a[i],ap),h1=cond(rows,r=>r.a[i],past),h2=cond(rows,r=>r.a[i],r=>[past(r),r.f[i]]);
   preview+=h0-h1;instant+=h1-h2;dir+=h0-h2;
   kl+=cond(rows,r=>r.f[i],past)-cond(rows,r=>r.f[i],r=>[C(r),r.a,r.f.slice(0,i)]);
  }
  A(Math.abs(dir-kl)<1e-8&&Math.abs(dir-preview-instant)<1e-8,"directed KL");
  A(dir>=-1e-8&&dir<=mi+1e-8&&anchor<=hc+1e-8&&ha-hz<=anchor+dir+1e-8,"directional entropy bound");
  counts.directionKL++;counts.entropyLedgers++;
  // Fixed strict-causal predictor: previous primary block (zero at first).
  // Retain exact error tape; decode using stated carry interface.
  let mistakes=0;
  const erows=[];
  for(const r of rows){
   const e=r.f.map((x,i)=>(x-(i?r.a[i-1]:0)+M)%M);mistakes+=e.filter(x=>x!==0).length;
   const aa=[],ff=[];let c=r.c[0];
   for(let i=0;i<K;i++){
    if(r.reverse===false)c=r.c[i];
    const f=((i?aa[i-1]:0)+e[i])%M;
    const a=((r.z[i]-f-c)%M+M)%M;
    A(a===r.a[i]&&f===r.f[i],"triangular error decoder");
    aa.push(a);ff.push(f);c=Math.floor((a+f+c)/M);counts.predictorDecodes++;
   }
   erows.push({...r,e});
  }
  const he=cond(erows,r=>r.e,L),eps=mistakes/(rows.length*K),h2=eps===0||eps===1?0:-eps*Math.log(eps)-(1-eps)*Math.log(1-eps);
  A(ha-hz<=hc+he+1e-8&&he<=K*(h2+eps*Math.log(M-1))+1e-8,"error entropy bound");
  return {tag,samples:rows.length,L:originalL,blockAlphabet:M,blocks:K,H_A:rnd(ha),H_Z:rnd(hz),H_carry:rnd(hc),anchor:rnd(anchor),mutualInfo:rnd(mi),direction:rnd(dir),preview:rnd(preview),instant:rnd(instant),directionKL:rnd(kl),predictorError:rnd(eps),errorEntropy:rnd(he)};
 }
 // Independently recover the blocks from the digit streams in either orientation.
 function orient(rows,b,L,k,reverse){
  A(L%k===0,"block division");let M=b**k,K=L/k;
  return rows.map(r=>{
   const order=Array.from({length:K},(_,i)=>reverse?i:K-1-i);
   const aa=order.map(i=>pack(r.a.slice(i*k,(i+1)*k),b)),ff=order.map(i=>pack(r.f.slice(i*k,(i+1)*k),b)),zz=order.map(i=>pack(r.z.slice(i*k,(i+1)*k),b));
   const cs=order.map(i=>r.c[i*k]),co=order.map(i=>r.c[(i+1)*k]);
   for(let i=0;i<K;i++){
    A(aa[i]+ff[i]+cs[i]===zz[i]+M*co[i],"block vertex");counts.blockReconstruct++;
    A(((zz[i]-ff[i]-cs[i])%M+M)%M===aa[i],"block inverse");counts.forwardDecodes++;
   }
   if(reverse){let c=cs[0];for(let i=0;i<K;i++){A(c===cs[i],"carry threading");c=Math.floor((aa[i]+ff[i]+c)/M);counts.reverseDecodes++}}
   return {a:aa,f:ff,z:zz,c:reverse?[cs[0]]:cs,label:r.label,reverse}
  })
 }
 const toys=[];
 for(const [b,L] of [[2,4],[3,3],[4,3],[16,2]]){
  for(const type of ["delay","lock","unit_mix"]){
   if(type==="unit_mix"&&b%3===0)continue;
   let rows=[];
   for(let u=0;u<b**L;u++){
    let x=u,a=[],f=[],z=[],c=[0];
    for(let i=0;i<L;i++){a.push(x%b);x=Math.floor(x/b)}
    for(let i=0;i<L;i++){let y=type==="delay"?(i?a[i-1]:0):type==="lock"?((-(a[i]+c[i]))%b+b)%b:(2*a[i])%b;let r=a[i]+y+c[i];f.push(y);z.push(r%b);c.push(Math.floor(r/b));counts.toyVertices++}
    rows.push({a,f,z,c,label:0});counts.toyWords++;
   }
   const rr=orient(rows,b,L,1,true),l=ledger(rr,b,L,`toy_${type}_b${b}`);
   if(type==="delay"){A(Math.abs(l.H_Z-L*Math.log(b))<1e-7&&Math.abs(l.direction)<1e-8&&Math.abs(l.mutualInfo-(L-1)*Math.log(b))<1e-7,"delay control")}
   if(type==="lock"){A(l.H_Z===0&&Math.abs(l.direction-L*Math.log(b))<1e-7,"lock control")}
   if(type==="unit_mix"){A(Math.abs(l.H_Z-L*Math.log(b))<1e-7,"unit mix control");if(b>=4)A(l.direction>0,"high direction with uniform output")}
   counts.negativeControls++;toys.push(l);
  }
 }
 // Forward-clock block predictor: delay by one block in the opposite order.
 // Carries computed in their natural low-to-high order, then exposed to decoder.
 {
  const b=4,L=4,k=2,M=b**k,rows=[];
  for(let x=0;x<M*M;x++){
   let a=[x%M,Math.floor(x/M)],f=[a[1],0],z=[],c=[0];
   for(let i=0;i<2;i++){let r=a[i]+f[i]+c[i];z.push(r%M);c.push(Math.floor(r/M))}
   const rr={a:a.slice().reverse(),f:f.slice().reverse(),z:z.slice().reverse(),c:[c[1],c[0]],label:0,reverse:false};
   rows.push(rr)
  }
  const l=ledger(rows,M,L,"toy_forward_block_delay");A(l.predictorError===0&&l.H_A-l.H_Z<=l.H_carry+1e-8,"forward delay");counts.negativeControls++;toys.push(l)
 }
 const Bs=[32,64,127,256,511,1024],Nmax=2*Bs.at(-1)+1;
 let a=0n,D=1n;const source=[{a,D}],lanes=[[1,60],[4,-30],[5,-15],[6,-15]];
 for(let n=1;n<=Nmax;n++){
  let d=1n;for(const [j] of lanes)d=lcm(d,BigInt(8*n-8+j));
  let num=0n;for(const [j,v] of lanes)num+=BigInt(v)*(d/BigInt(8*n-8+j));
  let g=gcd(num,d);num/=g;d/=g;A(d%2n===1n,"odd forcing");
  let next=lcm(D,d);a=16n*a*(next/D)+num*(next/d);D=next;source.push({a,D});counts.sourceSteps++
 }
 const shells=[];
 for(const B of Bs){
  const N=2*B+1,terminal=source[N],g=gcd(terminal.a,terminal.D),q=terminal.D/g,num=terminal.a/g;
  let Q=1n,tmp=q;for(const p of [3n,5n])while(tmp%p===0n){tmp/=p;Q*=p}
  const E=q/Q,K=16n**BigInt(N),S=16n**BigInt(B);
  A(Q>1n&&gcd(Q,E)===1n,"bank");
  const c=mod(num*inv(E,Q),Q),u=mod(num*inv(Q,E),E),v=mod(num*inv(q,K),K),z=(num-c*E-u*Q)/q,w=mod(v-u*inv(E,S),S);
  A(num===q*z+c*E+u*Q&&w===mod(z+c*inv(Q,S),S),"grouped vertex");counts.terminalSplits++;
  // Set z'=0 mod S, keep actual q,Q,c and full elapsed binary register v.
  const w0=mod(c*inv(Q,S),S),u0=mod(E*(v-w0),S);
  let u2=u0,j=0;
  while(u2<E&&gcd(u2,E)!==1n&&j<8192){u2+=S;j++}
  A(u2<E&&gcd(u2,E)===1n,"unit lock search");
  const ar=mod(c*E+u2*Q,q),a2=ar+q*mod(v-ar*inv(q,K),K),z2=(a2-c*E-u2*Q)/q;
  A(gcd(a2,q)===1n&&mod(a2-num,K)===0n&&mod(a2*inv(E,Q),Q)===c&&mod(z2,S)===0n,"exact lock");
  A(a2!==num,"distinct lock");counts.lockAliases++;
  function tape(w,z,isLock){
   let p=c,d=1n,fn=0n,carry=0,fw=w,zw=mod(z,S),a=[],f=[],zz=[],cs=[0];const ib=inv(16n,Q);
   for(let t=1;t<=B;t++){
    let pp=mod(p*ib,Q),aa=(16n*pp-p)/Q,ff=fw%16n,zd=zw%16n;
    A(aa>=0n&&aa<16n&&16n*pp-p===aa*Q,"primary digit");
    fn+=d*ff;d*=16n;const cc=pp*d+fn*Q>=Q*d?1:0;
    A(aa+ff+BigInt(carry)===zd+16n*BigInt(cc),"actual carry");
    A(mod(pp*d+fn*Q,Q*d)===mod((z*Q+c),Q*d),"actual grouped phase");
    if(isLock)A(zd===0n,"zero word");
    a.push(Number(aa));f.push(Number(ff));zz.push(Number(zd));cs.push(cc);p=pp;carry=cc;fw/=16n;zw/=16n;
    if(isLock)counts.lockVertices++;else counts.actualVertices++;
   }
   return {a,f,z:zz,c:cs}
  }
  const actual=tape(w,z,false),locked=tape(w0,z2,true),reports=[];
  for(const L of [2,4]){
   for(const tag of ["actual","locked"]){
    const x=tag==="actual"?actual:locked;
    const all=[],free=[];
    for(let t=L;t<=B;t++){
     const r={a:x.a.slice(t-L,t),f:x.f.slice(t-L,t),z:x.z.slice(t-L,t),c:x.c.slice(t-L,t+1),label:0};
     all.push(r);
     const n=N-t;if(source[n].D===source[n+L].D)free.push(r)
    }
    for(const [kind,rows] of [["all",all],["birthfree",free]]){
     if(!rows.length){reports.push({tag,L,kind,samples:0});continue}
     const reverse=ledger(orient(rows,16,L,1,true),16,L,`${tag}_${kind}_reverse`);
     const forward=ledger(orient(rows,16,L,2,false),256,L,`${tag}_${kind}_forward`);
     if(tag==="locked"){A(Math.abs(reverse.H_Z)<1e-9&&Math.abs(forward.H_Z)<1e-9,"locked entropy");A(Math.abs(reverse.direction-(reverse.H_A-reverse.anchor))<1e-7,"lock directional saturation")}
     reports.push({tag,L,kind,samples:rows.length,reverse,forward})
    }
   }
  }
  // Blind first-half/second-half one-step conditional mode predictions.
  // No sample's own outcome is used to predict it. These are finite diagnostics.
  function holdout(x,order,instant){
   const table=new Map(),cut=Math.floor(B/2);
   const key=t=>JSON.stringify([x.a.slice(t-order,t),x.f.slice(t-order,t),...(instant?[x.a[t],x.c[t]]:[])]);
   for(let t=order;t<cut;t++){let k=key(t);if(!table.has(k))table.set(k,Array(16).fill(0));table.get(k)[x.f[t]]++}
   let correct=0,unseen=0;
   for(let t=cut;t<B;t++){const h=table.get(key(t));if(!h)unseen++;const pred=h?h.indexOf(Math.max(...h)):0;if(pred===x.f[t])correct++}
   return {order,instant,train:cut-order,test:B-cut,unseen,correct}
  }
  shells.push({B,Q:Q.toString(),lockSearch:j,lockSeedDenominatorDividesQtotal:mod(a2-num,K)===0n,heldout:{actual:[holdout(actual,0,false),holdout(actual,1,false),holdout(actual,0,true)],locked:[holdout(locked,0,false),holdout(locked,1,false),holdout(locked,0,true)]},reports});
 }
 return {schema:1,counts,toys,shells,notes:"Exact BigInt source/CRT/vertex/decoder checks and exact integer empirical histogram counts; entropy/KL values and comparisons use double logarithms. Lock aliases preserve terminal denominator, retained 3/5 charges and full elapsed binary register, not literal seed or entire early history. Short empirical blocks exhibit sample saturation; no selected asymptotic estimate. Forward labels include all incoming block carries, explicitly paid; reverse labels retain only initial carry."}
}
console.log(JSON.stringify(directionisProbe(),null,2));
