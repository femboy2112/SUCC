"use strict";
function probe(){
 const M=256;let p3=1n,cap=[0];for(let m=1;m<=M;m++){p3*=3n;cap.push(p3.toString(2).length-1)}
 let exact=0;function ck(c,m){if(!c)throw Error(m);exact++}
 function binom(n,k){if(k<0||k>n)return 0n;k=Math.min(k,n-k);let a=1n;for(let j=1;j<=k;j++)a=a*BigInt(n-k+j)/BigInt(j);return a}
 let prev=[1n],un=[1n],weighted=[1n],ends=[1n],endW=[1n],rows=[],theta=Math.log2(3),E=theta*Math.log2(theta)-(theta-1)*Math.log2(theta-1),delta=theta-E;
 const logbig=a=>{let s=a.toString(2),n=s.length;return Math.log2(parseInt(s.slice(0,53),2))+Math.max(0,n-53)};
 for(let m=1;m<=M;m++){
  let c=Array(cap[m]+1).fill(0n),run=0n;for(let K=1;K<=cap[m];K++){run+=prev[K-1]||0n;c[K]=run}
  let a=c.reduce((s,x)=>s+x,0n),b=c.reduce((s,x,K)=>s+(x<<BigInt(cap[m]-K)),0n),e=binom(cap[m],m),ew=0n;
  for(let K=m;K<=cap[m];K++)ew+=binom(K-1,m-1)<<BigInt(cap[m]-K);
  un.push(a);weighted.push(b);ends.push(e);endW.push(ew);
  let x=0n,y=0n;for(let j=1;j<=m;j++){x+=ends[j]*un[m-j];y+=(endW[j]*weighted[m-j])<<BigInt(cap[m]-cap[j]-cap[m-j])}
  ck(x===BigInt(m)*a,"unweighted fluctuation recurrence");ck(y===BigInt(m)*b,"Haar fluctuation recurrence");ck(a*BigInt(m)>=binom(cap[m]-1,m-1),"rotation lower");ck(a<=e,"endpoint upper");ck(b*BigInt(m)>=binom(cap[m]-1,m-1),"weighted rotation lower");
  if([1,2,4,8,16,21,32,60,64,128,256].includes(m)){
   let slack=0,moment=0,t=.2;for(let K=m;K<=cap[m];K++)if(c[K]>0n){let p=2**(logbig(c[K])+cap[m]-K-logbig(b));slack+=p*(theta*m-K);moment+=p*2**(t*(theta*m-K))}
   rows.push({m,cap:cap[m],count:String(a),scaledHaarCount:String(b),denominatorPower:cap[m],logCountPerStep:logbig(a)/m,logSurvival:logbig(b)-cap[m],scaledCount:2**(logbig(a)-E*m)*m**1.5,scaledDensity:2**(logbig(b)-cap[m]+delta*m)*m**1.5,meanSlack:slack,momentExponent:t,exponentialSlackMoment:moment})
  }
  prev=c
 }
 ck(un[21]===39993895n,"repo D21");ck(un[60]===4327322846731848749589802n,"repo D60");
 function oddStep(n){let y=3n*n+1n,k=0;while((y&1n)===0n){y>>=1n;k++}return [y,k]}
 let residueChecks=[];for(let m=1;m<=10;m++){let Q=1n<<BigInt(cap[m]+1),count=0n,physical=0n;for(let x=1n;x<Q;x+=2n){let n=x,K=0,ok=true,surv=x>1n,g=1n;for(let j=1;j<=m;j++){let z=oddStep(n);n=z[0];K+=z[1];g*=3n;if((1n<<BigInt(K))>g)ok=false;if(n<x)surv=false;if(!ok&&!surv)break}if(ok)count++;if(surv)physical++}
 ck(count===weighted[m],"integer residue Haar count");residueChecks.push({m,Q:String(Q),deficient:String(count),actualSurvivors:String(physical)})
 }
 function inv(a,m){let r=m,s=a%m,x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}return (x%m+m)%m}
 const Xs=[127n,1023n,8191n],counts=[];
 for(let m=1;m<=8;m++){let limit=0;while(3n**BigInt(m)*(1n<<BigInt(limit+1))<=10n**BigInt(m))limit++;let formula=Xs.map(()=>0n),def=Xs.map(()=>0n),words=0;
 function visit(j,K,C,G,capX){if(j===m){words++;let Q=1n<<BigInt(K+1),h=((inv(G,Q)*((1n<<BigInt(K))-C))%Q+Q)%Q;ck(h>0n&&(h&1n)===1n,"canonical source");let n=h;for(let t=0;t<m;t++)n=oddStep(n)[0];ck((n<<BigInt(K))===G*h+C,"carry realizer");for(let i=0;i<Xs.length;i++){let hi=capX===null||Xs[i]<capX?Xs[i]:capX;let r=h===1n?h+Q:h;let f=hi>=r?(hi-r)/Q+1n:0n;formula[i]+=f;if(capX===null)def[i]+=f}return}
  for(let a=1;K+a<=limit-(m-j-1);a++){let Kn=K+a,Cn=3n*C+(1n<<BigInt(K)),Gn=3n*G,Q=(1n<<BigInt(Kn))-Gn,newcap=capX;if(Q>0n){let v=Cn/Q;if(newcap===null||v<newcap)newcap=v}if(newcap!==null&&newcap<3n)continue;visit(j+1,Kn,Cn,Gn,newcap)}}
 visit(0,0,0n,1n,null);
 for(let i=0;i<Xs.length;i++){let surv=0n,d=0n;for(let x=3n;x<=Xs[i];x+=2n){let n=x,K=0,G=1n,good=true,df=true;for(let j=1;j<=m;j++){let q=oddStep(n);n=q[0];K+=q[1];G*=3n;if(n<x)good=false;if((1n<<BigInt(K))>G)df=false}if(good)surv++;if(df)d++}ck(surv===formula[i]&&d===def[i],"finite cap count versus direct");counts.push({m,X:String(Xs[i]),survivors:String(surv),deficient:String(d),capped:String(surv-d),enumeratedWords:words})}
 }
 let shadow=[];for(let m=1;m<=64;m++){let x=(1n<<BigInt(m+1))-1n,n=x;for(let j=1;j<=m;j++){let q=oddStep(n);ck(q[1]===1&&q[0]===3n**BigInt(j)*(1n<<BigInt(m+1-j))-1n,"moving all-one shadow");n=q[0]}if([1,4,16,64].includes(m))shadow.push({m,seed:String(x),terminal:String(n)})}
 const alpha=Math.log2(10/3),ent=a=>a*Math.log2(a)-(a-1)*Math.log2(a-1),delta3=alpha-ent(alpha);
 return{exactAssertions:exact,theta,E,delta,deltaFraction:delta/theta,alpha3:alpha,delta3,rows,residueChecks,counts,shadow,scope:"Exact BigInt finite checks; decimal constants, entropy moments and log-scaled values display/recon only; no asymptotic integer survivor bound."}
}
console.log(JSON.stringify(probe(),null,2));
