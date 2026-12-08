// Run: node independent.js; direct rational and prime-primary route.
function harmonicReplay(){
 const assert=(x,s)=>{if(!x)throw Error(s)},mod=(x,m)=>((x%m)+m)%m,ceil=(a,b)=>(a+b-1n)/b;
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
 const floor=(a,b)=>a>=0n?a/b:-ceil(-a,b);
 function add([a,b],[c,d]){let x=a*d+c*b,y=b*d,g=gcd(x,y);return [x/g,y/g]}
 function r(n){const t=BigInt(n);return [[4n,8n*t-7n],[-2n,8n*t-4n],[-1n,8n*t-3n],[-1n,8n*t-2n]].reduce(add,[0n,1n])}
 function prime(n){if(n<2)return false;for(let i=2;i*i<=n;i++)if(n%i===0)return false;return true}
 function inv(a,p){a=mod(a,p);assert(a!==0n,"unit");let n=p-2n,z=1n;while(n){if(n&1n)z=z*a%p;a=a*a%p;n>>=1n}return z}
 const rows=[],d=16,mult=16n**16n,J=24,R=16n**24n;
 for(const B of [259,1027]){
   const end=2*B+d+J+1,terms=Array.from({length:end},(_,i)=>r(i+1));let D=1n;
   for(const [a,b] of terms)D=D/gcd(D,b)*b;
   let u=0n;const us=[0n],rs=[0n];
   for(const [a,b] of terms){const z=a*(D/b);rs.push(z);u=mod(16n*u+z,D);us.push(u)}
   for(const p of [1,4]){
     const n0=B+(p-B%p)%p,ns=[];for(let n=n0;n<2*B;n+=p)ns.push(n);
     const N=ns.length,b=16**p,births=new Map;
     for(let l=8*(B+d)+1;l<=8*(2*B-1+d)-7;l++){if(l%4!==1||!prime(l)||(mult-1n)%BigInt(l)===0n)continue;const t=l%8===1?(l+7)/8:(l+3)/8,j=Math.ceil((t-d-n0)/p);if(j>=0&&j<N&&!births.has(j))births.set(j,l)}
     const e=[...new Set([0,N,...births.keys()])].sort((a,b)=>a-b),M=Math.max(...e.slice(1).map((x,i)=>x-e[i]));let H=1;while(2*H*M<=N)H*=2;
     let m=1;while(b**m<2*H)m++;const Q=BigInt(b**m),vs=[],words=[];
     for(const n of ns){
       const v=mod(us[n+d]-us[n],D);vs.push(v);
       let tail=0n;for(let j=1;j<=J;j++)tail+=(rs[n+j]-rs[n+d+j])*16n**BigInt(J-j);
       const width=ceil(rs[n+J+1],15n);assert(tail>0n&&width>0n,"signed positive tail");
       const lo=floor(Q*(v*R-tail-width),D*R),hi=floor(Q*(v*R-tail),D*R);assert(lo===hi,"completed cell floor");words.push(Number(mod(lo,Q)))
     }
     const cs=[],signs=[],hist={};let residueChecks=0,pairVisits=0;
     for(let j=0;j<e.length-1;j++){
       const l=e[j],h=e[j+1],q=births.get(l);
       // D includes later source terms for the independent tail calculation. This may include a
       // second occurrence of q if q is close to the lower end. Recover primary residues from
       // reduced fractions, rather than assuming the oversized common denominator is squarefree.
       for(let n=l;n<h;n++){
         let cp=0,cm=0,mp=0n,mm=0n;
         for(let i=0;i<l;i++){
           let t=mod(vs[n]-vs[i],D);if(2n*t>D)t-=D;
           assert(t!==0n&&BigInt(H)*(t<0n?-t:t)!==D,"source cross-pair strictness");
           if(BigInt(H)*(t<0n?-t:t)<D){if(t>0n){cp++;mp+=D-BigInt(H)*t}else{cm++;mm+=D+BigInt(H)*t}}
           pairVisits++
         }
         if(q){
           const ell=BigInt(q);let pow=1n,den=D;while(den%ell===0n){den/=ell;pow*=ell}
           assert(pow>=ell,"birth denominator");
           const pr=v=>{assert(v%(pow/ell)===0n,"at most simple pole in actual time range");return mod(v/(pow/ell)*inv(den,ell),ell)};
           const alpha=pr(vs[n]);assert(alpha!==0n&&l<q,"fresh primary component");
           for(let i=0;i<l;i++)assert(pr(vs[i])===0n,"earlier primary component");
           const ci=inv(BigInt(H)*alpha,ell);
           assert(mod(-pr(mp)*ci,ell)===BigInt(cp)&&mod(pr(mm)*ci,ell)===BigInt(cm),"two signed residue counts");
           residueChecks+=2
         }else assert(l===0,"only prefix can lack birth");
         cs.push(cp+cm);signs.push([cp,cm]);hist[cp+cm]=(hist[cp+cm]||0)+1;
       }
     }
     const occ={};for(const w of words)occ[w]=(occ[w]||0)+1;
     rows.push({B,p,N,H,M,m,Q:Number(Q),counts:cs,signs,cross:2*cs.reduce((s,c)=>s+c,0),hist,wordHistogram:occ,residueChecks,pairVisits});
   }
 }
 return {method:"Independent four-pole rational recurrence, signed local return tails, centered brute-force pairs, actual primary residues",rows}
}
console.log(JSON.stringify(harmonicReplay(),null,2));
