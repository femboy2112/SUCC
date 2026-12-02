"use strict";
// Exact finite diagnostic; not an asymptotic or source authentication proof.
function run() {
  let finite=0, pairs=0, lin=0, order=0, memory=0, hodge=0, portfolios=0, integer=0;
  function check(v,msg){if(!v)throw new Error(msg);}
  function range(n){return Array.from({length:n},(_,i)=>i);}
  function canon(sigs){const m=new Map();return sigs.map(s=>{const k=JSON.stringify(s);if(!m.has(k))m.set(k,m.size);return m.get(k);});}
  function same(a,b){return a.every((v,i)=>v===b[i]);}
  function next(c,ts){return canon(c.map((v,i)=>[v,...ts.map(t=>c[t[i]])]));}
  const maps=range(27).map(i=>range(3).map(j=>Math.floor(i/3**j)%3));
  for(const a of maps)for(const b of maps)for(let mask=0;mask<8;mask++){
    const ts=[a,b], q=range(3).map(j=>(mask>>j)&1);
    let c=canon(q), bound=3-new Set(q).size;
    for(let n=0;n<bound;n++)c=next(c,ts);
    check(same(c,next(c,ts)),"plateau");
    for(let x=0;x<3;x++)for(let y=0;y<3;y++){
      const todo=[[x,y]],seen=new Set();let sep=false;
      for(let i=0;i<todo.length;i++){let [u,v]=todo[i],k=3*u+v;if(seen.has(k))continue;seen.add(k);if(q[u]!==q[v]){sep=true;break;}for(const t of ts)todo.push([t[u],t[v]]);}
      check((c[x]!==c[y])===sep,"pair witness");pairs++;
    }
    finite++;
  }
  function row(r,m){return ((r&1)?m[0]:0)^((r&2)?m[1]:0);}
  function dot(a,b){let c=a&b;return (c^(c>>1))&1;}
  function basis(rows){const bs=[0,0];for(let r of rows){for(let i=1;i>=0;i--)if((r>>i)&1){if(bs[i])r^=bs[i];else{bs[i]=r;break;}}}return bs.filter(x=>x);}
  function span(rows){let W=[0];for(const r of basis(rows))W=W.concat(W.map(x=>x^r));return W.sort((a,b)=>a-b);}
  function closure(rows,ts){let S=span(rows);for(let n=0;n<3;n++){let T=span([...S,...S.flatMap(r=>ts.map(t=>row(r,t)))]);if(same(S,T))return S;S=T;}throw Error("linear closure");}
  const mats=range(16).map(i=>[i&3,i>>2]);
  for(const a of mats)for(const b of mats)for(let p=0;p<4;p++){
    const K=span([p]), N=range(4).filter(x=>K.every(r=>dot(r,x)===0));
    const comm=r=>row(row(r,a),b)^row(row(r,b),a);
    const l=comm(p), K2=span([...K,l]);
    check(K2.length===K.length*new Set(N.map(x=>dot(l,x))).size,"rank lift");
    const U=closure(K,[a,b]), C=closure(U.map(comm),[a,b]);
    let diffs=[];
    for(let n=0;n<=6;n++){
      let group=new Map();
      for(let w=0;w<2**n;w++){let r=p,k=0;for(let j=0;j<n;j++){let v=(w>>j)&1;k+=v;r=row(r,v?b:a);}if(group.has(k))diffs.push(group.get(k)^r);else group.set(k,r);}
    }
    check(same(C,span(diffs)),"adjacent swap closure");
    check(same(U,closure(U,[a,b])),"idempotence"); lin++;order++;
  }
  for(const d of mats)for(let b=0;b<4;b++)for(let c=0;c<4;c++){
    let rows=[b,row(b,d)], cols=[c, dot(d[0],c)+2*dot(d[1],c)];
    let H=rows.map(r=>dot(r,cols[0])+2*dot(r,cols[1]));
    const R=span(cols), observed=new Set(R.map(x=>dot(rows[0],x)+2*dot(rows[1],x)));
    check(2**basis(H).length===observed.size,"Hankel realization");memory++;
  }
  for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++)for(let c=-2;c<=2;c++)for(let d=-2;d<=2;d++){
    const A=[a,b,c,d], g=a+b+c+d, E=A.map(x=>4*x-g);
    check(E.reduce((s,x)=>s+x,0)===0,"exact part closes");
    check(E.every((v,i)=>v+g===4*A[i]),"Hodge reconstruct");
    check(E.reduce((s,x)=>s+x*g,0)===0,"orthogonality");
    check(16*A.reduce((s,x)=>s+x*x,0)===E.reduce((s,x)=>s+x*x,0)+4*g*g,"energy");hodge++;
  }
  for(let a=0;a<16;a++)for(let b=0;b<16;b++)for(let target=0;target<16;target++){
    const get=(m,i)=>(m>>i)&1, p=range(4).map(i=>[get(a,i),get(b,i)]);
    let good=true;for(let i=0;i<4;i++)for(let j=0;j<i;j++)if(get(target,i)!==get(target,j)&&same(p[i],p[j]))good=false;
    const map=new Map();let consistent=true;
    for(let i=0;i<4;i++){const k=p[i].join(",");if(map.has(k)&&map.get(k)!==get(target,i))consistent=false;map.set(k,get(target,i));}
    check(good===consistent,"target pair cover");portfolios++;
  }
  for(let k=-5;k<=5;k++)for(let x=-2;x<=2;x++)for(let y=-2;y<=2;y++)for(let z=-2;z<=2;z++){
    let v=[x+1,y,z];v=[v[0],v[1]+1,v[2]+k*v[0]];v=[v[0]-1,v[1],v[2]];v=[v[0],v[1]-1,v[2]-k*v[0]];
    check(same(v,[x,y,z+k]),"integer loop");integer++;
  }
  return {finite_automata_models:finite,ordered_pair_checks:pairs,F2_rank_models:lin,F2_order_closure_models:order,F2_Hankel_models:memory,square_Hodge_models:hodge,portfolio_models:portfolios,integer_square_loops:integer,status:"PASS"};
}
console.log(JSON.stringify(run(),null,2));
