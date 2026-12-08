// Run: node tack_probe.js. Genuine fixed-clock source with compatible counterfactual offsets.
function tackProbe(){
 const ck=(x,m)=>{if(!x)throw Error(m)},abs=x=>x<0n?-x:x,mod=(x,m)=>((x%m)+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a}
 const lcm=(a,b)=>a/gcd(a,b)*b;
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);ck(b!==0n,"den");if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],cmp=(a,b)=>a[0]*b[1]<b[0]*a[1]?-1:a[0]*b[1]>b[0]*a[1]?1:0;
 const floor=([a,b])=>a>=0n?a/b:-((-a+b-1n)/b),frac=a=>sub(a,R(floor(a))),ceil=(a,b)=>(a+b-1n)/b;
 function inv(a,m){let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ck(r===1n,"unit");return mod(x,m)}
 const P=[4,0,0,-2,-1,-1,0,0].map(x=>R(x)),Q=[R(0),R(4),R(2),R(2),R(0),R(0),R(-1,2),R(0)];
 const force=(w,n)=>w.reduce((z,a,j)=>add(z,mul(a,R(1,8*(n-1)+j+1))),R(0));
 const odd=a=>{while(a%2n===0n)a/=2n;return a};
 let lp=1n,lq=1n,U=[R(0)],V=[R(0)],F=[R(0)],anchors=[];
 for(let n=1;n<=128;n++){
  F.push(force(P,n));U.push(add(mul(R(16),U.at(-1)),F[n]));V.push(add(mul(R(16),V.at(-1)),force(Q,n)));
  if(n<=3){
   for(let j=0;j<8;j++){const k=BigInt(8*(n-1)+j+1);if(P[j][0])lp=lcm(lp,odd(k));if(Q[j][0])lq=lcm(lq,odd(k))}
   const G=gcd(lp,lq),a=lp/G,b=lq/G,L=a*b*G,v=mul(R(L),sub(U[n],V[n]));
   ck(v[1]===1n,"CRT difference");const alpha=a===1n?R(0):R(mod(v[0]*inv(b,a),a),lp);
   ck(eq(alpha,mul(frac(mul(R(G),U[n])),R(1,G))),"independent genuine tack");anchors.push({n,G,alpha});
  }
 }
 let transitions=0,diameters=0,unique=0,mutation=0,groups=0;let firstMutation=null;
 const rows=[];
 for(const {n,G,alpha} of anchors)for(const kind of ["state","return"]){
   const d=16,order=kind==="state"?G:G/gcd(G,16n**16n-1n);
   const base=kind==="state"?alpha:mul(frac(mul(R(order),sub(U[n+d],U[n]))),R(1,order));
   const selected=kind==="state"?frac(U[n]):frac(sub(U[n+d],U[n]));
   ck(mul(R(order),sub(selected,base))[1]===1n,"selected in candidate lattice");
   let k=0;while(16n**BigInt(k)<order)k++;
   const horizon=k+1,cs=Array.from({length:horizon+1},()=>new Map());
   for(let j=0n;j<order;j++){
     let init=add(base,R(j,order)),x=init,key="",offset=R(0);
     for(let t=1;t<=horizon;t++){
       const r=kind==="state"?F[n+t]:sub(F[n+t+d],F[n+t]);
       const z=add(mul(R(16),x),r),c=floor(z),digit=floor(mul(R(16),x));
       x=frac(z);offset=add(mul(R(16),offset),sub(R(c),r));
       ck(eq(init,mul(add(x,offset),R(1,16n**BigInt(t)))),"exact inverse from observed carries");
       const lo=mul(offset,R(1,16n**BigInt(t))),hi=add(lo,R(1,16n**BigInt(t)));
       ck(cmp(init,lo)>=0&&cmp(init,hi)<0,"half-open causal interval");
       if(c!==digit){const wrong=add(lo,R(digit-c,16n**BigInt(t))),wrongHi=add(wrong,R(1,16n**BigInt(t)));
         ck(cmp(init,wrong)<0||cmp(init,wrongHi)>=0,"unpaid ordinary digit mutation");mutation++;if(!firstMutation)firstMutation={n,kind,j:String(j),t,carry:String(c),digit:String(digit)};}
       key+=`/${c}`;
       if(!cs[t].has(key))cs[t].set(key,{count:0,min:init,max:init});
       const w=cs[t].get(key);w.count++;if(cmp(init,w.min)<0)w.min=init;if(cmp(init,w.max)>0)w.max=init;
       transitions++;
     }
   }
   const profile=[];
   for(let t=1;t<=horizon;t++){
     let total=0,max=0,H=0;const b=16n**BigInt(t),countBound=ceil(order,b),cellBound=1n+(16n*(b-1n))/15n;
     ck(BigInt(cs[t].size)<=cellBound,"number of causal cells");
     for(const {count,min,max:mx} of cs[t].values()){
       ck(cmp(sub(mx,min),R(1,b))<0&&BigInt(count)<=countBound,"exact diameter and grid occupancy");
       total+=count;max=Math.max(max,count);const p=count/Number(order);H-=p*Math.log(p);diameters++;
     }
     ck(BigInt(total)===order,"all candidate states");groups+=cs[t].size;
     if(t>=k){ck(BigInt(cs[t].size)===order&&max===1,"complete tack recovery");unique++}
     profile.push({t,cells:cs[t].size,maxFiber:max,capacityBits:H/Math.LN2});
   }
   rows.push({n,kind,commonG:String(G),gridOrder:String(order),firstGuaranteedDepth:k,profile});
 }
 ck(mutation>0,"nontrivial carry control");
 return {transitions,diameters,unique,mutation,firstMutation,groups,rows};
}
console.log(JSON.stringify(tackProbe(),null,2));
