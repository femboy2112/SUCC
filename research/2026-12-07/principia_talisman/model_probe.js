// Run: node model_probe.js
function modelProbe(){
 const ok=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x;
 function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a}
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);ok(b!==0n,"den");if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),div=(a,b)=>R(a[0]*b[1],a[1]*b[0]),cmp=(a,b)=>a[0]*b[1]<b[0]*a[1]?-1:a[0]*b[1]>b[0]*a[1]?1:0,eq=(a,b)=>cmp(a,b)===0,fmt=a=>a.map(String).join("/"),sum=a=>a.reduce(add,R(0));
 let pairChecks=0,expectationChecks=0,pathChecks=0,stall=0,replication=0,lattice=0,exactFibers=0,aliasChecks=0,wordChecks=0;
 function deBruijn(b,m){const a=Array(b*m+1).fill(0),s=[];function db(t,p){if(t>m){if(m%p===0)s.push(...a.slice(1,p+1));return}a[t]=a[t-p];db(t+1,p);for(let j=a[t-p]+1;j<b;j++){a[t]=j;db(t+1,t)}}db(1,1);return s}
 function wordLaw(model,k,b=2){
   const z=Array(b**k).fill(0n);
   if(model.kind==="iid"){
     for(let j=0;j<z.length;j++){let t=j,w=1n;for(let r=0;r<k;r++){w*=BigInt(model.w[t%b]);t=Math.floor(t/b)}z[j]=w}
   }else{
     const s=model.word;for(let i=0;i<s.length;i++){let v=0;for(let j=0;j<k;j++)v=v*b+s[(i+j)%s.length];z[v]++}
   }
   return z;
 }
 const db=deBruijn(2,3);
 for(let k=1;k<=3;k++){const z=wordLaw({kind:"cyclic",word:db},k);ok(z.every(x=>x===BigInt(db.length/2**k)),"de Bruijn matches all designated words");wordChecks++}
 ok(wordLaw({kind:"cyclic",word:db},4).some(x=>x===0n),"next depth separates de Bruijn");wordChecks++;
 const models=[
   {name:"uniform",kind:"iid",w:[1,1],target:0,prior:3},
   {name:"uniform-hidden-copy",kind:"iid",w:[1,1],target:0,prior:2},
   {name:"bias-0",kind:"iid",w:[3,1],target:1,prior:1},
   {name:"bias-1",kind:"iid",w:[1,3],target:1,prior:1},
   {name:"lock",kind:"cyclic",word:[0],target:1,prior:1},
   {name:"alternating",kind:"cyclic",word:[0,1],target:1,prior:2},
   {name:"debruijn-3",kind:"cyclic",word:db,target:1,prior:4}
 ];
 const ports=[];
 for(let j=0;j<=3;j++){
   let q=2**j;
   const laws=models.map(m=>wordLaw(m,j+1));
   for(let v=0;v<q;v++){
     ports.push({j,v,answers:laws.map(z=>{const N=z.reduce((a,b)=>a+b,0n);return fmt(R(z[v]-z[q+v],2n*N))})});
   }
 }
 const all=models.map((_,i)=>i),D=C=>{let d=0n;for(let i=0;i<C.length;i++)for(let j=i+1;j<C.length;j++){const a=models[C[i]],b=models[C[j]];if(a.target!==b.target)d+=BigInt(a.prior*b.prior)}return d};
 function scores(C,P){return P.map(p=>{let s=0n;for(let i=0;i<C.length;i++)for(let j=i+1;j<C.length;j++){const a=C[i],b=C[j];if(models[a].target!==models[b].target&&p.answers[a]!==p.answers[b])s+=BigInt(models[a].prior*models[b].prior)}return s})}
 const paths=[];
 for(let trueID=0;trueID<models.length;trueID++){
   let C=all.slice(),steps=[];
   while(D(C)>0n){
     const s=scores(C,ports),d=D(C),S=s.reduce((a,b)=>a+b,0n),active=s.filter(v=>v>0n).length;ok(S>=d&&active>0,"local coverage");let E=R(0);
     for(let j=0;j<ports.length;j++)if(s[j]){
       const C2=C.filter(i=>ports[j].answers[i]===ports[j].answers[trueID]),d2=D(C2);
       ok(d-d2>=s[j],"realized split removes all split pairs");pairChecks++;
       E=add(E,mul(R(s[j],S),R(d2)));
     }
     ok(cmp(E,R(d*(BigInt(active)-1n),active))<=0,"expected defect contraction");expectationChecks++;
     let j=s.indexOf(s.reduce((a,b)=>a>b?a:b,0n)),C2=C.filter(i=>ports[j].answers[i]===ports[j].answers[trueID]);
     ok(C2.includes(trueID)&&D(C2)<d,"greedy faithful step");pathChecks++;
     steps.push({j:ports[j].j,v:ports[j].v,remaining:C2.map(i=>models[i].name),D:String(D(C2))});
     C=C2;
   }
   ok(C.every(i=>models[i].target===models[trueID].target),"target descent");
   paths.push({true:models[trueID].name,steps});
 }
 const C=[0,1,6],short=ports.filter(p=>p.j<=2);
 ok(D(C)>0n&&scores(C,short).every(v=>v===0n),"missing high-depth probe");stall++;
 ok(scores(C,[...short,...short,...short]).every(v=>v===0n),"duplicate probes cannot close gap");replication++;
 ok(D([0,1])===0n&&models[0].name!==models[1].name,"target descends without identity");aliasChecks++;
 // Uniform inverse completion on the SAME finite odd-denominator lattice.
 const grids=[];
 for(const L of [15,105,3465])for(const q of [1,2,16,64,256]){
   const b=16,A=Array(b*q).fill(0),seen=new Set;
   for(let x=0;x<L;x++){let y=b*x%L,a=Math.floor(b*x/L),v=Math.floor(q*y/L);A[a*q+v]++;ok(!seen.has(y),"raw future permutation");seen.add(y);ok((a*L+y)===b*x,"actual branch");exactFibers++}
   let d=0;for(let v=0;v<q;v++){let c=0;for(let a=0;a<b;a++)c+=A[a*q+v];let vals=[];for(let a=0;a<b;a++){vals.push(A[a*q+v]);d+=Math.abs(b*A[a*q+v]-c)}ok(Math.max(...vals)-Math.min(...vals)<=1,"coarse branch occupancies");lattice++}
   ok(d<=b*b*q,"uniform lattice TV bound");grids.push({L,q,TV:fmt(R(d,2*b*L))})
 }
 // Exact two-clock adaptive design with fixed tests and a held exploration floor.
 const lambda=[R(1,2),R(1,3),R(1,6)],g=[[R(1),R(-1,2),R(0)],[R(-1),R(1),R(1,2)]];
 const p0=[R(1,3),R(1,2),R(1,6)],conditional=[[R(1,2),R(1,4),R(1,4)],[R(1,6),R(2,3),R(1,6)],[R(1,4),R(1,4),R(1,2)]];
 const objective=sum(g.map(row=>sum(row.map((x,i)=>mul(x,lambda[i])))));
 let HT=R(0),naive=R(0),second=R(0),adapt=0;
 for(let i=0;i<3;i++){
   let z=R(0);
   for(let j=0;j<3;j++){
     const prob=mul(p0[i],conditional[i][j]),t=add(div(mul(lambda[i],g[0][i]),p0[i]),div(mul(lambda[j],g[1][j]),conditional[i][j]));
     HT=add(HT,mul(prob,t));naive=add(naive,mul(prob,add(g[0][i],g[1][j])));
     z=add(z,mul(conditional[i][j],div(mul(lambda[j],g[1][j]),conditional[i][j])));
     second=add(second,mul(prob,mul(sub(t,objective),sub(t,objective))));
     ok(cmp(p0[i],mul(R(1,3),lambda[i]))>=0&&cmp(conditional[i][j],mul(R(1,3),lambda[j]))>=0,"exploration floor");adapt++;
   }
   ok(eq(z,sum(g[1].map((x,j)=>mul(x,lambda[j])))),"history-conditioned unbiasedness");
 }
 ok(eq(HT,objective)&&!eq(naive,objective),"inverse propensity vs naive averaging");expectationChecks++;
 return{pairChecks,expectationChecks,pathChecks,stall,replication,lattice,exactFibers,aliasChecks,wordChecks,adaptivePaths:adapt,objective:fmt(objective),HT:fmt(HT),naive:fmt(naive),variance:fmt(second),paths,grids};
}
console.log(JSON.stringify(modelProbe(),null,2));
