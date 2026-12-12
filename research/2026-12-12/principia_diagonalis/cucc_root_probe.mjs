// Exact integer CUCC root lattice and gate projection regression.
function cuccRootProbe(){
 const ck=(p,m)=>{if(!p)throw Error(m)};
 const L=[1,-1,0,-1,1,0],R=[0,-1,1,0,1,-1],u=[1,0,-1,-1,0,1],v=[1,-2,1,-1,2,-1];
 const add=(x,y)=>x.map((a,i)=>a+y[i]),mul=(c,x)=>x.map(a=>c*a),eq=(x,y)=>x.every((a,i)=>a===y[i]),dot=(x,y)=>x.reduce((z,a,i)=>z+a*y[i],0);
 const perm=[0,3,1,4,2,5],U=x=>{let y=Array(6).fill(0);for(let j=0;j<6;j++)y[perm[j]]=x[j];return y};
 const J=x=>x.slice().reverse();
 const zeroSum=x=>x.slice(0,3).reduce((s,a)=>s+a,0)===0&&x.slice(3).reduce((s,a)=>s+a,0)===0&&x.slice(0,3).every((a,i)=>a+x[i+3]===0);
 const project6=x=>{let rows=[x[0]+x[1]+x[2],x[3]+x[4]+x[5]],cols=[x[0]+x[3],x[1]+x[4],x[2]+x[5]],s=rows[0]+rows[1];return x.map((a,i)=>6*a-2*rows[Math.floor(i/3)]-3*cols[i%3]+s)};
 const coordinate=x=>[x[0]-x[2],x[1]-x[2]];
 const norm=([a,b])=>a*a-a*b+b*b;
 const ringmul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c-b*d];
 ck(eq(add(L,mul(-1,R)),u)&&eq(add(L,R),v),"birth basis");
 ck(eq(add(v,mul(-1,u)),mul(2,R)),"difference");
 ck(eq(J(L),mul(-1,R))&&eq(J(R),mul(-1,L)),"reflection");
 ck(dot(L,L)===4&&dot(R,R)===4&&dot(L,R)===2,"Gram");
 ck(dot(L,U(L))===1&&dot(R,U(R))===1&&dot(L,U(R))===0&&dot(R,U(L))===0,"dual gate");
 const support=[0,4,2,3,1,5];
 let activation=[];
 for(let N=0;N<=6;N++)activation.push([N,[L,R].map(x=>x.every((a,i)=>!a||support.slice(0,N).includes(i)))]);
 ck(activation[5][1][0]&&!activation[5][1][1]&&activation[6][1].every(Boolean),"birth order");
 let checks=0,roots=0,imageChecks=0;
 for(let m=-24;m<=24;m++)for(let n=-24;n<=24;n++){
  const x=add(mul(m,L),mul(n,R));
  ck(zeroSum(x)&&dot(x,x)===4*(m*m+m*n+n*n),"Eisenstein norm");
  const z=coordinate(x);
  ck(eq(z,ringmul([1,-1],[m,-n]))&&4*norm(z)===3*dot(x,x),"ideal chart");
  const y=add(mul(2*m-n,L),mul(-m+2*n,R));
  ck(eq(project6(U(x)),y),"Cartan compression");
  ck((2*m-n-(-m+2*n))%3===0,"index 3");
  ck(eq(U(U(U(U(x)))),x),"four turn");
  if(m||n)ck(dot(x,x)>=4,"minimum");if(dot(x,x)===4)roots++;
  checks++;
  const a=m,b=n;
  if((a-b)%3===0){
   const j=(2*a+b)/3,k=(a+2*b)/3;
   ck(Number.isInteger(j)&&Number.isInteger(k)&&2*j-k===a&&-j+2*k===b,"image converse");
  }else ck(!Number.isInteger((2*a+b)/3),"image exclusion");
  imageChecks++;
 }
 ck(roots===6,"six roots");
 let sector=[];
 for(let x of [L,R,mul(2,R)]){
  const y=U(x),rel=project6(y),rows=[y[0]+y[1]+y[2],y[3]+y[4]+y[5]],cols=[y[0]+y[3],y[1]+y[4],y[2]+y[5]];
  const total=dot(x,x);
  ck(rows.reduce((s,a)=>s+a*a,0)===2*total,"binary fraction");
  ck(2*cols.reduce((s,a)=>s+a*a,0)===total,"ternary fraction");
  ck(dot(rel,rel)===3*total,"relative fraction");
  sector.push({source:x,output:y,relativeNumerator:rel,exactSquaredNormFractions:["2/3","1/4","1/12"]});
 }
 return {checks,imageChecks,roots,activation,sector};
}
console.log(JSON.stringify(cuccRootProbe(),null,2));
