// Run with node residue_probe.js; direct four-pole source and exact congruence check.
function residueProbe(){
  const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a};
  const mod=(a,d)=>((a%d)+d)%d;
  const assert=(x,s)=>{if(!x)throw Error(s)};
  function add([a,b],[c,d]){const n=a*d+c*b,m=b*d,g=gcd(n,m);return [n/g,m/g]}
  function forcing(n){const t=BigInt(n);return [[4n,8n*t-7n],[-2n,8n*t-4n],[-1n,8n*t-3n],[-1n,8n*t-2n]].reduce(add,[0n,1n])}
  function isprime(l){for(let i=2;i*i<=l;i++)if(l%i===0)return false;return l>=2}
  function inv(a,p){let z=1n,e=p-2n;a=mod(a,p);assert(a!==0n,"unit");while(e){if(e&1n)z=z*a%p;a=a*a%p;e>>=1n}return z}
  const d=16,rows=[];
  for(const B of [256,1024]){
    const terms=Array.from({length:2*B+d},(_,i)=>forcing(i+1));let D=1n;for(const [a,q] of terms)D=D/gcd(D,q)*q;
    assert(D%2n===1n,"odd denominator");
    let u=0n;const us=[0n];for(const [a,q] of terms){u=mod(16n*u+a*(D/q),D);us.push(u)}
    for(const p of [1,4]){
      const N=B/p, vs=Array.from({length:N},(_,j)=>{const n=B+j*p;return mod(us[n+d]-us[n],D)});
      const births=new Map();
      for(let l=8*(B+d)+1;l<=8*(2*B-1+d)-7;l++){
        if(l%4!==1||!isprime(l)||(16n**BigInt(d)-1n)%BigInt(l)===0n)continue;
        const t=l%8===1?(l+7)/8:(l+3)/8,j=Math.ceil((t-d-B)/p);
        if(j>=0&&j<N&&!births.has(j))births.set(j,l)
      }
      const ends=[...new Set([0,N,...births.keys()])].sort((a,b)=>a-b),Lmax=Math.max(...ends.slice(1).map((v,i)=>v-ends[i])),H=2**Math.floor(Math.log2(N/Lmax));
      for(const K of [H,N]){
        let c=0,checked=0,checkedBeyondFirst=0,zeroCount=0,pairsExamined=0;
        for(let block=0;block<ends.length-1;block++){
          const j0=ends[block],j1=ends[block+1],l=births.get(j0);if(!l)continue;
          const ell=BigInt(l),q=D/ell;
          assert(D%ell===0n&&q%ell!==0n,"birth valuation one");
          const qi=inv(q,ell);
          for(let n=j0;n<j1;n++){
            const alpha=mod(vs[n]*qi,ell);assert(alpha!==0n,"nonzero current residue");
            let cp=0,cm=0,mp=0n,mm=0n;
            for(let i=0;i<j0;i++){
              assert(vs[i]%ell===0n,"zero previous residue");
              let t=mod(vs[n]-vs[i],D);if(2n*t>D)t-=D;
              assert(t!==0n&&BigInt(K)*(t<0n?-t:t)!==D,"strict boundary");
              pairsExamined++;
              if(BigInt(K)*(t<0n?-t:t)<D){
                const v=D-BigInt(K)*(t<0n?-t:t);if(t>0n){cp++;mp+=v}else{cm++;mm+=v}
              }
            }
            const coeff=mod(BigInt(K)*alpha,ell),ci=inv(coeff,ell);
            const rp=mod(-mp*qi*ci,ell),rm=mod(mm*qi*ci,ell);
            assert(rp===BigInt(cp)&&rm===BigInt(cm),"PI-6 residue recovery");
            assert(BigInt(j0)<ell,"unique representatives");
            c+=2*(cp+cm);checked+=2;if(n>j0)checkedBeyondFirst+=2;if(cp===0)zeroCount++;if(cm===0)zeroCount++;
          }
        }
        rows.push({B,p,K,N,Lmax,cross:c,checked,checkedBeyondFirst,zeroCount,pairsExamined});
      }
    }
  }
  return {method:"Four-pole Fraction-style addition, direct common-denominator recurrence, brute centered pair walk and Fermat residue inversion",rows};
}
console.log(JSON.stringify(residueProbe(),null,2));
