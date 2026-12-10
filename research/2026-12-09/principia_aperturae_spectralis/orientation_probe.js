"use strict";
function spectralProbe(){
 const assert=(x,m)=>{if(!x)throw Error(m)},mod=(a,m)=>(a%m+m)%m;
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a||1n},Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}const d=gcd(a,b);return [a/d,b/d]},add=(a,b)=>Q(a[0]*b[1]+a[1]*b[0],a[1]*b[1]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),neg=a=>[-a[0],a[1]],eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const inv=(a,m)=>{if(m===1n)return 0n;let b=m,x=1n,y=0n;a=mod(a,m);while(b){const q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}assert(a===1n,"unit");return mod(x,m)},pow=(a,n,m)=>{let r=1n;for(a=mod(a,m);n;n>>=1n,a=a*a%m)if(n&1n)r=r*a%m;return r},v2=a=>{if(!a)return Infinity;let v=0;while(a%2n===0n){a/=2n;v++}return v},red=(a,m)=>mod(a[0]*inv(a[1],m),m);
 const poly=(x,c)=>c.reduce((s,a)=>s*x+BigInt(a),0n);
 const gp=x=>Q(15n*poly(x,[120,-89,16]),(2n*x-1n)*(4n*x-1n)*(8n*x-7n)*(8n*x-3n));
 const gm=x=>Q(-15n*poly(x,[480,-628,229,-16]),(2n*x-1n)*(4n*x-3n)*(8n*x-5n)*(8n*x-1n));
 const D=(x,M)=>{let s=0n;for(let j=0n,b=1n;b<M;j++,b*=16n)s=mod(s+b*(red(gp(x-j),M)+red(gm(x-j),M)),M);return s};
 const plus=[Q(0)],minus=[Q(0)],backP=[Q(0)],backM=[Q(0)];let alpha=0,recip=0,pair=0,bit=0,fold=0,guard=0;
 for(let K=1;K<=24;K++){const B=16n**BigInt(K);plus.push(add(plus[K-1],mul(gp(BigInt(K)),Q(1,B))));minus.push(add(minus[K-1],mul(gm(BigInt(K)),Q(1,B))));backP.push(add(backP[K-1],neg(mul(gp(BigInt(1-K)),Q(B/16n)))));backM.push(add(backM[K-1],neg(mul(gm(BigInt(1-K)),Q(B/16n)))));for(const [f,b]of [[plus,backP],[minus,backM]]){assert(v2(f[K][0])-v2(f[K][1])===v2(BigInt(K))-4*K,"forward depth");assert(v2(b[K][0])-v2(b[K][1])===v2(BigInt(K))+4*K,"backward depth");alpha+=2;}}
 for(let K=2;K<=24;K++)for(const [f,b,r0]of [[plus,backP,1],[minus,backM,3]])for(const h of [1,3,4])for(const k of [-2,0,1]){
  const j=Math.floor(K/3),z=mul(Q(16n**BigInt(j)),add(mul(Q(h),f[K]),mul(Q(k),b[K]))),[a,d]=z,r=v2(d);assert(r===4*(K-j)-v2(BigInt(K))-v2(BigInt(h)),"conductor");guard++;if(r<5)continue;
  const v=r-2,P=2n**BigInt(r),o=d/P,N=2n**BigInt(2*v+5),T=2n**BigInt(v+6);
  for(const l of [1n,3n]){const u=BigInt(r0)+(2n**BigInt(v))*l;const x=mod(u+P*mod((1n-u)*inv(P,o),o),d),y=mod(x+d/2n,d);assert(gcd(x,d)===1n&&gcd(y,d)===1n,"paired units");assert(mod(inv(y,d)-inv(x,d),d)===d/2n,"reciprocal pair");assert(mod(a*(inv(y,d)-inv(x,d)),d)===d/2n,"phase sign");pair+=3;
   const dx=x-BigInt(r0),dy=y-BigInt(r0);assert(v2(dx)===v&&v2(dy)===v,"same annulus");assert(D(dx,N)===D(dy,N),"same neutral");assert(mod(D(dx-2n,T)-D(dy-2n,T),T)===T/2n,"past bit");bit+=3;
  }
  // exact reciprocity for actual primes larger than all short addresses
  for(const p of [211n,223n,227n,229n,233n,239n]){if(p<=8n*BigInt(K)||gcd(p,d)!==1n)continue;const res=red(z,p),k0=mod(-a*inv(p,d),d);assert(mod(res*d-a-k0*p,p*d)===0n,"reciprocity");recip++;}
 }
 // literal native long-clock pulses at N=Kp (positive and negative rail), independent of reduced short sources.
 const lanes=[[7n,60n],[4n,-30n],[3n,-15n],[2n,-15n]];
 for(const p of [101n,103n,107n,109n,113n,127n,131n,137n])for(let K=1;K<=10;K++){let u=0n,v=0n;const N=BigInt(K)*p;
  for(let n=1n;n<=N;n++)for(const [j,c]of lanes){const a=8n*n-j;if(a%p===0n){assert(a%(p*p)!==0n,"depth");u=mod(u+c*inv(a/p,p)*inv(pow(16n,n,p),p),p)}}
  for(let n=-N+1n;n<=0n;n++)for(const [j,c]of lanes){const a=8n*n-j;if(a%p===0n){assert(a%(p*p)!==0n,"depth");v=mod(v-c*inv(a/p,p)*pow(16n,-n,p),p)}}
  const f=p%4n===1n?plus:minus,b=p%4n===1n?backP:backM;assert(u===red(f[K],p)&&v===red(b[K],p),"literal bilateral fold");fold+=2;
 }
 return {alpha,guard,recip,pair,bit,fold,scope:"Exact rational/modular arithmetic. No empirical GRH or asymptotic test; inherited PT-04 analytic germ."}
}
console.log(JSON.stringify(spectralProbe(),null,2));
