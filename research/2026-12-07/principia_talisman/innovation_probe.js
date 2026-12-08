// Run: node innovation_probe.js
function innovationProbe(){
 const ck=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(x,m)=>((x%m)+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a}
 const lcm=(a,b)=>a/gcd(a,b)*b;
 function inv(a,m){let r=m,s=mod(a,m),x=0n,y=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ck(r===1n,"unit");return mod(x,m)}
 let D=1n;for(let a=1n;a<=8n*140n;a+=2n)D=lcm(D,a);
 const raw=[0n];let X=0n;
 for(let n=1;n<=140;n++){const t=BigInt(n),z=8n*(D/(8n*t-7n))-D/(2n*t-1n)-2n*(D/(8n*t-3n))-D/(4n*t-1n);ck(z%2n===0n,"odd force");X=mod(16n*X+z/2n,D);raw.push(X)}
 let decoder=0,virtualRejected=0,pairChecks=0,nearChecks=0,diagChecks=0;
 const rows=[];
 for(const B of [31,67])for(let j=0;j<=2;j++){
   const b=16,q=b**j,qq=b*q,depth=BigInt(b*qq),iv=inv(D,depth),obs=[];
   for(let n=B;n<2*B;n++){
     let A=depth*raw[n+1]/D,Y=depth*raw[n+1]%D;
     ck(A===mod(-Y*iv,depth),"complete cut word from one binary residue");decoder++;
     let a=Number(A/BigInt(qq)),v=Math.floor(Number(A%BigInt(qq))/b),c=Number(A%16n);
     ck(a===Number(16n*raw[n+1]/D)&&v===Number(BigInt(q)*(16n*raw[n+1]%D)/D),"typed first/inner/last digit");
     const y=16n*raw[n+1]%D;
     for(let z=0;z<b;z++){
       const integral=mod(y+BigInt(z)*D,16n)===0n;
       ck(integral===(z===a),"unique integral virtual predecessor");if(!integral)virtualRejected++;
     }
     obs.push({a,v,c});
   }
   let ep=0n,ef=0n,innovation=0n,near=0n,far=0n,diag=0n,R=Math.floor(B**0.25);
   for(let n=0;n<B;n++)for(let m=0;m<B;m++){
     const a=obs[n],z=obs[m],s=BigInt(b*Number(a.a===z.a)-1),same=a.v===z.v;
     if(same){ep+=s;if(a.c===z.c)ef+=s;const k=s*BigInt(b*Number(a.c===z.c)-1);innovation+=k;if(Math.abs(n-m)<=R)near+=k;else far+=k;if(n===m)diag+=k}
     pairChecks++;
   }
   ck(BigInt(b)*ef-ep===innovation&&innovation>=0n,"double centered innovation");ck(near+far===innovation&&abs(near)<=BigInt(B*(2*R+1)*(b-1)**2),"short lag budget");nearChecks++;
   ck(diag===BigInt(B*(b-1)**2),"innovation diagonal");diagChecks++;
   rows.push({B,j,q,near:String(near),far:String(far),innovation:String(innovation),display:Number(innovation)*q/B**2});
 }
 return{decoder,virtualRejected,pairChecks,nearChecks,diagChecks,rows};
}
console.log(JSON.stringify(innovationProbe(),null,2));
