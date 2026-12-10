"use strict";
function parallaxProbe(){
 const ck=(b,m)=>{if(!b)throw Error(m)},gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b){[a,b]=[b,a%b]}return a},mod=(a,m)=>(a%m+m)%m;
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error("division");if(b<0n){a=-a;b=-b}let d=gcd(a,b);return[a/d,b/d]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]);
 const inv=(a,m)=>{if(m===1n)return 0n;let r=m,s=mod(a,m),t=0n,u=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[t,u]=[u,t-q*u]}ck(r===1n,"nonunit");return mod(t,m)};
 const crt=(a,b,A,B)=>A===1n?mod(b,B):B===1n?mod(a,A):mod(a+A*mod((b-a)*inv(A,B),B),A*B);
 const v2=a=>{if(a===0n)return Infinity;let k=0;while((a&1n)===0n){a>>=1n;k++}return k};
 let g=[1n];for(let n=1;n<=48;n++)g.push(g[n-1]*BigInt(n));const D=g.map(x=>x*x);
 let fiber=0,append=0,CRT=0,alias=0,composition=0,cut=0,valuation=0,collision=0,fourier=0,frame=0,energy=0,maxErr=0;
 for(let m=1;m<=5;m++)for(let n=1;n<=m;n++){
   let R=D[m]/D[n],A=1n<<BigInt(v2(R)),B=R/A;
   for(let k=0n;k<D[m];k++){
    let old=k,ds=[];for(let j=m;j>=2;j--){let base=BigInt(j*j);ds[j]=old%base;old/=base}
    let le=0n;for(let j=2;j<=m;j++)le+=D[j-1]*ds[j];
    let pre=0n;for(let j=2;j<=n;j++)pre+=D[j-1]*ds[j];
    let suffix=le/D[n];ck(le%D[n]===pre&&k/R<D[n]&&suffix<R,"prefix naturality");fiber++;
    ck(crt(suffix%A,suffix%B,A,B)===suffix,"CRT suffix");CRT++;
    ck(pre+D[n]*suffix===le,"suffix decode");append++;
   }
   if(A>1n&&B>1n){let X=Number(A),Y=Number(B),p=Array.from({length:X},()=>Array(Y).fill(2)),q=p.map(x=>x.slice());p[0][0]++;p[0][1]--;p[1][0]--;p[1][1]++;q[0][0]--;q[0][1]++;q[1][0]++;q[1][1]--;
    ck(p.every((row,i)=>row.reduce((a,b)=>a+b,0)===q[i].reduce((a,b)=>a+b,0)),"dyadic margin");
    for(let j=0;j<Y;j++)ck(p.reduce((a,b)=>a+b[j],0)===q.reduce((a,b)=>a+b[j],0),"odd margin");
    ck(p[0][0]!==q[0][0],"mixed witness");collision++;
   }
   if(R>1n)for(let s=0n;s<R;s+=R>100n?R/97n:1n){let t=(s+A)%R;if(B>1n){ck(s%A===t%A&&s!==t,"dyadic blind");alias++}t=(s+B)%R;if(A>1n){ck(s%B===t%B&&s!==t,"odd blind");alias++}}
 }
 for(let k=1;k<=48;k++){
  ck(v2(D[k])===2*(k-k.toString(2).split("1").length+1),"factorial binary depth");valuation++;
  for(let j=1;j<=k;j++){ck(D[k]%D[j]===0n,"cofinal prefix");composition++;for(let seed of [-15n,0n,1n,32n,D[k]/3n]){
    let a=mod(seed,D[k]),past=a-2n*D[k];ck(past<0n&&past<=-D[k]&&mod(past,D[j])===mod(seed,D[j]),"negative lifts");cut++;
  }}
 }
 for(let R of [2,3,4,6,9,16,36,144,576])for(let t=0;t<3;t++){
   let x=Array.from({length:R},(_,j)=>[(j*j+t*j)%13-6,((j+1)*(t+3))%11-5]);
   const transform=(v,sgn)=>Array.from({length:R},(_,l)=>{let a=0,b=0;for(let j=0;j<R;j++){let th=sgn*2*Math.PI*((l*j)%R)/R,c=Math.cos(th),s=Math.sin(th);a+=v[j][0]*c-v[j][1]*s;b+=v[j][0]*s+v[j][1]*c}return [a/Math.sqrt(R),b/Math.sqrt(R)]});
   let y=transform(x,-1),z=transform(y,1),a=x.reduce((s,v)=>s+v[0]**2+v[1]**2,0),b=y.reduce((s,v)=>s+v[0]**2+v[1]**2,0);
   ck(Math.abs(a-b)<1e-8,"Parseval");energy++;
   for(let j=0;j<R;j++){let e=Math.hypot(z[j][0]-x[j][0],z[j][1]-x[j][1]);maxErr=Math.max(maxErr,e);ck(e<1e-10,"phase recovery");fourier++}
   for(let j=0;j<R-1;j++){let [a,b]=x[j],[c,d]=x[j+1],re=((a+c)**2+(b+d)**2-(a-c)**2-(b-d)**2)/4,im=((a-d)**2+(b+c)**2-(a+d)**2-(b-c)**2)/4;ck(re===a*c+b*d&&im===b*c-a*d,"polarization conjugate-first reference");frame++}
 }
 const G=x=>{x=BigInt(x);return Q(15n*(120n*x*x-89n*x+16n),(2n*x-1n)*(4n*x-1n)*(8n*x-7n)*(8n*x-3n))};
 const residue=(v,M)=>mod(v[0]*inv(v[1],M),M);
 const F=(x,k)=>{let M=1n<<BigInt(k),a=0n;for(let j=0;j<Math.ceil(k/4);j++)a=mod(a+(16n**BigInt(j))*residue(G(x-BigInt(j)),M),M);return a};
 let anchor=0,isometry=0,realBound=0,joint=0;
 for(let k of [4,8,16,32,64,128,256]){
   ck(F(0n,k)===0n,"native anchor");anchor++;
   for(let n=2;n<=32;n++){let d=v2(D[n]);if(d<k){ck(v2(F(-D[n],k))===d,"actual negative depth");isometry++}else {ck(F(-D[n],k)===0n,"actual negative zero");isometry++}}
 }
 let X=Q(0);
 for(let m=1;m<=96;m++){X=mul(sub(X,G(1-m)),Q(1,16));let h=Math.floor(m/2),bound=add(Q(15,(4*m+2)**2),Q(15n,4n*16n**BigInt(h)));ck(X[0]<0n&&add(X,bound)[0]>=0n,"real negative rail bound");realBound++}
 for(let n=1;n<=12;n++){const d=G(n)[1];for(let L=1;L<=8;L++){let M=16n**BigInt(L);for(let z=-9;z<=9;z++){let a=mod(BigInt(z)*(d+7n),d*M),binary=residue(Q(a,d),M),u=mod(a,d);let rec=crt(u,mod(d*binary,M),d,M);ck(rec===a,"two place parallax");joint++}}}
 return {scope:"exact mixed-radix factorial suffix, CRT, negative lifts, native g/F modular checks and rational negative real bound; floating Fourier inverse/Parseval only",fiber,append,CRT,alias,composition,cut,valuation,collision,fourier,frame,energy,maxErr,anchor,isometry,realBound,joint};
}
console.log(JSON.stringify(parallaxProbe(),null,2));
