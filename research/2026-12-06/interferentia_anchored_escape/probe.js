// Run: node probe.js. Exact product-grid and rational shared-history checks.
function probe(){
const ok=(x,s)=>{if(!x)throw Error(s)},abs=x=>x<0n?-x:x,mod=(a,m)=>((a%m)+m)%m;
function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
function R(a,b=1n){a=BigInt(a);b=BigInt(b);ok(b!==0n,"denominator");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]}
const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],floor=([a,b])=>a>=0n?a/b:-((-a+b-1n)/b),ceil=a=>-floor([-a[0],a[1]]),frac=a=>sub(a,R(floor(a)));
function inv(a,m){let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"unit");return mod(x,m)}
const res=(a,m)=>mod(a[0]*inv(a[1],m),m);
const roots=[[1n,0n],[0n,1n],[-1n,0n],[0n,-1n]],z=(i)=>roots[((i%4)+4)%4],za=(a,b)=>[a[0]+b[0],a[1]+b[1]],zc=a=>[a[0],-a[1]],zm=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],norm=a=>a[0]*a[0]+a[1]*a[1];
const zero=[0n,0n];let orthogonal=0,bessel=0,lockedPrefix=0,movingWitness=0,twistChecks=0;
for(let M=1;M<=5;M++){
const N=4**M,rows=Array.from({length:N},(_,n)=>Array.from({length:M},(_,i)=>Math.floor(n/4**i)%4));
for(const mode of ["locked","first","sum","nonlinear"]){
const vs=rows.map(a=>mode==="locked"?0:mode==="first"?a[0]:mode==="sum"?a.reduce((s,v)=>s+v,0)%4:(a[0]*a.at(-1)+a.reduce((s,v)=>s+v*v,0))%4);
for(const h of [1,2,3]){
const Y=rows.map((a,i)=>Array.from({length:M+1},(_,m)=>z(h*(vs[i]-a.slice(0,m).reduce((s,v)=>s+v,0)))));
const out=vs.reduce((s,v)=>za(s,z(h*v)),zero);
for(let m=0;m<=M;m++){
let witness=zero;
for(let n=0;n<N;n++){const f=z(h*rows[n].slice(0,m).reduce((s,v)=>s+v,0));const a=zm(f,Y[n][m]);ok(a[0]===z(h*vs[n])[0]&&a[1]===z(h*vs[n])[1],"exact compensation");witness=za(witness,a)}
ok(witness[0]===out[0]&&witness[1]===out[1],"moving signed witness");movingWitness++;
for(let j=0;j<=M;j++){
let s=zero;for(let n=0;n<N;n++)s=za(s,zm(Y[n][m],zc(Y[n][j])));
ok(s[0]===(m===j?BigInt(N):0n)&&s[1]===0n,"rank orthogonality");orthogonal++;
}
if(m>0&&mode==="locked"){
for(let r=0;r<m;r++){
const bins=new Map();for(let n=0;n<N;n++){const key=rows[n].slice(0,r).join(","),s=bins.get(key)||zero;bins.set(key,za(s,Y[n][m]))}
ok([...bins.values()].every(a=>norm(a)===0n),"exact anchored prefix escape");lockedPrefix++;
}
}
}
for(const f of [a=>z(a[0]),(a,i)=>z(vs[i]),(a,i)=>za(z(a[0]+a.at(-1)),z(vs[i])),(a,i)=>zc(Y[i][Math.floor(M/2)])]){
const A=rows.map(f),energy=A.reduce((s,v)=>s+norm(v),0n);let s=0n;
for(let m=0;m<=M;m++){let c=zero;for(let n=0;n<N;n++)c=za(c,zm(A[n],Y[n][m]));s+=norm(c)}
ok(s<=BigInt(N)*energy,"exact finite Bessel inequality");bessel++;
}
// Untwisted full-order projection at each finite rank: F_m E_i(conj(F_m)*w)=P_i^h w.
const w=rows.map((a,i)=>z(h*vs[i])),m=M;
const F=rows.map(a=>z(h*a.reduce((s,v)=>s+v,0)));
let g=w.map((a,i)=>zm(zc(F[i]),a)),u=w.slice(),scale=1n;
for(let i=0;i<m;i++){
const step=4**i,G=[],U=[];
for(let j=0;j<N;j++){
const a=rows[j][i],base=j-a*step;let sg=zero,su=zero;
for(let t=0;t<4;t++){sg=za(sg,g[base+t*step]);su=za(su,zm(z(-h*t),u[base+t*step]))}
const v=zm(z(h*a),su);
G.push(za(g[j].map(x=>4n*x),sg.map(x=>-x)));U.push(za(u[j].map(x=>4n*x),v.map(x=>-x)));
}
scale*=4n;g=G;u=U;
}
for(let j=0;j<N;j++){const zz=zm(F[j],g[j]);ok(zz[0]===u[j][0]&&zz[1]===u[j][1],"transported projection identity");twistChecks++}
}
}
}
const W=[4n,0n,0n,-2n,-1n,-1n,0n,0n],force=n=>W.reduce((s,w,j)=>add(s,R(w,8n*(BigInt(n)-1n)+BigInt(j+1))),R(0));
const U=[R(0)],f=[R(0)];for(let n=1;n<=270;n++){f.push(force(n));U.push(add(mul(R(16),U.at(-1)),f[n]))}
let seams=0,inverses=0,clockDifference=0,delay=0,negativeCarries=0;
for(const kind of ["state","return"])for(let n=0;n<96;n++){
const x0=kind==="state"?U[n]:sub(U[n+16],U[n]),x1=kind==="state"?U[n+1]:sub(U[n+17],U[n+1]),r=kind==="state"?f[n+1]:sub(f[n+17],f[n+1]);
const x=frac(x0),y=frac(x1),c=floor(add(mul(R(16),x),r)),w=floor(x0),v=floor(x1);
ok(eq(y,sub(add(mul(R(16),x),r),R(c)))&&v===16n*w+c,"actual winding update");seams++;if(c<0n)negativeCarries++;
for(let k=1;k<=4;k++){
const Q=16n**BigInt(k),Q2=16n*Q,ar=mod(w,Q),arNext=mod(v,Q),di=res([-x[0],x[1]],Q),dn=res([-y[0],y[1]],Q);
ok(arNext===mod(16n*ar+c,Q)&&dn===mod(16n*di+c-res(r,Q),Q),"two exact chart updates");
ok(mod(ar-di,Q)===res(x0,Q),"winding vs arithmetic-clock difference");clockDifference++;
for(const mode of ["real","diagonal"]){
const z0=mode==="real"?mod(w,Q):di;
const z1=mode==="real"?mod(v,Q2):res([-y[0],y[1]],Q2);
const fix=mode==="real"?0n:res(r,Q2),min=ceil(sub(r,y));
const cc=min+mod(z1+fix-min,16n);
ok(cc===c&&eq(mul(add(sub(y,r),R(cc)),R(1,16)),x)&&mod((z1+fix-cc)/16n,Q)===z0,"forced inverse seam");inverses++;
}
}
}
for(const B of [31,67,127])for(const p of [5n,13n,17n,37n,73n]){
let Q=1n;while(Q*p<=8n*BigInt(B))Q*=p;
const t=Number((Q+7n)/8n),w=W[Number((Q-1n)%8n)],C=16n**16n-1n;
ok(w!==0n,"source atom");
for(let n=B+(4-B%4)%4;n<2*B;n+=4)for(let k=0;k<=4;k++){
const lag=Math.ceil(k/4)*4;if(n-lag<t)continue;
const a=R(w*C*16n**BigInt(n-t),Q),past=R(w*C*16n**BigInt(n-lag-t),Q),L=16n**BigInt(k);
const chi=frac(mul(add(frac(a),R(mod(floor(a),L))),R(1,L)));
ok(eq(chi,frac(mul(past,R(16n**BigInt(lag-k))))),"source-lift delayed character");delay++;
}
}
return{orthogonal,bessel,lockedPrefix,movingWitness,twistChecks,seams,inverses,clockDifference,delay,negativeCarries};
}
console.log(JSON.stringify(probe(),null,2));
