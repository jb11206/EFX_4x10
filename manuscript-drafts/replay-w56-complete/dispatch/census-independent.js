'use strict';
// Pro prompt 56 independent audit: degree-only isomorphism and necessary author masks.
function main() {
const n=9;
const pop=x=>{let s=0;for(;x;x&=x-1)s++;return s;};
function graph(edges){
 const a=Array(n).fill(0);for(const[u,v]of edges){a[u]|=1<<v;a[v]|=1<<u;}
 const d=a.map(pop);return {edges,a,d,key:d.slice().sort((x,y)=>x-y).join(",")};
}
function equal(g,h){
 if(g.key!==h.key)return false;
 const map=Array(n).fill(-1);
 function extend(used){
  if(used===511)return true;let u=-1,opts=null;
  for(let x=0;x<n;x++)if(map[x]<0){
   const p=[];
   for(let y=0;y<n;y++)if(!(used>>y&1)&&g.d[x]===h.d[y]){
    let ok=true;
    for(let z=0;z<n;z++)if(map[z]>=0&&((g.a[x]>>z&1)!==(h.a[y]>>map[z]&1))){ok=false;break;}
    if(ok)p.push(y);
   }
   if(opts===null||p.length<opts.length){u=x;opts=p;if(p.length===0)return false;if(p.length===1)break;}
  }
  for(const y of opts){map[u]=y;if(extend(used|(1<<y)))return true;map[u]=-1;}
  return false;
 }
 return extend(0);
}
function graphs(){
 let prev=[graph([])],counts=[1];
 for(let k=1;k<=7;k++){
  const next=[],buckets={};
  for(const g of prev)for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)if(!(g.a[u]>>v&1)){
   const h=graph([...g.edges,[u,v]]);
   const bucket=buckets[h.key]??(buckets[h.key]=[]);
   if(!bucket.some(t=>equal(t,h))){bucket.push(h);next.push(h);}
  }
  counts.push(next.length);prev=next;
 }
 return {all:prev,counts};
}
function covered(g){
 for(let s=0;s<512;s++)if(pop(s)<=3&&g.edges.every(([u,v])=>((s>>u&1)||(s>>v&1))))return true;
 return false;
}
function triangle(g){return g.edges.some(([u,v])=>g.a[u]&g.a[v]);}
function masks(g){
 const allowed=[];
 for(let m=0;m<128;m++){
  const a=Array(n).fill(0);for(let e=0;e<7;e++)if(m>>e&1){const[u,v]=g.edges[e];a[u]|=1<<v;a[v]|=1<<u;}
  let ok=true;
  for(let e=0;e<7&&ok;e++)if(m>>e&1)for(let f=e+1;f<7;f++)if(m>>f&1){
   const[u,v]=g.edges[e],[x,y]=g.edges[f];if(u===x||u===y||v===x||v===y)continue;
   if((!(a[u]>>x&1)&&!(a[v]>>y&1))||(!(a[u]>>y&1)&&!(a[v]>>x&1))){ok=false;break;}
  }
  if(ok)allowed.push(m);
 }
 return allowed;
}
function support(g){
 const allowed=masks(g),vertex=g.edges.map(([u,v])=>(1<<u)|(1<<v));
 const badTriples=[];
 for(let e=0;e<7;e++)for(let f=e+1;f<7;f++)if(!(vertex[e]&vertex[f]))for(let h=f+1;h<7;h++)if(!(vertex[h]&(vertex[e]|vertex[f])))badTriples.push([e,f,h]);
 function nr(book){
  for(const[e,f,h]of badTriples)for(let x=0;x<4;x++)if(book[x]>>e&1)for(let y=0;y<4;y++)if(x!==y&&(book[y]>>f&1))for(let z=0;z<4;z++)if(z!==x&&z!==y&&(book[z]>>h&1))return false;
  return true;
 }
 for(let i=0;i<allowed.length;i++)for(let j=Math.max(1,i);j<allowed.length;j++)for(let k=j;k<allowed.length;k++)for(let l=k;l<allowed.length;l++){
  const book=[allowed[i],allowed[j],allowed[k],allowed[l]];
  if((book[0]|book[1]|book[2]|book[3])===127&&nr(book))return book;
 }
 return null;
}
const expected=[
"06 16 26 36 45 46 56","01 02 03 04 05 12 16","05 12 15 25 34 35 45","03 16 26 36 45 46 56","01 27 37 47 56 57 67","03 04 13 14 23 24 34","01 02 03 04 12 13 15","02 04 13 14 23 24 34","03 15 24 25 34 35 45","01 15 24 25 34 35 45","01 26 35 36 45 46 56","27 37 48 58 67 68 78","05 15 23 24 34 35 45","04 12 15 25 34 35 45","05 12 14 25 34 35 45","03 16 26 35 45 46 56","05 15 26 34 36 46 56","01 02 15 25 34 35 45","02 16 23 36 45 46 56","02 12 37 47 56 57 67","06 16 26 34 35 45 56","01 02 12 37 47 57 67","01 02 13 14 23 24 34","02 13 24 25 34 35 45","02 14 15 23 34 35 45","02 12 35 36 45 46 56","03 13 14 24 25 35 45","04 14 25 35 36 46 56","05 15 23 26 36 45 46","03 13 23 47 56 57 67"
];
const parse=s=>graph(s.split(" ").map(e=>[+e[0],+e[1]]));
const excluded=["04 12 13 14 23 24 34","05 15 24 25 34 35 45"].map(parse);
const census=graphs();
const raw=census.all.filter(g=>triangle(g)&&covered(g)&&!excluded.some(h=>equal(g,h)));
const candidates=raw.filter(g=>support(g));
const expectedGraphs=expected.map(parse);
const missing=candidates.filter(g=>!expectedGraphs.some(h=>equal(g,h))).map(g=>g.edges);
const extras=expectedGraphs.filter(g=>!candidates.some(h=>equal(g,h))).map(g=>g.edges);
let distinct=true;for(let i=0;i<expectedGraphs.length;i++)for(let j=0;j<i;j++)if(equal(expectedGraphs[i],expectedGraphs[j]))distinct=false;
if(missing.length||extras.length||!distinct)throw Error("Exact set equality failed");
return {counts:census.counts,raw:raw.length,candidates:candidates.length,expected:expected.length,missing:missing.length,extras:extras.length,distinct};
}
console.log(JSON.stringify(main(), null, 2));
