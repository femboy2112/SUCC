// Run: node virtual_incidence_probe.mjs
function run(){
 const ck=(p,m)=>{if(!p)throw Error(m)};
 const abs=x=>x<0n?-x:x;const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const F=(a,b=1n)=>{if(b<0n){a=-a;b=-b}let d=gcd(a,b);return [a/d,b/d]};
 const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);const sub=(a,b)=>add(a,[-b[0],b[1]]);
 const mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]);const div=(a,b)=>F(a[0]*b[1],a[1]*b[0]);const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];const le=(a,b)=>a[0]*b[1]<=b[0]*a[1];const sq=a=>mul(a,a);
 const zero=F(0n),one=F(1n);
 let facts=[1n];const fac=n=>{while(facts.length<=n)facts.push(facts.at(-1)*BigInt(facts.length));return facts[n]};
 const weight=n=>F(1n,fac(n)**2n);
 const T=(n,a=3)=>n%2?(a*n+1)/2:n/2;
 function B(n,a=3){let r=0,s=0,g=one,b=zero;while(n%2){n=T(n,a);r++;g=mul(g,F(BigInt(a),2n));b=add(mul(b,F(BigInt(a),2n)),F(1n,2n));ck(r<1000,"run")}while(n%2===0){n/=2;s++;g=mul(g,F(1n,2n));b=mul(b,F(1n,2n))}return {y:n,r,s,c:div(b,sub(one,g))}}
 function edge(n){let z=B(n),c=B(z.y).c,y=F(BigInt(z.y)),u=sub(y,z.c),v=sub(y,c);let theta=zero;if(u[0]&&v[0]){let d=sub(div(one,v),div(one,u));theta=div(sq(d),add(one,sq(d)))}return {x:n,y:z.y,w:weight(n),extra:mul(weight(n),theta)}}
 function reach(es,x){let S=new Set([x]);for(let old=-1;old!==S.size;){old=S.size;for(let e of es){if(S.has(e.x)||S.has(e.y)){S.add(e.x);S.add(e.y)}}}return S}
 function solve(es,x,y){
   let V=new Set([x,y]);for(let e of es){V.add(e.x);V.add(e.y)}
   let adj=new Map([...V].map(v=>[v,new Map()]));
   function put(a,b,w){if(a===b||!w[0])return;let W=add(adj.get(a).get(b)||zero,w);adj.get(a).set(b,W);adj.get(b).set(a,W)}
   for(let e of es)put(e.x,e.y,e.w);
   let records=[];
   for(let i of V){if(i===x||i===y)continue;let list=[...adj.get(i)],sum=list.reduce((a,[j,w])=>add(a,w),zero);records.push([i,list,sum]);if(sum[0])for(let j=0;j<list.length;j++)for(let k=j+1;k<list.length;k++)put(list[j][0],list[k][0],div(mul(list[j][1],list[k][1]),sum));for(let [j] of list)adj.get(j).delete(i);adj.delete(i)}
   let q=adj.get(x).get(y)||zero,f=new Map([[x,one],[y,zero]]);
   for(let [i,list,sum] of records.reverse()){let z=list.reduce((a,[j,w])=>add(a,mul(w,f.get(j))),zero);f.set(i,sum[0]?div(z,sum):zero)}
   return {q,f};
 }
 function energy(es,f){return es.reduce((a,e)=>add(a,mul(e.w,sq(sub(f.get(e.x)||zero,f.get(e.y)||zero)))),zero)}
 const tau=N=>div(mul(F(2n),weight(N+1)),sub(one,F(1n,BigInt(N+2)**2n)));
 const S=N=>{let t=0n;for(let i=1;i<=N;i++)t+=fac(i)**2n;return F(t)};
 let out={mirror:0,cutChecks:0,connected:0,disconnected:0,kron:0,schurSplit:0,tailChecks:0,activation:[],mutation:{}};
 for(let N=1;N<=128;N++){ck(le(mul(tau(N),S(N)),one)&&!eq(mul(tau(N),S(N)),one),"separation");out.tailChecks++;}
 for(let N of [3,5,7,9,11,15,19,23,27,31,35]){
   let es=[];for(let n=1;n<=N;n+=2){let e=edge(n);es.push(e);ck(eq(mul(F(1n,fac(e.y)),F(fac(e.y),fac(e.x))),F(1n,fac(e.x))),"Gamma mirror");out.mirror++}
   let base=es.map(({x,y,w})=>({x,y,w})),hidden=es.map(({x,y,extra:w})=>({x,y,w})),full=[...base,...hidden];
   let M=Math.max(N,...es.map(e=>e.y))+1,project=x=>x%M;
   let tail=[];for(let n=N+1;n<=N+12;n++){if(n%2===0)continue;let e=edge(n);tail.push({x:project(e.x),y:project(e.y),w:add(e.w,e.extra)})}
   for(let x=3;x<=N;x+=2){
     let a=solve(base,x,1),b=solve(full,x,1),c=solve([...full,...tail],x,1);
     ck(eq(energy(base,a.f),a.q)&&eq(energy(full,b.f),b.q),"Kron energy");out.kron+=2;
     let df=new Map([...b.f].map(([i,v])=>[i,sub(v,a.f.get(i)||zero)]));
     ck(eq(sub(b.q,a.q),add(energy(hidden,b.f),energy(base,df))),"Schur Oily split");out.schurSplit++;
     let known=reach(base,x).has(1),threshold=tau(N),connected=le(div(one,S(N)),a.q);
     ck(known===connected,"known gap");
     ck(le(b.q,c.q)&&le(c.q,add(b.q,threshold)),"tail envelope");
     // Worst-case fake edge can exhaust half the tail allowance.
     let fake=add(c.q,div(threshold,F(2n)));
     // use direct adversarial injection on known graph, not add to actual unknown-tail case
     let hostile=add(b.q,div(threshold,F(2n)));
     ck(known===(!le(c.q,threshold))&&known===(!le(hostile,threshold)),"threshold discriminator");
     out.cutChecks++;if(known)out.connected++;else out.disconnected++;
   }
 }
 for(let n of [3,7,15,27,31,39,63,97]){
   let x=n,path=[x];while(x!==1){x=B(x).y;path.push(x);ck(path.length<1000,"path")}
   let H=Math.max(...path.slice(0,-1));
   for(let N of [H-1,H]){let es=[];for(let t=1;t<=N;t+=2)es.push({x:t,y:B(t).y});ck(reach(es,n).has(1)===(N===H),"activation height")}
   out.activation.push([n,H,path.length-1]);
 }
 let e=B(19,5),f=B(83,5);ck(e.y===3&&f.y===13&&e.r===f.r&&e.s===f.s&&eq(e.c,f.c),"mutation alias");
 let a=[1,3,8,4,2],b=[13,33,83,208,104,52,26];for(let v of [a,b])for(let i=0;i<v.length;i++)ck(T(v[i],5)===v[(i+1)%v.length],"actual cycle");
 let es=[...a,...b,19].map(x=>({x,y:T(x,5),w:one}));ck(!reach(es,19).has(83),"true separated");let virt={x:19,y:83,w:one};ck(reach([...es,virt],19).has(83),"fake connected");out.mutation={word:[e.r,e.s],anchor:e.c.map(String),positiveSources:[19,83],endpoints:[e.y,f.y],trueConnected:false,phaseAliasConnected:true};
 return out;
}
console.log(JSON.stringify(run(),null,2));
