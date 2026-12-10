"use strict";
function run(){
 const counts={},rows=[],controls={};function ok(k,v){if(!v)throw Error("FAIL "+k);counts[k]=(counts[k]||0)+1}
 const abs=x=>x<0n?-x:x,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a},mod=(a,b)=>(a%b+b)%b;
 const Q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(!d)throw Error("zero denom");if(d<0n){n=-n;d=-d}const g=gcd(n,d);return [n/g,d/g]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),sub=(a,b)=>add(a,Q(-b[0],b[1])),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],le=(a,b)=>a[0]*b[1]<=b[0]*a[1],sum=a=>a.reduce(add,Q(0));
 const report=a=>({exact:a.map(String).join("/"),decimal:Number(a[0]*1000000000000n/a[1])/1e12});
 function inv(a,m){if(m===1n)return 0n;let x=mod(a,m),y=m,u=1n,v=0n;while(y){let k=x/y;[x,y]=[y,x-k*y];[u,v]=[v,u-k*v]}if(x!==1n)throw Error("nonunit");return mod(u,m)}
 const b2=(a,D)=>{a=mod(a,D);return 6n*a*a-6n*D*a+D*D};
 function green(xs,D){const n=BigInt(xs.length);let a=xs.map(x=>mod(x,D)).sort((x,y)=>x<y?-1:x>y?1:0),s=0n,s2=0n,d1=0n,d2=0n;
  for(let i=0;i<a.length;i++){let k=BigInt(i),x=a[i];d1+=k*x-s;d2+=k*x*x-2n*x*s+s2;s+=x;s2+=x*x}
  return Q(n*n*D*D+12n*d2-12n*D*d1,6n*n*n*D*D)}
 function direct(xs,D){let n=BigInt(xs.length),v=0n;for(let a of xs)for(let b of xs)v+=b2(a-b,D);return Q(v,6n*n*n*D*D)}
 function detail(xs,D,b){let a=green(xs,D),c=green(xs.map(x=>mod(b*x,D)),D);return {root:a,next:c,defect:sub(a,mul(Q(1,b*b),c))}}
 for(let b of [2n,3n,4n,5n,16n])for(let D of [1n,7n,12n,17n])for(let s=0;s<4;s++){
   let xs=Array.from({length:1+s},(_,j)=>mod(BigInt(s*s+j*j+3*j*s),D));let n=BigInt(xs.length),a=detail(xs,D,b);ok("sorted_green_vs_double_sum",eq(a.root,direct(xs,D)));
   let lifted=[];for(let x of xs)for(let j=0n;j<b;j++)lifted.push(mod(b*x+j*D,b*D));
   ok("symmetrization_energy",eq(green(lifted,b*D),mul(Q(1,b*b),a.next)));
   let nodes=xs.map(x=>[b*x,b]).concat(lifted.map(x=>[x,-1n])),num=0n;for(let [x,u] of nodes)for(let [y,v] of nodes)num+=u*v*b2(x-y,b*D);
   ok("defect_vs_explicit_signed_measure",eq(Q(num,6n*(n*b)**2n*(b*D)**2n),a.defect)&&a.defect[0]>=0n);
   let inverse=[];for(let x of xs)for(let j=0n;j<b;j++)inverse.push(x+j*D);
   ok("inverse_lift_contraction",eq(green(inverse,b*D),mul(Q(1,b*b),a.root)));
 }
 function branchDefect(words,b,L){let m=b**BigInt(L),table=new Map();for(let x of words){let j=x/m,v=x%m,k=String(v);if(!table.has(k))table.set(k,Array(Number(b)).fill(0n));table.get(k)[Number(j)]++}
  let val=Q(0);for(let a of table.values()){let n=a.reduce((s,x)=>s+x,0n),sq=a.reduce((s,x)=>s+x*x,0n);val=add(val,Q(sq,n))}
  return {chi:sub(mul(Q(b,words.length),val),Q(1)),cells:table.size}
 }
 for(let b of [2n,3n,4n,16n])for(let L of [0,1,2]){
   let n=b**BigInt(L+1);let full=Array.from({length:Number(n)},(_,i)=>BigInt(i));ok("uniform_branch_balance",eq(branchDefect(full,b,L).chi,Q(0)));ok("fixed_lock_max_branch_defect",eq(branchDefect(Array(50).fill(0n),b,L).chi,Q(b-1n)));
   if(b>2n){let a=full.filter(x=>x/(b**BigInt(L))<b-1n);ok("biased_branch_exact",eq(branchDefect(a,b,L).chi,Q(1,b-1n)))}
 }
 const g=n=>{let a=8n*BigInt(n);return sum([Q(60,a-7n),Q(-30,a-4n),Q(-15,a-3n),Q(-15,a-2n)])};
 const pos=n=>{let a=8n*BigInt(n);return sum([Q(90,(a-7n)*(a-4n)),Q(60,(a-7n)*(a-3n)),Q(75,(a-7n)*(a-2n))])};
 let R=[Q(0)];for(let n=1;n<=513;n++){let r=g(n);ok("literal_positive_source",eq(r,pos(n))&&r[0]>0n);R.push(add(mul(Q(16),R.at(-1)),r))}
 const tau=n=>Q(15,BigInt(8*n+1)*BigInt(8*n+2));
 for(let B of [8,16,32,64,128,256]){
   let N=2*B+1,[A,q]=R[N],E=q,Qp=1n;for(let p of [3n,5n])while(E%p===0n){E/=p;Qp*=p}
   let c=mod(A*inv(E,Qp),Qp),u=mod(A*inv(Qp,E),E),z=(A-c*E-u*Qp)/q,W=16n**BigInt(B),D=Qp*W;ok("native_crt",A===z*q+c*E+u*Qp);
   let selected=[],lock=[];for(let t=1;t<=B;t++){let bt=16n**BigInt(t),factor=W/bt,a=mod((z*Qp+c)*factor,D),l=mod(c*factor,D);selected.push(a);lock.push(l);
     if(t>1){ok("selected_radix_shift",mod(16n*a,D)===selected[t-2]);ok("lock_radix_shift",mod(16n*l,D)===lock[t-2]);}
   }
   let pair=[];for(let [label,xs] of [["selected",selected],["deleted",lock]]){
    let a=detail(xs,D,16n);ok("native_detail_nonnegative",a.defect[0]>=0n);ok("native_detail_le_root",le(a.defect,a.root));if(B<=32){ok("native_sorted_root",eq(a.root,direct(xs,D)));ok("native_sorted_next",eq(a.next,direct(xs.map(x=>16n*x),D)))}
    let target=mul(Q(255,256),a.root),diff=sub(a.defect,target);ok("orbit_endpoint_green_bound",le(Q(abs(diff[0]),diff[1]),Q(2,3n*256n*BigInt(B))));
    let hist=[];for(let L of [0,1,2]){let m=16n**BigInt(L+1),words=xs.map(x=>x*m/D),v=branchDefect(words,16n,L);ok("branch_chi_bounds",v.chi[0]>=0n&&le(v.chi,Q(15)));hist.push({suffix:L,chi:report(v.chi),occupied:v.cells})}
    if(label==="deleted")ok("lock_root_near_max",le(sub(Q(1,6),Q(2,15n*BigInt(B))),a.root));
    pair.push({label,root:report(a.root),reverse_branch_green:report(a.defect),successor_root:report(a.next),hist})
   }
   let e=mul(Q(4,15n*BigInt(B)),mul(add(Q(u,E),tau(N)),Q(W-1n,W)));ok("native_transport_bound",le(e,mul(Q(4,15n*BigInt(B)),add(Q(1),tau(N)))));
   // Full terminal rational, without dropping the odd complementary u/E fraction.
   let DF=q*W,full=Array.from({length:B},(_,j)=>mod(A*(W/(16n**BigInt(j+1))),DF));
   let fullDetail=detail(full,DF,16n);
   if(B<=16)ok("full_terminal_pair_oracle",eq(fullDetail.root,direct(full,DF)));
   ok("full_terminal_detail_nonnegative",fullDetail.defect[0]>=0n);
   let chartError=mul(Q(4,15n*BigInt(B)),mul(Q(u,E),Q(W-1n,W))),delta=sub(fullDetail.defect,detail(selected,D,16n).defect);
   ok("full_vs_crt_paid_error",le(Q(abs(delta[0]),delta[1]),chartError));
   let fullErr=mul(Q(4,15n*BigInt(B)),mul(tau(N),Q(W-1n,W)));
   let low=sub(fullDetail.defect,fullErr),high=add(fullDetail.defect,fullErr);if(low[0]<0n)low=Q(0);
   ok("certified_completed_detail_below_lock",le(high,detail(lock,D,16n).defect));
   rows.push({B,N,Q:String(Qp),conductor_bits:D.toString(2).length,paid_completed_detail_error:report(e),pair,full_terminal:{conductor_bits:DF.toString(2).length,root:report(fullDetail.root),reverse_branch_green:report(fullDetail.defect),paid_completed_error:report(fullErr),completed_interval:[report(low),report(high)]}})
 }
 for(let B of [8,16,32,64,128,256]){
  let D=15n*16n**BigInt(B),xs=Array.from({length:B},(_,j)=>16n**BigInt(B-j-1));let a=detail(xs,D,16n);
  for(let j=1;j<B;j++)ok("cofinal_lock_exact_transition",16n*xs[j]===xs[j-1]);
  ok("cofinal_lock_green_lower",le(sub(Q(1,6),Q(2,225n*BigInt(B))),a.root));ok("cofinal_lock_trace_high_depth",xs.every(x=>D/gcd(D,x)%4n===0n));
 }
 let prefix=[0n];for(let n=1;n<=256;n++)prefix.push(prefix.at(-1)+(n%13<7?1n:-1n));
 for(let n=1;n<=128;n++)for(let m=n;m<=Math.min(256,n+17);m++){let a=sub(Q(prefix[n],n),Q(prefix[m],m));ok("prefix_mean_log_continuity",le(Q(abs(a[0]),a[1]),Q(2n*BigInt(m-n),m)))}
 return {scope:"Exact rational Green, branch symmetry, native terminal chart and cofinal reverse lock; no asymptotic source proof, no physical model validation",counts,rows,controls};
}
console.log(JSON.stringify(run(),null,2));
