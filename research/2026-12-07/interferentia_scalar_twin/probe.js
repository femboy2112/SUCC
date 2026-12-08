// Run: node probe.js
function probe(){
 const ok=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 function R(a,b=1n){a=BigInt(a);b=BigInt(b);ok(b!==0n,"denominator");if(b<0n){a=-a;b=-b}const g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),div=(a,b)=>R(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],cmp=(a,b)=>a[0]*b[1]<b[0]*a[1]?-1:a[0]*b[1]>b[0]*a[1]?1:0;
 const mag=a=>R(abs(a[0]),a[1]),sum=a=>a.reduce(add,R(0)),pow16=n=>16n**BigInt(n),x=[0,3,4,5],w=[4,-2,-1,-1],a=n=>8*n-7,D=(n,j)=>R(1,a(n)+x[j]);
 const bin=(n,k)=>{if(k>n)return 0n;let z=1n;for(let j=1;j<=k;j++)z=z*BigInt(n-j+1)/BigInt(j);return z};
 const force=n=>sum(w.map((v,j)=>mul(R(v),D(n,j))));
 let hist=0,inverse=0,local=0,merge=0,lateMutation=0,displacement=0,ratios=0,determinants=0,grades=0,positive=0,hidden=0;
 for(const mode of ["unit","variable"])for(let j=0;j<4;j++){
   const z=[R(0)],y=[R(0)],u=[R(0)];
   for(let n=1;n<=64;n++){
     u.push(mode==="unit"?R(1):R(1+(n+2*j)%7,1+n%3));
     z.push(add(mul(R(16),z[n-1]),u[n]));
     y.push(add(mul(R(16),y[n-1]),mul(D(n,j),u[n])));
     let s=mul(D(n,j),z[n]);
     for(let t=1;t<n;t++)s=add(s,mul(mul(R(pow16(n-t)),sub(D(t,j),D(t+1,j))),z[t]));
     ok(eq(s,y[n]),"K D K^-1");
     hist++;
     const restored=add(mul(div(R(1),D(n,j)),sub(y[n],mul(R(16),y[n-1]))),R(0));
     ok(eq(restored,u[n])&&eq(sub(z[n],mul(R(16),z[n-1])),u[n]),"inverse input history");inverse++;
     const normalized=div(y[n],D(n,j)),old=n===1?R(0):div(y[n-1],D(n-1,j));
     ok(eq(normalized,add(mul(mul(R(16),n===1?R(1):div(D(n-1,j),D(n,j))),old),u[n])),"local moving gauge");local++;
     if(!eq(mul(D(n,j),z[n]),y[n]))lateMutation++;
   }
 }
 for(let n=1;n<=64;n++){
   const original=force(n),A=a(n);
   const d1=R(15n,BigInt(A)*BigInt(A+3)),d2=R(-14n,BigInt(A)*BigInt(A+3)*BigInt(A+4)),d3=R(10n,BigInt(A)*BigInt(A+3)*BigInt(A+4)*BigInt(A+5));
   ok(eq(sum([d1,d2,d3]),original),"lane Newton differential");grades++;
   ok(eq(sum([3,4,5].map((s,i)=>R([6,4,5][i],BigInt(A)*BigInt(A+s)))),original)&&cmp(original,R(0))>0,"positive star split");positive++;
   for(let j=0;j<4;j++){
     ok(eq(mul(R(A+x[j]),D(n,j)),R(1)),"rank-one displacement");displacement++;
     for(let k=j+1;k<4;k++){
       const H=div(mul(D(n,j),D(n+1,k)),mul(D(n,k),D(n+1,j)));
       const E=R(BigInt(A+x[k])*BigInt(A+8+x[j]),BigInt(A+x[j])*BigInt(A+8+x[k]));
       ok(eq(H,E)&&!eq(H,R(1))&&eq(sub(H,R(1)),R(8*(x[k]-x[j]),BigInt(A+x[j])*BigInt(A+8+x[k]))),"nontrivial rectangle ratio");ratios++;
     }
   }
   const J=R(pow16(n)-1n,15),vals=x.map((_,j)=>sum(Array.from({length:n},(_,t)=>mul(R(pow16(n-t-1)),D(t+1,j)))));
   ok(eq(mul(R(w.reduce((a,b)=>a+b,0)),J),R(0))&&eq(sum(vals.map((v,j)=>mul(R(w[j]),v))),sum(Array.from({length:n},(_,t)=>mul(R(pow16(n-t-1)),force(t+1))))),"null twin vs original merge");merge++;
 }
 function det(A){let a=A.map(row=>row.slice()),z=R(1);for(let i=0;i<a.length;i++){let k=i;while(k<a.length&&a[k][i][0]===0n)k++;if(k===a.length)return R(0);if(k!==i){[a[k],a[i]]=[a[i],a[k]];z=neg(z)}z=mul(z,a[i][i]);for(let j=i+1;j<a.length;j++){const q=div(a[j][i],a[i][i]);for(let l=i;l<a.length;l++)a[j][l]=sub(a[j][l],mul(q,a[i][l]));}}return z}
 for(const start of [1,7,19,64]){
   const C=Array.from({length:4},(_,i)=>x.map((_,j)=>D(start+i,j)));
   let num=1n,den=1n;for(let i=0;i<4;i++){for(let j=i+1;j<4;j++)num*=BigInt(8*(j-i)*(x[j]-x[i]));for(let j=0;j<4;j++)den*=BigInt(a(start+i)+x[j])}
   ok(eq(det(C),R(num,den))&&num>0n,"Cauchy determinant");determinants++;
 }
 let exactPascal=0,truncations=0,bounds=0,pascalCells=0,missing=0;
 for(const n of [1,7,19,64]){
   let row=Array.from({length:33},(_,j)=>force(n+j)),ds=[];
   while(row.length){ds.push(row[0]);row=row.slice(1).map((v,j)=>sub(v,row[j]));}
   for(let k=0;k<ds.length;k++){
     let f=1n;for(let j=1;j<=k;j++)f*=BigInt(j);
     const closed=sum(w.map((v,j)=>{let d=1n;for(let i=0;i<=k;i++)d*=BigInt(a(n)+x[j]+8*i);return R(BigInt(v)*(-8n)**BigInt(k)*f,d)}));
     ok(eq(closed,ds[k])&&cmp(mag(closed),R(0))>0,"exact time derivative");pascalCells++;
   }
   for(const L of [1,3,8,16,32]){
     let state=R(0);for(let s=0;s<L;s++)state=add(mul(R(16),state),force(n+s));
     const C=Array.from({length:L},(_,k)=>{let z=0n;for(let s=k;s<L;s++)z+=pow16(L-1-s)*bin(s,k);return z});
     ok(eq(sum(C.map((c,k)=>mul(R(c),ds[k]))),state),"all Pascal grades");exactPascal++;
     for(const K of [1,2,4,8,16])if(K<=L){
       const v=sum(C.slice(0,K).map((c,k)=>mul(R(c),ds[k]))),err=sub(state,v),bound=mul(R(pow16(L),15n**BigInt(K+1)),mag(ds[K]));
       ok(cmp(mul(R((-1)**K),err),R(0))>=0&&cmp(mag(err),bound)<=0,"signed window bound");truncations++;
       let fac=1n;for(let i=1;i<=K+1;i++)fac*=BigInt(i);
       const beta=R(15n*8n**BigInt(K)*fac,BigInt(a(n))**BigInt(K+2));
       ok(cmp(mag(ds[K]),beta)<=0,"moment upper bound");bounds++;
       if(K<L){ok(err[0]!==0n,"omitted grade nonzero");missing++}
     }
   }
 }
 for(const t of [1,7,19,32]){
   let z=R(0),y=R(0);
   for(let n=t;n<=t+16;n++){
     const d=n===t?R(1,32):n===t+1?R(-1,2):R(0);
     ok(cmp(add(R(1),d),R(0))>0,"positive input");
     z=add(mul(R(16),z),d);y=add(mul(R(16),y),mul(D(n,0),d));
     if(n>t){
       ok(z[0]===0n&&y[1]>1n&&y[1]%2n===1n&&eq(y,mul(R(pow16(n-t-1),2),sub(D(t,0),D(t+1,0)))),"invisible normalized pulse, visible weighted history");hidden++;
     }
   }
 }
 return{hist,inverse,local,merge,lateMutation,displacement,ratios,determinants,grades,positive,hidden,exactPascal,truncations,bounds,pascalCells,missing};
}
console.log(JSON.stringify(probe(),null,2));
