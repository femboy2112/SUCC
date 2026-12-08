// Run: node conductor_probe.js
function conductorProbe(){
 const ok=(x,s)=>{if(!x)throw Error(s)},abs=x=>x<0n?-x:x;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 const lcm=(a,b)=>a/gcd(a,b)*b,odd=a=>{while(a%2n===0n)a/=2n;return a};
 function bin(x,h){let c=1n;for(let k=1;k<=h;k++)c=c*BigInt(x-h+k)/BigInt(k);return c}
 function rangeL(x,h){let z=1n;for(let j=1;j<=h;j++)z=lcm(z,BigInt(x+j));return z}
 let general=0,filters=0,zero=0,positive=0,negative=0,fresh=0;
 for(const x of [0,1,7,8,31,64,137,512,1912])for(const h of [0,1,2,4,8,16,32,64,128]){
  ok(bin(x+h,h)*rangeL(0,h)%rangeL(x,h)===0n,"interval lcm divides binomial*lcm");general++;
 }
 let M=1n;for(let j=1n;j<=2048n;j++)M=lcm(M,odd(j));
 const P=[4n,0n,0n,-2n,-1n,-1n,0n,0n],Q=[0n,8n,4n,4n,0n,0n,-1n,0n],banks=[{name:"P",w:P,scale:1n,U:[0n]},{name:"Q",w:Q,scale:2n,U:[0n]}];
 for(let n=1;n<=256;n++)for(const s of banks){
  let z=0n;for(let i=0;i<8;i++)if(s.w[i]){const j=BigInt(8*(n-1)+i+1);ok(4n*M%j===0n,"support");z+=s.w[i]*(4n*M/j)}
  ok(z%(4n*s.scale)===0n,"2 integral");s.U.push(16n*s.U.at(-1)+z/(4n*s.scale))
 }
 const mul=(a,b)=>{const z=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)z[i+j]+=a[i]*b[j];return z};
 const diff=h=>{let a=Array(h+1).fill(0n);a[0]=-1n;a[h]=1n;return a};
 const as=[[1n],mul(diff(2),diff(2)),[2,4,6].map(diff).reduce(mul),[-16n,1n],mul([-16n,1n],diff(8)),[-15n,1n],[-(16n**8n),...Array(7).fill(0n),1n]];
 for(const s of banks)for(const n of [17,37,64,97,129,193,239])for(const a of as){
  const H=a.length-1,A=a.reduce((v,x,i)=>v+x*16n**BigInt(i),0n),v=a.reduce((v,x,i)=>v+x*s.U[n+i],0n),D=M/gcd(M,s.U[n]),R=M/gcd(M,v);let J=1n;
  for(let j=n+1;j<=n+H;j++)for(let k=0;k<8;k++)if(s.w[k])J=lcm(J,odd(BigInt(8*(j-1)+k+1)));
  ok(rangeL(8*n,8*H)%J===0n&&bin(8*(n+H),8*H)*rangeL(0,8*H)%J===0n,"fresh interval envelope");fresh++;
  if(A===0n){ok(J%R===0n,"annihilator den");zero++}else{const old=D/gcd(D,A);ok(old<=R*J&&R<=old*J,"old conductor bound");if(A>0n)positive++;else negative++}
  filters++;
 }
 return{general,filters,zero,nonzero:positive+negative,fresh}
}
console.log(JSON.stringify(conductorProbe(),null,2));
