// Exact finite wavefront, source-anchored halting relay, and same-lane descent rules.
function fellowshipProbe(){
 const ck=(p,m)=>{if(!p)throw Error(m)};
 const pow=(a,k)=>a**BigInt(k),mod=(x,m)=>(x%m+m)%m;
 const inv=(a,m)=>{let r=a,s=m,u=1n,v=0n;while(s){let k=r/s;[r,s]=[s,r-k*s];[u,v]=[v,u-k*v]}ck(r===1n,"inverse");return mod(u,m)};
 const A=n=>{let x=3n*n+1n,k=0;while(!(x&1n)){x>>=1n;k++}return [x,k]};
 // Finite wavefront union-find. Each component has either a single port or a closed cycle.
 const H=32767,par=[],size=[],ports=[],closed=[],next=[],find=x=>{while(par[x]!==x){par[x]=par[par[x]];x=par[x]}return x};
 let births=0,joins=0,cycles=0,edges=0,checks=0,rows=[];
 for(let n=1;n<=H;n+=2){
  let i=(n-1)/2,[y,k]=A(BigInt(n)),a=Number(y);next.push(a);par.push(i);size.push(1);ports.push(a>n?1:0);closed.push(n===1?1:0);
  let incoming=n%3===2?(2*n-1)/3:null;
  if(n===1|| (a>n&&incoming===null))births++;
  if(incoming!==null){
    ck(incoming<n&&next[(incoming-1)/2]===n,"earlier incoming");
    let v=find((incoming-1)/2);ck(ports[v]===1,"incoming old port");ports[v]--;
    par[v]=i;size[i]+=size[v];ports[i]+=ports[v];closed[i]+=closed[v];edges++;
  }
  if(a<n){
    let v=find((a-1)/2);
    if(v===i){closed[i]++;cycles++}
    else{if(incoming!==null)joins++;par[v]=i;size[i]+=size[v];ports[i]+=ports[v];closed[i]+=closed[v]}
    edges++;
  }
  let root=find(i);
  ck(ports[root]+closed[root]===1,"component port or cycle");checks++;
  if([31,127,511,2047,8191,32767].includes(n)){
   let p=0,c=0,count=0,rootCount=0,raw=0;
   for(let j=0;j<=i;j++){
    if(next[j]>n)raw++;
    if(find(j)===find(0))rootCount++;
    if(find(j)===j){ck(ports[j]+closed[j]===1,"all component invariant");p+=ports[j];c+=closed[j];count++}
   }
   let formula=0;for(let x=3;x<=n;x+=4)if(3*x+1>2*n)formula++;
   ck(p===raw&&p===formula&&count===p+c&&births-joins===count,"wavefront count");
   rows.push({H:n,births,joins,nontrivialCycleClosures:cycles,ports:p,components:count,rootCount});
  }
 }
 // Independent modular reconstruction at arbitrary word length on actual positive seeds.
 let relayChecks=0,haltChecks=0,aliases=0;
 for(let n=1n;n<=2047n;n+=2n){
   let m=n.toString(2).length,z=n,K=0,B=0n,G=1n,P=1n;
   for(let j=1;j<=m+5;j++){
     let [y,k]=A(z);B=3n*B+P;P*=pow(2n,k);G*=3n;K+=k;z=y;
     ck(P*z===G*n+B,"word source");
     let rho=mod(B*inv(P,G),G),odd=rho%2n?rho:rho+G;
     if(n+1n<=pow(2n,j+1)){
       ck(odd===z,"ternary height relay");
       ck((rho===1n)===(z===1n),"ternary halt gate");haltChecks++;
     }
     let n2=n+2n*P,y2=z+2n*G;
     ck(P*y2===G*n2+B&&mod(n2,2n*P)===mod(n,2n*P)&&mod(y2,G)===rho,"unanchored alias");
     aliases++;relayChecks++;
   }
 }
 // Actual long-growth wavefront height obstruction for odd multiples of three.
 let growthChecks=0;
 for(let a=1;a<=32;a++){
   let n=pow(2n,2*a)-1n,z=n;ck(n%3n===0n,"multiple3");
   for(let j=0;j<2*a-1;j++){let [y,k]=A(z);ck(k===1,"growth");z=y;growthChecks++}
   ck(z===2n*pow(3n,2*a-1)-1n,"height formula");
 }
 // Sieve on single target lane n=12j+3. Emit exact smaller same-lane certificates.
 const S=12;let prev=new Map(),wordCount=0,accepted=0,direct=0,sieveRows=[],fixture=null;
 for(let s=2;s<=S;s++){
   let G=pow(3n,s),base=pow(3n,s-2),period=Number(base*3n),Kmax=0;
   while(pow(2n,Kmax)<G/3n)Kmax++;
   const union=new Map();
   for(const [j,w] of prev)for(let t=0;t<3;t++)union.set(j+t*period/3,w);
   let newClasses=0;
   function dfs(depth,K,D,rev){
    if(depth===s){
     wordCount++;let P=pow(2n,K),rho=mod(D*inv(P,G),G);
     if(rho%9n!==5n)return;
     let j0=mod(((rho-5n)/9n)*inv(2n,base),base);
     // Lifts of j by base change candidate by 2^(K+1); pick target lane.
     for(let t=0;t<3;t++){
       let j=j0+BigInt(t)*base,n=12n*j+3n,y=18n*j+5n;
       let x=(P*y-D)/G;
       if(x<=0n||x>=n||x%12n!==3n)continue;
       ck(G*x===P*y-D&&2n**BigInt(K-1)<G/3n,"slope");
       let w=rev.slice().reverse();
       // Test base representative and two translation holdouts, using real accelerated steps.
       for(let t of [0n,1n,17n]){
        let N=n+12n*BigInt(period)*t,X=x+6n*P*t;
        ck(X<N&&X%12n===3n,"same lane descent");
        let z=X;
        for(let k of w){let [zz,kk]=A(z);ck(kk===k,"actual inverse word");z=zz;direct++}
        ck(z===A(N)[0],"common future");
       }
       accepted++;
       if(!union.has(Number(j))){union.set(Number(j),w);newClasses++}
       if(!fixture)fixture={n:String(n),x:String(x),j:String(j),word:w,period};
     }return;
    }
    for(let k=1;k<=Kmax-K-(s-depth-1);k++){
      if(depth===0&&(k<3||k%2===0||k%6===1))continue;
      dfs(depth+1,K+k,pow(2n,k)*D+pow(3n,depth),rev.concat(k));
    }
   }
   dfs(0,0,0n,[]);
   sieveRows.push({s,period,newClasses,covered:union.size});prev=union;
 }
 return {wavefrontChecks:checks,edges,rows,relayChecks,haltChecks,aliases,growthChecks,wordCount,accepted,direct,sieveRows,fixture,uncovered0:!prev.has(0),uncovered1:!prev.has(1)};
}
console.log(JSON.stringify(fellowshipProbe(),null,2));
