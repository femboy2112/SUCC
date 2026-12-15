// Standalone Node.js, exact BigInt verification of finite identities.
function probe(){
const W=[0n,4n,0n,0n,-2n,-1n,-1n,0n],C={};
const ck=(n,b)=>{if(!b)throw Error(n);C[n]=(C[n]||0)+1};
const mod=(a,q)=>(a%q+q)%q, pp=(p,k)=>p**BigInt(k);
function inv(a,q){if(q===1n)return 0n;let x=mod(a,q),y=q,u=1n,v=0n;while(y){let t=x/y;[x,y]=[y,x-t*y];[u,v]=[v,u-t*v]}if(x!==1n)throw Error("nonunit");return mod(u,q)}
function pow(a,k,q){if(k<0n){a=inv(a,q);k=-k}let b=1n%q;a=mod(a,q);while(k){if(k&1n)b=b*a%q;a=a*a%q;k>>=1n}return b}
function vp(x,p){if(!x)return Infinity;let k=0;while(x%p===0n){x/=p;k++}return k}
function fl(x,p){let k=0,q=1n;while(q*p<=x){q*=p;k++}return k}
function ord(p){let x=16n%p,d=1n;while(x!==1n){x=x*16n%p;d++}return d}
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a}
function lcm(a,b){return a/gcd(a,b)*b}
for(let p of [3n,5n,7n,11n])for(let j=1;j<=4;j++)for(let s=1n;s<=8n;s++)for(let m=0n;m<8n;m++){
let a=pp(p,j),r=(a*s-1n)%8n+1n,k0=(a*s-r)/8n,k=a*m+k0;
ck("decimation",8n*k+r===a*(8n*m+s)&&k>=0n);
}
for(let p of [3n,5n]){
let K=fl(8n*192n+6n,p),Q=pp(p,K),A=0n,theta=pow(16n,inv(8n,pp(p,K-1)),Q);
ck("principal_root",pow(theta,8n,Q)===16n%Q&&theta%p===1n);
for(let n=0;n<=192;n++){
A=16n*A;for(let r of [1,4,5,6]){let d=BigInt(8*n+r),v=vp(d,p);if(v)A+=W[r]*pp(p,K-v)*inv(d/pp(p,v),pp(p,v))}A=mod(A,Q);
if(n%13!==0&&n!==192)continue;
let X=BigInt(8*n+6),sum=0n;
for(let j=fl(X,p);j>=1;j--){let q=pp(p,j),H=0n;for(let m=1n;m<=X/q;m++){if(m%p===0n)continue;let r=Number(q*m%8n);if(!W[r])continue;let z=W[r]*pow(theta,BigInt(r),q)*inv(m,q),k=(q*m-BigInt(r))/8n;ck("harmonic_twist",mod(z,q)===mod(W[r]*pow(16n,-k,q)*inv(m,q),q));H+=z}sum=mod(sum+pp(p,K-j)*H,Q)}
ck("full_prefix_reconstruction",mod(sum*pow(16n,BigInt(n),Q),Q)===A);
}
const b=W.map((w,r)=>mod(w*pow(theta,BigInt(r),Q),Q));
for(let j=0;j<=6;j++)for(let r=0;r<8;r++){let z=0n;for(let a of [1n,-1n])for(let c of [1n,-1n]){let u=(b[r]+a*b[3*r%8]+c*b[5*r%8]+a*c*b[7*r%8])*inv(4n,Q);let sign=p===3n?a:c;z+=j%2?sign*u:u}ck("twisted_character",mod(z,Q)===b[Number(pp(p,j)*BigInt(r)%8n)])}
}
let trees=[];
for(let p of [5n,7n,11n,13n,17n])for(let K of [7,8]){
let prev=null,zs=[];
for(let c=1;c<=3;c++){
let q=pp(p,c),P=pp(p,K-c+1),A=0n,arr=[A],zeros=1;
for(let m=1n;m<q;m++){let r=Number(P*m%8n);if(W[r]){let v=vp(m,p);A=mod(A+W[r]*pp(p,c-1-v)*inv(m/pp(p,v),q)*pow(16n,-((P*m-BigInt(r))/8n),q),q)}arr.push(A);if(!A)zeros++}
ck("tree_bound",BigInt(zeros)<=p*(p-1n)**BigInt(c-1));
if(prev){for(let i=0;i<prev.length;i++){let children=arr.slice(i*Number(p),(i+1)*Number(p));ck("prefix_consistency",children.every(x=>mod(x,q/p)===prev[i]));ck("one_nonzero_child",children.some(x=>x!==0n))}}
zs.push(zeros);prev=arr;
}trees.push({p:Number(p),K,zeros:zs});
}
function seq(p,a,v,n0){let Q=pp(p,v),S=ord(p)*pp(p,a)*2n,P=pp(p,v),R=0n,s=[0n];
for(let t=0;t<8;t++){let start=BigInt(n0)+S*BigInt(t),end=start+S;for(let r of [1,4,5,6]){let k0=mod(-BigInt(r)*inv(8n,P),P);for(let k=start+1n+mod(k0-start-1n,P);k<=end;k+=P){let u=(8n*k+BigInt(r))/P;if(u%p)R=mod(R+W[r]*inv(u,Q)*pow(16n,-k,Q),Q)}}s.push(R)}
return s}
function df(s,q){return s.slice(1).map((x,i)=>mod(x-s[i],q))}
let outside=0;
for(let p of [3n,5n,7n,11n])for(let a of [4,6,8])for(let n of [0,7,123]){
let v=Math.floor((5*a-1)/6),s=seq(p,a,v,n);for(let j=0;j<5;j++)s=df(s,pp(p,v));ck("low_quartic_exact",s.every(x=>!x));
v=a-1;s=seq(p,a,v,n);for(let j=0;j<5;j++)s=df(s,pp(p,v));if(s.some(x=>x!==0n))outside++;
}
function kick(n,p,l){let q=pp(p,l),A=0n;for(let r of [1,4,5,6]){let d=8n*n+BigInt(r),v=vp(d,p);if(v&&v<=l)A+=W[r]*pp(p,l-v)*inv(d/pp(p,v),pp(p,v))}return mod(A,q)}
for(let p of [3n,5n])for(let l=1;l<=3;l++){let P=pp(p,2*l),found=false;for(let n=0n;n<pp(p,l+1);n++){ck("kick_period",kick(n,p,l)===kick(n+P,p,l));if(kick(n,p,l)!==kick(n+P/p,p,l))found=true}ck("minimal_period_witness",found)}
let rails=[];
for(let P of [7,13,31,61,127]){let ps=[];for(let p=3;p<=P;p+=2){let ok=true;for(let k=2;k*k<=p;k++)if(p%k===0)ok=false;if(ok)ps.push(BigInt(p))}
let D=ps.reduce((d,p)=>lcm(d,ord(p)),1n),R=BigInt(P)**4n,L=D;
for(let p of ps){let t=vp(16n**ord(p)-1n,p)+vp(D,p),j=0,z=1n;while(z<R){z*=p;j++}let q=pp(p,t+j);L*=z;ck("adaptive_order",pow(16n,D*z,q)===1n&&pow(16n,D*z/p,q)!==1n);ck("adaptive_grid",R<=z&&z<p*R)}
rails.push({P,primes:ps.length,periodBits:L.toString(2).length});
}
return {checks:C,total:Object.values(C).reduce((a,b)=>a+b,0),trees,quartic_outside_cutoff_nonzero:outside,rails,scope:"Exact finite BigInt algebra. No asymptotic inference from check count."}
}
console.log(JSON.stringify(probe(),null,2));
