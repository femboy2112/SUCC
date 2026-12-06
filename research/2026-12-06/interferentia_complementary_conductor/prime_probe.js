function primeProbe(){
 const abs=x=>x<0n?-x:x,mod=(a,p)=>(a%p+p)%p,ck=(x,s)=>{if(!x)throw Error(s)};
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
 const R=(a,b=1n)=>{const g=gcd(a,b);return[a/g,b/g]},add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
 function pow(a,n,p){let z=1n;a=mod(a,p);while(n){if(n&1n)z=z*a%p;a=a*a%p;n>>=1n}return z}
 const P=[8n,0n,0n,-4n,-2n,-2n,0n,0n],Q=[0n,8n,4n,4n,0n,0n,-1n,0n],w=[P,Q],prefix=[[R(0n)],[R(0n)]];
 let positive=0;for(let k=0;k<2;k++)for(let m=1;m<=128;m++){const z=add(prefix[k][m-1],R(w[k][(m-1)%8],2n*BigInt(m)*16n**BigInt(Math.ceil(m/8))));prefix[k].push(z);if(z[0]){ck(z[0]>0n,"positive prefix");positive++}}
 const prime=new Uint8Array(8193);prime.fill(1,2);for(let i=2;i*i<prime.length;i++)if(prime[i])for(let j=i*i;j<prime.length;j+=i)prime[j]=0;
 let checks=0;const rows=[];
 for(const n of [64,127,256,511,1024]){
  const canceled=[0,0],active=[0,0];let c=0;
  for(let q=7;q<=8*n;q++)if(prime[q]&&q*q>8*n){
    const p=BigInt(q),a=q%8,M=Math.floor(8*n/q),unit=x=>pow(x,p-2n,p);
    for(let k=0;k<2;k++){
      let residue=0n;
      for(let m=1;m<=M;m++){const t=Math.ceil(m*q/8),j=(m*q-1)%8;residue=mod(residue+w[k][j]*unit(2n*BigInt(m))*pow(16n,BigInt(n-t),p),p)}
      const target=prefix[(a===1||a===5)?k:1-k][M],sign=(a===1||a===5)?1n:-1n;
      ck(target&&target[1]%p!==0n,"prefix denominator");
      const ex=mod(sign*pow(16n,BigInt(n),p)*target[0]*unit(target[1]),p);ck(residue===ex,"Frobenius congruence");
      if(target[0]){active[k]++;if(ex===0n)canceled[k]++}checks++;c++;
    }
  }
  rows.push({n,checks:c,active,canceled})
 }
 return {positive,checks,rows};
}
console.log(JSON.stringify(primeProbe(),null,2));
