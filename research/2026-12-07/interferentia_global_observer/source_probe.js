// Run: node source_probe.js. Exact original and null source, signed formal lag identities.
function sourceProbe(){
 const ck=(v,s)=>{if(!v)throw Error(s)},abs=x=>x<0n?-x:x,mod=(x,m)=>((x%m)+m)%m;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
 const lcm=(a,b)=>a/gcd(a,b)*b,ceil=(a,b)=>(a+b-1n)/b,floor=(a,b)=>a>=0n?a/b:-ceil(-a,b);
 function inv(a,m){let r=m,s=mod(a,m),x=0n,y=1n;while(s){const q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y]}ck(r===1n,"unit");return mod(x,m)}
 const W=[4n,0n,0n,-2n,-1n,-1n,0n,0n],Z=[8n,-8n,-4n,-8n,-2n,-2n,1n,0n],d=16,beta=16n**4n,Bs=[67,131,259],M=600;
 const pw=Array.from({length:M+80},(_,i)=>16n**BigInt(i));let L=1n;
 for(let a=1n;a<=8n*BigInt(M+1);a++)L=lcm(L,a);
 function force(w,n){let z=0n;for(let j=0;j<8;j++)if(w[j])z+=w[j]*(L/BigInt(8*(n-1)+j+1));return z}
 const u=[0n],v=[0n],f=[0n],g=[0n];for(let n=1;n<=M+1;n++){f.push(force(W,n));g.push(force(Z,n));u.push(16n*u.at(-1)+f[n]);v.push(16n*v.at(-1)+g[n]);}
 const DP=n=>u[n+d]-u[n],DZ=n=>v[n+d]-v[n],den=16n*L,T=15n*pw[M]*den,C=pw[d]-1n;
 const scale=15n*pw[M],sample=(B)=>Array.from({length:B},(_,i)=>B+i).filter(n=>n%4===0);
 function polyAdd(m,x,c){x=mod(x,T).toString();let y=(m.get(x)||0n)+c;if(y===0n)m.delete(x);else m.set(x,y)}
 function same(a,b){return a.size===b.size&&[...a].every(([x,c])=>b.get(x)===c)}
 let replay=0,comm=0,marker=0,temporal=0,binChecks=0,pairChecks=0,ladder=0,shiftChecks=0,intervalChecks=0;
 const rows=[];
 for(const B of Bs){
   const Bn=BigInt(B),bn2=Bn*Bn;
   let ell=0;while(pw[ell+4]<=bn2)ell+=4;const Q=pw[ell],ns=sample(B),N=ns.length,Jmax=Math.max(1,Math.floor(B/(1+Math.floor(Math.log2(B)))**2));
   const xi=n=>bn2*DZ(n),H=(n,j)=>16n*Q*DP(n)+BigInt(j)*xi(n),S=n=>DP(n+ell);
   // coarse exact empirical selection, not claimed to be the expensive all-rank minimizer
   function score(j){const m=new Map();for(const n of ns){const a=Number(floor(4n*mod(S(n),L),L)),z=Number(floor(16n*mod(BigInt(j)*xi(n),den),den)),k=`${n%36}/${a}`;if(!m.has(k))m.set(k,Array(16).fill(0));m.get(k)[z]++}let err=0;for(const a of m.values()){const t=a.reduce((s,v)=>s+v,0);for(const z of a)err+=Math.abs(16*z-t)}return err}
   let jsel=1,sc=score(1);for(let j=2;j<=Jmax;j++){let s=score(j);if(s<sc){sc=s;jsel=j}}
   let applied={16:[0,0,0,0],256:[0,0,0,0]},pairs={16:0,256:0},firstSkipped=null;
   for(const n of ns){
     ck(7n*xi(n)>=-den&&40n*xi(n)<=-den,"marker negative arc");marker++;
     for(const j of [0,1,-1,jsel]){
       let rp=0n,rz=0n;for(let a=1;a<=ell;a++){rp+=pw[ell-a]*(f[n+d+a]-f[n+a]);rz+=pw[ell-a]*(g[n+d+a]-g[n+a]);}
       const kh=16n*rp*Q+BigInt(j)*bn2*rz;
       ck(Q*H(n,j)+kh===16n*Q*DP(n+ell)+BigInt(j)*bn2*DZ(n+ell),"scaled signed replay");
       // H + correction uses denominator 16 L Q; the term on the right is delayed W there.
       replay++;
     }
     for(const h of [1n,-1n,3n]){const a=16n*h*Q*DP(n),lhs=new Map(),rhs=new Map();for(const [x,c]of [[a,2n],[a+xi(n),-1n],[a-xi(n),-1n]])polyAdd(lhs,x*scale,c);for(const [z,c]of [[0n,2n],[xi(n),-1n],[-xi(n),-1n]])polyAdd(rhs,(a+z)*scale,c);ck(same(lhs,rhs),"formal symmetric commutator");comm++}
     const Rlo=15n*16n*C*pw[n+ell]*u[M],err=d=>16n*C*pw[d+ell]*f[M+1];
     // exact interval comparison for delayed normalized phases and smooth marker
     for(let t=0;t<=3;t++){
       const nn=n+4*t,bt=beta**BigInt(t),a=H(nn,jsel),dr=xi(nn)-xi(n);
       ck(abs(dr)*4n*Bn<=BigInt(4*t)*den,"marker Lipschitz");shiftChecks++;
       const unwrapped=a*scale-bt*Rlo-BigInt(jsel)*xi(n)*scale,tail=err(nn);
       // |H_t-beta^t S*-j xi| <= dQ/B^3 + j t/B. Lower endpoint exact.
       const rhsNum=BigInt(d)*Q+BigInt(jsel*t)*bn2;
       ck((abs(unwrapped)+tail)*Bn**3n<=rhsNum*T,"certified moving phase transport");temporal++;
       const rawdiff=a-16n*bt*S(n)-BigInt(jsel)*xi(n);
       for(const q0 of [16,256]){
         const q=BigInt(q0);if(abs(rawdiff)*q>=den){if(!firstSkipped)firstSkipped={n,t,q:q0};continue}
         const A=floor(q*mod(S(n),L),L),mm=floor(q*mod(BigInt(jsel)*xi(n),den),den);
         const B_t=floor(q*mod(a,den),den);
         const ar=mod(q*mod(S(n),L),L),mr=mod(q*mod(BigInt(jsel)*xi(n),den),den);
         const c=floor(16n*bt*ar+mr+q*rawdiff,den);
         ck(c>=-1n&&c<=bt+1n&&B_t===mod(bt*A+mm+c,q),"exact finite carry support");binChecks++;applied[q0][t]++;
         if(t===1&&abs(H(n,jsel)-16n*S(n)-BigInt(jsel)*xi(n))*q<den){
           const a0=H(n,jsel),diff0=a0-16n*S(n)-BigInt(jsel)*xi(n),B0=floor(q*mod(a0,den),den),c0=floor(16n*ar+mr+q*diff0,den);
           // beta = 0 mod q for both declared q; inverse of beta-1 is -1.
           const rec=mod((B_t-B0-c+c0)*inv(beta-1n,q),q);
           ck(rec===A&&mod(B0-rec-c0,q)===mm,"pair inverse with paid carries");pairChecks++;pairs[q0]++;
         }
       }
     }
     // original completed interval width and raw tail; enough for fixed-word checks
     const lo=Rlo,hi=lo+err(n),raw=16n*S(n)*scale;
     ck(hi<=raw&&(raw-lo)*Bn**3n<=BigInt(d)*T,"signed original return enclosure");intervalChecks++;
   }
   for(const h of [1n,2n])for(const K of [2,3,4]){
     const direct=new Map(),grouped=new Map();
     for(const n of ns){
       const S0=15n*16n*C*pw[n+ell]*u[M],X=xi(n)*scale;
       for(const [z,c]of [[0n,2n],[X,-1n],[-X,-1n]]){
         for(let i=0;i<K;i++)for(let j=0;j<K;j++)polyAdd(direct,h*(beta**BigInt(i)-beta**BigInt(j))*S0+z,c);
         polyAdd(grouped,z,BigInt(K)*c);
         for(let r=1;r<K;r++)for(let j=0;j<K-r;j++){
           const k=h*beta**BigInt(j)*(beta**BigInt(r)-1n);
           polyAdd(grouped,k*S0+z,c);polyAdd(grouped,-k*S0+z,c);
         }
       }
     }
     ck(same(direct,grouped),"exact signed weighted lag ladder");ladder++;
   }
   rows.push({B,N,ell,Q:String(Q),Jmax,jsel,coarseTVNumerator:sc,coarseTVDenominator:32*N,applied,pairs,firstSkipped});
 }
 return {sourceTerms:M,commonDenominatorBits:L.toString(2).length,replay,comm,marker,temporal,binChecks,pairChecks,ladder,shiftChecks,intervalChecks,rows};
}
console.log(JSON.stringify(sourceProbe(),null,2));
