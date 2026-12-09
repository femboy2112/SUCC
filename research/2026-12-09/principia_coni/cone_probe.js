// Execute with node cone_probe.js
console.log(JSON.stringify((function coneProbe(){
 const ok=(x,s)=>{if(!x)throw Error(s)}, abs=x=>x<0n?-x:x, gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}, lcm=(a,b)=>a/gcd(a,b)*b,mod=(x,m)=>(x%m+m)%m;
 function inv(x,m){let r=m,s=mod(x,m),t=0n,u=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[t,u]=[u,t-q*u]}ok(r===1n,"unit");return mod(t,m)}
 function f(n,sg,M){n=BigInt(n);let N,D;if(sg===1){N=15n*(120n*n*n-89n*n+16n);D=(2n*n-1n)*(4n*n-1n)*(8n*n-7n)*(8n*n-3n)}else{N=-15n*(480n*n*n*n-628n*n*n+229n*n-16n);D=(2n*n-1n)*(4n*n-3n)*(8n*n-5n)*(8n*n-1n)}return mod(N*inv(D,M),M)}
 const counts={sourceSteps:0,screenVertices:0,causalUpdates:0,characteristicPlaquettes:0,anchorReadouts:0,screenMutationChecks:0,binomialDivisibility:0,crtScreenRoundtrips:0,conductorCoverage:0,normalizedProjectionChecks:0,ramanujanChecks:0,divisorRegroupings:0},rows=[];
 for(const k of [5,9,17,25]){
  const M=1n<<BigInt(k),R={};for(const sg of [1,-1]){let V=new Map([[0,0n]]);for(let n=-64;n<=64;n++){let x=0n;for(let j=0;j<Math.ceil(k/4);j++)x+=16n**BigInt(j)*f(n-j,sg,M);V.set(n,mod(x,M));}
   for(let n=-63;n<=64;n++){ok(mod(16n*V.get(n-1)+f(n,sg,M),M)===V.get(n),"native source");counts.sourceSteps++}R[sg]=V;
  }
  for(const o of [-12,0,13])for(const T of [1,3,8,16]){
   const screen=new Map();for(let x=-T;x<=T;x++){screen.set(x,[R[1].get(o+x),R[-1].get(o-x)]);counts.screenVertices++}
   const G=(t,x)=>{const a=screen.get(x+t),b=screen.get(x-t);return [a[0],b[1]]};
   const phi=(t,x)=>{let [a,b]=G(t,x);return mod(a+b,M)};
   for(let t=-T;t<=T;t++)for(let x=-T+Math.abs(t);x<=T-Math.abs(t);x++){
    let [a,b]=G(t,x);ok(a===R[1].get(o+t+x)&&b===R[-1].get(o+t-x),"screen reconstruct");counts.causalUpdates++;
    if(x===0){ok(phi(t,0)===mod(R[1].get(o+t)+R[-1].get(o+t),M),"central neutral");counts.anchorReadouts++}
    if(Math.abs(t+2)+Math.abs(x)<=T&&Math.abs(t+1)+Math.abs(x+1)<=T&&Math.abs(t+1)+Math.abs(x-1)<=T){ok(mod(phi(t+2,x)+phi(t,x)-phi(t+1,x-1)-phi(t+1,x+1),M)===0n,"wave plaquette");counts.characteristicPlaquettes++}
   }
   // Two general compatible wave-model Cauchy states with identical central data but different incoming left arm at x=T.
   const before=G(T,0)[0],center=G(0,0)[0];let S=screen.get(T);screen.set(T,[mod(S[0]+1n,M),S[1]]);
   ok(G(0,0)[0]===center&&G(T,0)[0]===mod(before+1n,M),"point-only blind control");counts.screenMutationChecks++;
  }
 }
 let L=1n,choose=1n;for(let n=1;n<=256;n++){
  L=lcm(lcm(L,BigInt(2*n-1)),BigInt(2*n));choose=choose*BigInt(2*n)*BigInt(2*n-1)/(BigInt(n)*BigInt(n));ok(L%choose===0n,"LCM binomial lower bound");counts.binomialDivisibility++;
 }
 for(let N=2;N<=32;N++){
   let L=1n;for(let m=1;m<=N;m++)L=lcm(L,BigInt(m));for(let x of [0n,1n,L/3n,L-1n]){let r=0n,q=1n;for(let m=1;m<=N;m++){let M=BigInt(m),a=x%M,d=gcd(q,M);ok(mod(a-r,d)===0n,"CRT consistency");let u=M/d;if(u>1n){r+=q*mod((a-r)/d*inv(q/d,u),u);q*=u;r=mod(r,q)}counts.conductorCoverage++}ok(q===L&&r===x,"screen CRT");counts.crtScreenRoundtrips++}
 }
 function mu(n){let z=1;for(let p=2;p*p<=n;p++)if(n%p===0){n/=p;if(n%p===0)return 0;z=-z}return n>1?-z:z}
 for(const B of [17,32,63,128])for(const tape of [Array(B).fill(1),Array.from({length:B},(_,i)=>i%2===0?1:-1),Array.from({length:B},(_,i)=>((i*i*17+19*i+3)%23)<11?-1:1)]){
  const L=Array.from({length:B},(_,i)=>i+1).reduce((x,y)=>lcm(x,BigInt(y)),1n),corr=Array(B).fill(0n),P=[],R=[];
  for(let d=0;d<B;d++)for(let t=0;t<B-d;t++)corr[d]+=BigInt(tape[t]*tape[t+d]);
  for(let m=1;m<=B;m++){
   let s=Array(m).fill(0n),n=Array(m).fill(0n);
   for(let t=0;t<B;t++){s[t%m]+=BigInt(tape[t]);n[t%m]++}
   let v=BigInt(m)*s.reduce((a,x)=>a+x*x,0n);P[m]=v;let r=v;for(let d=1;d<m;d++)if(m%d===0)r-=R[d];R[m]=r;ok(r>=0n,"primitive frequency power");
   let W=1n;for(let a of n)W=lcm(W,a);let c=s.reduce((a,x,i)=>a+x*x*(W/n[i]),0n);
   ok(abs(c*BigInt(B)-v*W)<=BigInt(m)*c,"projection vs Parseval");counts.normalizedProjectionChecks++;
   let z=0n;for(let d=1;d<=m;d++)if(m%d===0){let w=BigInt(d*mu(m/d));for(let lag=0;lag<B;lag+=d){z+=w*corr[lag]*(lag===0?1n:2n);counts.ramanujanChecks++}}ok(z===r,"Ramanujan autocorrelation oracle");
  }
  for(let k of [1,2,3]){let A=0n,C=0n;for(let m=1;m<=B;m++){let w=(L/BigInt(m))**BigInt(k);A+=w*P[m];for(let d=1;d<=m;d++)if(m%d===0)C+=w*R[d]}ok(A===C,"Dirichlet regrouping");counts.divisorRegroupings++}
  rows.push({B,primitiveDC:R[1].toString(),primitiveParity:R[2].toString()});
 }
 return {counts,rows,notes:"All integer assertions exact. Modular rail is fixed native source/companion continuation. Point mutation is a countermodel within the larger wave Cauchy-data family, not a second authentic rail. No simulated physical geometry or normality inference."}
})(),null,2));
