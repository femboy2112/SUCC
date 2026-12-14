// Exact guarded spiral transport, finite quotients, signed anchors and link composition.
function spiralYonedaProbe(){
 const ck=(v,m)=>{if(!v)throw Error(m)};
 const abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const mod=(a,m)=>(a%m+m)%m;
 const T=x=>x%2n===0n?x/2n:(3n*x+1n)/2n;
 let words=0,historyChecks=0,transportChecks=0,quotientChecks=0,phaseChecks=0,anchorChecks=0,repeatChecks=0,firstCrossing=0,descentChecks=0,bellChecks=0,wrongPhase=0;
 for(let m=1;m<=10;m++)for(let v=0n;v<2n**BigInt(m);v++){
  let X=2n**BigInt(m),Y=1n,B=0n,P=1n,a=[v],scales=[X],w=[];
  for(let j=0;j<m;j++){
   let e=Number(a[j]%2n);w.push(e);B=(e?3n:1n)*B+BigInt(e)*P;Y*=e?3n:1n;P*=2n;
   a.push(T(a[j]));scales.push(X/P*Y);
   ck(P*a[j+1]===Y*v+B,"prefix anchor");historyChecks++;
  }
  const D=X-Y,g=gcd(D,B),q=abs(D)/g,num=(D<0n?-B:B)/g;
  ck((q*v-num)%X===0n,"center residue");
  const d=(q*v-num)/X;
  ck(q*a[m]-num===Y*d&&a[m]-v===-(D/q)*d,"signed integer anchor");
  if(q>1n)ck(gcd(d,q)===1n,"unit defect");
  anchorChecks++;
  for(let h of [0n,1n,17n]){
   let n=v+X*h,x=n;
   for(let j=0;j<=m;j++){
    ck(x===a[j]+scales[j]*h,"same fiber");transportChecks++;
    if(j<m){ck(Number(x%2n)===w[j],"literal guard");x=T(x);}
   }
   ck(T(a[m]+scales[m]*h)===T(x),"endpoint equality");
   if(n>1n&&D>0n&&q>1n){
    if(num<X||g*X>B){ck(x<n,"small numerator descent");descentChecks++}
   }
   if(n!==0n) {
    let r=0,xx=n,dd=abs(q*n-num);
    if(dd!==0n){
     for(let z=0;z<3;z++){
      let good=true;for(let e of w){if(Number(xx%2n)!==e){good=false;break}xx=T(xx)}
      if(!good)break;r++;
     }
     let cap=0;while(dd%X===0n){cap++;dd/=X}
     ck(r===Math.min(cap,3),"repeat capture");repeatChecks++;
    }
   }
  }
  for(let N of [2n,3n,5n,7n]){
   for(let j=0;j<=m;j++){
    for(let h=0n;h<N;h++){
     const u=mod(a[j]+scales[j]*h,scales[j]*N);
     ck(mod((u-mod(a[j],scales[j]))/scales[j]-(a[j]-mod(a[j],scales[j]))/scales[j],N)===h,"quotient inverse");quotientChecks++;
     if(j<m){
      const x=a[j]+scales[j]*h;
      ck(mod(T(x),scales[j+1]*N)===mod(a[j+1]+scales[j+1]*h,scales[j+1]*N),"natural transport");phaseChecks++;
     }
    }
   }
   for(let h=0n;h<2n*N;h++){
    ck(mod(mod(a[m]+scales[m]*h,2n*scales[m]*N),scales[m]*N)===mod(a[m]+scales[m]*mod(h,N),scales[m]*N),"cofinal reduction");phaseChecks++;
   }
  }
  let p0=1n,g0=1n,isFirst=D>0n;
  for(let j=0;j<m;j++){p0*=2n;g0*=w[j]?3n:1n;if(j<m-1&&p0>g0)isFirst=false}
  if(isFirst)firstCrossing++;
  words++;
 }
 for(let N=2;N<=16;N++){
  for(let h=0;h<N;h++)for(let k=0;k<N;k++){
   let v=0,t=0;for(let j=0;j<N;j++){v+=Number(h===j)*Number(j===k);t+=Number(h===j)*Number((j+1)%N===k)}
   ck(v===Number(h===k)&&t===Number((h+1)%N===k),"marked link composition");bellChecks++;
  }
  for(let h=0;h<N;h++)for(let k=0;k<N;k++){
   let d=(h===0?-1:1)*(k===0?-1:1);
   ck(d*d===1,"phase invisible to populations");if(d!==1)wrongPhase++;
  }
 }
 return {words,historyChecks,transportChecks,quotientChecks,phaseChecks,anchorChecks,repeatChecks,firstCrossing,descentChecks,bellChecks,wrongPhase};
}
console.log(JSON.stringify(spiralYonedaProbe(),null,2));
