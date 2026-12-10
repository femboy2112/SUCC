"use strict";
function independent(){
const ok=(x,m)=>{if(!x)throw Error(m)},mod=(a,m)=>(a%m+m)%m;
const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a<0n?-a:a};
function pow(a,n,m){let x=1n%m;a=mod(a,m);for(;n;n>>=1n,a=a*a%m)if(n&1n)x=x*a%m;return x}
function inv(a,m){if(m===1n)return 0n;let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ok(r===1n,"inverse");return mod(x,m)}
const counts={literal_steps:0,terminal_port_matches:0,exact_primary_pairs:0,relative_chart_checks:0,shifted_crt_checks:0,finite_field_coefficients:0,finite_field_samples:0,reference_quadratures:0,adaptive_grid_addresses:0};
const lanes=[7n,4n,3n,2n],weights=[4n,-2n,-1n,-1n];
function src(n){let a=120n*n*n-89n*n+16n,b=(2n*n-1n)*(4n*n-1n)*(8n*n-7n)*(8n*n-3n),g=gcd(a,b);return[a/g,b/g]}
function birth(l,N,q){let D=1n,k=0;while(D<8n*q*N){D*=l;k++}let T=lanes.map(a=>mod(a*inv(8n,D),D)||D).reduce((a,b)=>a<b?a:b);ok(T>q*N,"future");return{l,D,k,T}}
function primaryPort(c){let z=0n;for(let n=1n;n<=c.T;n++){let r=0n;for(let j=0;j<4;j++){let d=8n*n-lanes[j],v=1n;while(d%c.l===0n){d/=c.l;v*=c.l}ok(c.D%v===0n,"birth depth");r+=weights[j]*(c.D/v)*inv(d,c.D)}z=mod(16n*z+r,c.D);counts.literal_steps++}ok(z%c.l!==0n,"unit");return z}
function ph(a,m){return Number((mod(a,m)<<53n)/m)/2**53}
function mean(tape){let re=0,im=0;for(let x of tape){re+=Math.cos(2*Math.PI*x);im+=Math.sin(2*Math.PI*x)}return Math.hypot(re,im)/tape.length}
let out=[];
for(let N of [8n,16n,32n]){
let p=2n,q=3n,charts=[7n,11n,13n].map(l=>birth(l,N,q)),T=charts.reduce((a,b)=>a>b.T?a:b.T,0n),L=1n,rs=[];
for(let n=1n;n<=T;n++){let r=src(n);rs.push(r);L=L/gcd(L,r[1])*r[1]}
let U=[0n];for(let [a,d] of rs)U.push(16n*U.at(-1)+a*(L/d));
let pairPhase=[];
for(let n=1n;n<=N;n++)pairPhase.push(ph(U[Number(p*n)]-U[Number(q*n)],L));
for(let c of charts){
let D=c.D,V=U[Number(c.T)],g=gcd(V,L),A=V/g,H=L/g;ok(H%D===0n&&(H/D)%c.l!==0n,"denominator");
c.c=mod(A*inv(H/D,D),D);ok(c.c===primaryPort(c),"two source ports");counts.terminal_port_matches++;
c.a=mod(c.c*inv(pow(16n,c.T,D),D),D);
let z=(A*D-c.c*H-mod(A*D-c.c*H,H*D))/(H*D);
c.P=[];c.B=[];c.F=[];
for(let n=1n;n<=N;n++){
function split(j){let t=c.T-j,b=16n**t;return [mod(c.c*inv(b,D),D),mod(z+c.c*inv(D,b),b),b]}
let x=split(p*n),y=split(q*n),P=mod(x[0]-y[0],D),W=mod(x[1]*(y[2]>x[2]?y[2]/x[2]:1n)-y[1]*(x[2]>y[2]?x[2]/y[2]:1n),x[2]>y[2]?x[2]:y[2]),R=x[2]>y[2]?x[2]:y[2];
ok(P===mod(c.a*(pow(16n,p*n,D)-pow(16n,q*n,D)),D),"pair primary");counts.exact_primary_pairs++;
// Exact rational identity in CRT for both splits
for(let j of [p*n,q*n]){let [v,w,b]=split(j);ok(mod(v*b+w*D-(z*D+c.c),D*b)===0n,"CRT");}
c.P.push(P);c.B.push(ph(W,R));c.F.push(ph(P,D)+ph(W,R));
}
}
let cross=[];
for(let i=0;i<charts.length;i++)for(let j=i+1;j<charts.length;j++){
let a=charts[i],b=charts[j],primary=[],comp=[],maxE=0;
for(let n=0;n<Number(N);n++){
let x=ph(a.P[n],a.D)-ph(b.P[n],b.D),y=a.B[n]-b.B[n],f=a.F[n]-b.F[n];
let rr=(u)=>Math.abs(u-Math.round(u));maxE=Math.max(maxE,rr(f));
ok(rr(x+y-f)<1e-12,"relative chart arithmetic");counts.relative_chart_checks++;
primary.push(x);comp.push(y);
}
let d0=1n,t=16n%a.l;while(t!==1n){t=t*16n%a.l;d0++}
let Lshift=d0;while(Lshift*a.l<=N)Lshift*=a.l;
for(let j0=1n;j0<=3n;j0++){
let r=j0*Lshift,coeff=(c)=>{let ap=mod(c.a*(pow(16n,p*r,c.D)-1n),c.D),aq=mod(-c.a*(pow(16n,q*r,c.D)-1n),c.D),g=gcd(gcd(ap,aq),c.D);return {ap:ap/g,aq:aq/g,M:c.D/g}};
let x=coeff(a),y=coeff(b),M=x.M*y.M;
for(let n=1n;n<=N;n++){
let direct=mod((a.a*(pow(16n,p*(n+r),a.D)-pow(16n,q*(n+r),a.D)-pow(16n,p*n,a.D)+pow(16n,q*n,a.D)))*b.D-b.a*(pow(16n,p*(n+r),b.D)-pow(16n,q*(n+r),b.D)-pow(16n,p*n,b.D)+pow(16n,q*n,b.D))*a.D,a.D*b.D);
let v=mod((x.ap*pow(16n,p*n,x.M)+x.aq*pow(16n,q*n,x.M))*y.M-(y.ap*pow(16n,p*n,y.M)+y.aq*pow(16n,q*n,y.M))*x.M,M);
ok(direct*M===v*a.D*b.D,"reduced shift polynomial");counts.shifted_crt_checks++;
}
}
cross.push({ell:[Number(a.l),Number(b.l)],primary_abs:mean(primary),complement_abs:mean(comp),max_circular_chart_phase_error:maxE})
}
out.push({N:Number(N),births:charts.map(c=>({ell:Number(c.l),T:Number(c.T),D:Number(c.D)})),raw_abs:mean(pairPhase),cross})
}
const F=65537n,root=3n;
for(let N of [31,100,257])for(let [p,q] of [[2,3],[3,5]]){
let sum=0;
for(let c=1;c<=N;c++)if(c%p&&c%q){
let J=0,K=0;while(c*p**(J+1)<=N)J++;while(c*q**(K+1)<=N)K++;
let L=1;while(L<=Math.max(J,K))L*=2;
sum+=L*L;let w=pow(root,65536n/BigInt(L),F);
ok(pow(w,BigInt(L),F)===1n&&(L===1||pow(w,BigInt(L/2),F)!==1n),"root");
let co=Array.from({length:L},(_,j)=>Array.from({length:L},(_,k)=>c*p**j*q**k<=N?BigInt((c*17+j*13+k*19)%65537):0n));
let v=Array.from({length:L},(_,u)=>Array.from({length:L},(_,v)=>{let s=0n;for(let j=0;j<L;j++)for(let k=0;k<L;k++)s+=co[j][k]*pow(w,BigInt(u*j+v*k),F);counts.finite_field_samples++;return mod(s,F)}));
for(let j=0;j<L;j++)for(let k=0;k<L;k++){let s=0n;for(let u=0;u<L;u++)for(let t=0;t<L;t++)s+=v[u][t]*pow(w,mod(-BigInt(u*j+t*k),BigInt(L)),F);ok(mod(s*inv(BigInt(L*L),F),F)===co[j][k],"finite-field Fourier inverse");counts.finite_field_coefficients++}
}
counts.adaptive_grid_addresses+=sum;
}
for(let x=-10;x<=10;x++)for(let y=-10;y<=10;y++){let a=x*x+y*y,b=(x+1)**2+y*y,c=x*x+(y+1)**2;ok((b-a-1)/2===x&&(c-a-1)/2===y,"reference");counts.reference_quadratures++}
return {scope:"Independent common denominator and local modular source replay; exact shifted CRT and finite-field DFT; cross magnitudes and phase comparisons floating diagnostics.",counts,out}
}
console.log(JSON.stringify(independent(),null,2));
