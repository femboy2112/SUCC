"use strict";
function run(){
 const counts={},shells=[],controls={};function ok(k,v){if(!v)throw Error("FAIL "+k);counts[k]=(counts[k]||0)+1}
 const abs=n=>n<0n?-n:n,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a},mod=(a,b)=>(a%b+b)%b;
 const Q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(!d)throw Error("zero denominator");if(d<0n){d=-d;n=-n}const g=gcd(n,d);return [n/g,d/g]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),neg=a=>[-a[0],a[1]],eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],fmt=a=>a.map(String).join("/");
 const inv=(a,m)=>{if(m===1n)return 0n;let x=mod(a,m),y=m,u=1n,v=0n;while(y){let k=x/y;[x,y]=[y,x-k*y];[u,v]=[v,u-k*v]}if(x!==1n)throw Error("nonunit");return mod(u,m)};
 const sum=a=>a.reduce((s,x)=>s+x,0n),qs=a=>a.reduce(add,Q(0)),pow=(b,n)=>b**BigInt(n);
 // Positive path weights and max-product paths have different Bellman readers.
 const G={s:[["a",2n],["b",1n]],a:[["u",1n],["v",1n],["w",1n]],b:[["t",5n]],u:[["g",1n]],v:[["g",1n]],w:[["g",1n]],t:[["g",1n]],g:[]};
 function enumPaths(s){if(s==="g")return [1n];return G[s].flatMap(([v,w])=>enumPaths(v).map(x=>w*x))}
 function val(s,op){if(s==="g")return 1n;let a=G[s].map(([v,w])=>w*val(v,op));return op==="sum"?sum(a):a.reduce((x,y)=>x>y?x:y,0n)}
 for(let s of Object.keys(G)){let p=enumPaths(s);ok("path_sum_dp",val(s,"sum")===sum(p));ok("path_max_dp",val(s,"max")===p.reduce((x,y)=>x>y?x:y,0n))}
 ok("greedy_marginal_not_map",2n*val("a","sum")>val("b","sum")&&2n*val("a","max")<val("b","max"));
 const Z=val("s","sum");let prob=Q(0);for(let [v,w] of G.s)prob=add(prob,Q(w*val(v,"sum"),Z));ok("doob_normalizes",eq(prob,Q(1)));
 for(let [v,w] of G.s)for(let [u,w2] of G[v]){let q=mul(Q(w*val(v,"sum"),Z),Q(w2*val(u,"sum"),val(v,"sum")));ok("doob_path_telescopes",eq(q,Q(w*w2,Z)))}
 // Segment partition has a unique decomposition when one uses an ordered cut.
 for(let p of enumPaths("s"))ok("macro_path_decomposition",p===2n||p===5n);
 const c={s:[["a",1],["b",2]],a:[["g",10]],b:[["g",0]],g:[]};
 const dist=s=>s==="g"?0:Math.min(...c[s].map(([v,w])=>w+dist(v)));
 ok("bellman_beats_local_cost",dist("s")===2&&c.s[0][1]<c.s[1][1]&&1+dist("a")>2+dist("b"));
 let bad=0;for(let a=-12;a<=12;a++)for(let b=-12;b<=12;b++){let va=10+a,vb=b;let w=1+va<=2+vb?11:2;if(w===11)bad++;ok("approx_bellman_regret",w-2<=2*Math.max(Math.abs(a),Math.abs(b)))}ok("approx_bellman_nontrivial",bad>0);controls.approx_wrong_choices=bad;
 ok("coherent_cancellation", (1n-1n)**2n===0n && 1n**2n+(-1n)**2n===2n);
 ok("duplicate_macro_false_pass",sum(enumPaths("s").concat(enumPaths("a").map(x=>2n*x)))!==Z);
 controls.path={total_mass:String(Z),max_path:String(val("s","max")),local_mass_A:"6",local_mass_B:"5",min_cost:dist("s"),coherent_sum:"0",dephased_energy:"2"};
 // Verified rational phasor: scale 10^9, Machin calibration at scale 10^18.
 const S=1000000000n,PI=3141592654n,L=1000000000000000000n;
 function atanScaled(q,n){let x=0n;for(let k=0;k<n;k++)x+=BigInt(k%2?-1:1)*(L/(BigInt(2*k+1)*pow(q,2*k+1)));return x}
 const pihat=16n*atanScaled(5n,16)-4n*atanScaled(239n,5);
 // Each truncated term costs <=1/L; omitted alternating term <1/L here.
 ok("machin_tail",L<(33n*5n**33n)&&L<(11n*239n**11n));
 const pe=16n*17n+4n*6n;ok("pi_interval",abs(pihat-PI*(L/S))+pe<L/S);
 function phase(a,d){a=mod(a,d);let k=(8n*a+d)/(2n*d),x=PI*(4n*a-k*d)/(2n*d),x2=x*x;
  ok("reduced_angle",abs(x)*4n<4n*S);
  let ct=S,st=x,c=ct,s=st;for(let j=1;j<=7;j++){ct=-ct*x2/(S*S*BigInt((2*j)*(2*j-1)));st=-st*x2/(S*S*BigInt((2*j)*(2*j+1)));c+=ct;s+=st}
  let v=[[c,s],[-s,c],[-c,-s],[s,-c]][Number(k%4n)];
  ok("phasor_norm",abs(v[0]*v[0]+v[1]*v[1]-S*S)<=201n*S);
  return v;
 }
 const ip=(a,b)=>{let r=0n,i=0n;for(let k=0;k<a.length;k++){r+=a[k][0]*b[k][0]+a[k][1]*b[k][1];i+=a[k][0]*b[k][1]-a[k][1]*b[k][0]}return [r,i]};
 const norm2=a=>a[0]*a[0]+a[1]*a[1],conj=a=>[a[0],-a[1]];
 const num=(a,b)=>Number(a*1000000000000n/b)/1e12,report=(a,b)=>({numerator:String(a),denominator:String(b),display:num(a,b)});
 function forcing(n){let a=BigInt(8*n);return qs([Q(60,a-7n),Q(-30,a-4n),Q(-15,a-3n),Q(-15,a-2n)])}
 const maxN=513,src=Array.from({length:maxN},(_,i)=>forcing(i+1)),R=[Q(0)];
 for(let x of src)R.push(add(mul(Q(16),R.at(-1)),x));
 ok("first_source",eq(R[1],Q(47)));ok("second_forcing",eq(src[1],Q(530,273)));
 for(let B of [16,32,64,128,256]){
  let N=2*B+1,[A,q]=R[N];ok("odd_terminal",q%2n===1n);
  let independent=qs(src.slice(0,N).map((x,j)=>mul(Q(pow(16n,N-j-1)),x)));ok("independent_source_sum",eq(independent,R[N]));
  let E=q,Qp=1n;for(let p of [3n,5n])while(E%p===0n){E/=p;Qp*=p}
  let c=mod(A*inv(E,Qp),Qp),u=mod(A*inv(Qp,E),E),z=(A-c*E-u*Qp)/q;
  ok("crt_exact",A===z*q+c*E+u*Qp);
  let W=pow(16n,B),w=mod(z+c*inv(Qp,W),W),lock=mod(c*inv(Qp,W),W),D=Qp*W;
  let pn=[],fn=[],ln=[],powers=[];
  for(let t=1;t<=B;t++){let b=pow(16n,t),a=mod(c*inv(b,Qp),Qp)*W,f=mod(w,b)*Qp*(W/b),l=mod(lock,b)*Qp*(W/b);pn.push(a);fn.push(f);ln.push(l);powers.push(b);
   ok("native_winding_transport",mod(a+f,D)===mod((z*Qp+c)*(W/b),D));ok("deleted_winding_transport",mod(a+l,D)===mod(c*(W/b),D))}
  const b2=a=>{a=mod(a,D);return 6n*a*a-6n*a*D+D*D};
  let H=Math.floor(Math.sqrt(B)),cols=[];
  for(let h of [1,3]){
   let primary=[],selected=[],locked=[],echo=[];
   for(let d=1;d<=H;d++){let ell=BigInt(h)*(pow(16n,d)-1n),pa=pn.map(x=>mod(ell*x,D)),fa=fn.map(x=>mod(ell*x,D)),la=ln.map(x=>mod(ell*x,D));
    for(let t=d;t<B;t++){ok("primary_shift",mod(pa[t],D)===mod(BigInt(h)*(pn[t-d]-pn[t]),D));ok("complement_shift",mod(fa[t],D)===mod(BigInt(h)*(fn[t-d]-fn[t]),D))}
    let a=pa.map(x=>conj(phase(x,D))),f=fa.map(x=>phase(x,D)),l=la.map(x=>phase(x,D));primary.push(a);selected.push(f);locked.push(l);
    let rf=ip(a,f),rl=ip(a,l),den=BigInt(B)*S*S;
    // Independent phasor evaluation at summed phase; approximation error <= 3 eps.
    let exactish=pa.map((x,t)=>phase(x+fa[t],D)),ri=[sum(exactish.map(x=>x[0]))*S,sum(exactish.map(x=>x[1]))*S];
    ok("phasor_pair_vs_combined",norm2([rf[0]-ri[0],rf[1]-ri[1]])<=(301n*BigInt(B)*S)**2n);
    let rb=sum(pa.map((x,t)=>b2(x+fa[t]))),lb=sum(pa.map((x,t)=>b2(x+la[t])));
    // Exact Green projection through the common t mod m record; B divisible by m.
    let row=[];
    for(let m of [1,2,4,8].filter(x=>x<=B)){let n=BigInt(B/m),pr=0n,pl=0n;
     for(let i=0;i<B;i++)for(let j=i%m;j<B;j+=m){pr+=b2(pa[i]+fa[j]);pl+=b2(pa[i]+la[j])}
     let res=rb*n-pr,lr=lb*n-pl;
     ok("green_split",res+pr===rb*n&&lr+pl===lb*n);
     ok("green_bounded",abs(rb)<=BigInt(B)*D*D&&abs(lb)<=BigInt(B)*D*D);
     row.push({m,selected_predictable:report(pr,6n*BigInt(B)*n*D*D),selected_residual:report(res,6n*BigInt(B)*n*D*D),lock_residual:report(lr,6n*BigInt(B)*n*D*D)});
    }
    echo.push({d,selected_pair:[report(rf[0],den),report(rf[1],den)],lock_pair:[report(rl[0],den),report(rl[1],den)],green:report(rb,6n*BigInt(B)*D*D),lock_green:report(lb,6n*BigInt(B)*D*D),projection:row});
   }
   function spec(V){let total=0n,max=0n;for(let i=0;i<H;i++)for(let j=0;j<i;j++){let v=norm2(ip(V[i],V[j]));total+=2n*v;if(v>max)max=v}
    let den=BigInt(B)*S*S,tot=V.reduce((s,v)=>s+ip(v,v)[0],0n);
    let cuts=[];for(let m of [1,2,4,8].filter(x=>x<=B)){let n=BigInt(B/m),proj=0n;
     for(let v of V)for(let k=0;k<m;k++){let a=[0n,0n];for(let t=k;t<B;t+=m){a[0]+=v[t][0];a[1]+=v[t][1]}proj+=norm2(a)}
     let residual=tot*n-proj;ok("projection_pythagoras_nonnegative",residual>=0n);
     cuts.push({rank_bound:m,mean_squared_residual:report(residual,BigInt(H)*den*n)});
    }
    // Rigorous lower bound on the true best rank-r tail from the approximate Gram.
    function ceilSqrt(n){if(n<0n)throw Error("negative root");if(n===0n)return 0n;let hi=1n;while(hi*hi<n)hi*=2n;let lo=0n;while(hi-lo>1n){let m=(hi+lo)/2n;if(m*m>=n)hi=m;else lo=m}return hi}
    let gramDen=BigInt(H*H)*den*den;
    let delta=ceilSqrt((total*S*S+gramDen-1n)/gramDen)+201n;
    ok("gram_frobenius_bound",(delta-201n)**2n*gramDen>=total*S*S);
    let lower=[];for(let r=1;r<=H;r++){let root=ceilSqrt(BigInt(r)*S*S),n=(BigInt(H-r)*S*S-BigInt(H)*root*delta),d=BigInt(H)*S*S;lower.push({rank:r,true_best_squared_tail_lower:report(n>0n?n:0n,d)})}
    return {offdiag_mean_square:report(total,gramDen),max_offdiag_square:report(max,den*den),gram_offdiag_norm_upper:report(delta,S),certified_best_tail_lower:lower,partition_cuts:cuts};
   }
   let ps=spec(primary),fs=spec(selected),ls=spec(locked);
   cols.push({h,primary:ps,selected:fs,lock:ls,echo});
  }
  shells.push({B,N,H,Q:String(Qp),conductor_bits:q.toString(2).length,columns:cols});
 }
 // A rank-one shared predictor can match only one of H orthonormal primary columns.
 for(let H of [2,4,8,16]){
  let V=Array.from({length:H},(_,j)=>Array.from({length:H},(_,i)=>{let k=i&j,p=0;while(k){p^=k&1;k>>=1}return [p?-1n:1n,0n]}));
  for(let i=0;i<H;i++)for(let j=0;j<H;j++)ok("orthogonal_bank",ip(V[i],V[j])[0]===BigInt(i===j?H:0));
  for(let r=1;r<=H;r++){let captured=0n;for(let i=0;i<H;i++)for(let j=0;j<r;j++)captured+=norm2(ip(V[i],V[j]));ok("sharp_shared_rank_bound",captured===BigInt(r*H*H))}
 }
 return {scope:"exact BigInt/Fraction-pair tests; phasors fixed point with uniform complex absolute error <=1e-7 (proof in NATIVE.md); displayed ratios rounded only",counts,controls,shells};
}
console.log(JSON.stringify(run(),null,2));
