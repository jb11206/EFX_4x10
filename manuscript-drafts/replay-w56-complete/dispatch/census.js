'use strict';
// Pro prompt 56. Exact finite physical graph census. No Lean or external dependencies.
function main() {
const EXCLUDED=["04 12 13 14 23 24 34","05 15 24 25 34 35 45"];
const COVERED=["06 16 26 36 45 46 56","01 02 03 04 05 12 16","05 12 15 25 34 35 45","03 16 26 36 45 46 56","01 27 37 47 56 57 67","03 04 13 14 23 24 34","01 02 03 04 12 13 15","02 04 13 14 23 24 34","03 15 24 25 34 35 45","01 15 24 25 34 35 45","01 26 35 36 45 46 56","27 37 48 58 67 68 78","05 15 23 24 34 35 45","04 12 15 25 34 35 45","05 12 14 25 34 35 45","03 16 26 35 45 46 56","05 15 26 34 36 46 56","01 02 15 25 34 35 45","02 16 23 36 45 46 56","02 12 37 47 56 57 67","06 16 26 34 35 45 56","01 02 12 37 47 57 67","01 02 13 14 23 24 34","02 13 24 25 34 35 45","02 14 15 23 34 35 45","02 12 35 36 45 46 56","03 13 14 24 25 35 45","04 14 25 35 36 46 56","05 15 23 26 36 45 46","03 13 23 47 56 57 67"];
const HAND=["01 02 03 04 12 15 26","01 02 03 04 12 15 36","01 02 03 04 12 15 67","01 02 03 12 14 25 34","01 02 03 12 14 25 36","01 02 03 12 14 35 56","01 02 03 12 14 56 57","01 02 03 12 14 35 45"];
const COLD=[{graph:HAND[0],matching:"03 15 26",coldCrosses:["05/13","06/23","16/25"]},{graph:HAND[1],matching:"04 15 36",coldCrosses:["05/14","06/34","13/56"]},{graph:HAND[2],matching:"03 15 67",coldCrosses:["05/13","06/37","16/57"]},{graph:HAND[3],matching:"03 14 25",coldCrosses:["04/13","05/23","15/24"]},{graph:HAND[4],matching:"03 14 25",coldCrosses:["04/13","05/23","15/24"]},{graph:HAND[5],matching:"03 14 56",coldCrosses:["04/13","05/36","15/46"]},{graph:HAND[6],matching:"03 14 56",coldCrosses:["04/13","05/36","15/46"]}];
const N=9;
function makeGraph(edges) {
 const adj=Array(N).fill(0);for(const [a,b] of edges){adj[a]|=1<<b;adj[b]|=1<<a;}
 const deg=adj.map(x=>pop(x));let colors=deg.slice();
 for(let it=0;it<N;it++) {
  const signs=adj.map((mask,v)=>{let ns=[];for(let u=0;u<N;u++)if(mask>>u&1)ns.push(colors[u]);ns.sort((a,b)=>a-b);return colors[v]+":"+ns.join(",");});
  const keys=[...new Set(signs)].sort();const c=signs.map(s=>keys.indexOf(s));
  if(c.every((x,v)=>x===colors[v]))break;colors=c;
 }
 const inv=colors.map((c,v)=>c+":"+deg[v]+":"+adj.map((_,u)=>adj[v]>>u&1?colors[u]:-1).filter(x=>x>=0).sort((a,b)=>a-b).join(",")).sort().join(";");
 return {edges,adj,deg,colors,inv};
}
function pop(x){let c=0;while(x){x&=x-1;c++;}return c;}
function isom(g,h,wantmap=false){
 if(g.inv!==h.inv)return false;
 const maps=Array(N).fill(-1);let used=0;
 function go(k) {
  if(k===N)return true;let v=-1,cs=null;
  for(let a=0;a<N;a++)if(maps[a]<0) {
   const cand=[];
   for(let b=0;b<N;b++)if(!(used>>b&1)&&g.colors[a]===h.colors[b]) {
    let ok=true;for(let p=0;p<N;p++)if(maps[p]>=0&&((g.adj[a]>>p&1)!==(h.adj[b]>>maps[p]&1))){ok=false;break;}if(ok)cand.push(b);
   }
   if(cs===null||cand.length<cs.length){v=a;cs=cand;if(cs.length===0)return false;if(cs.length===1)break;}
  }
  for(const u of cs){maps[v]=u;used|=1<<u;if(go(k+1))return true;used&=~(1<<u);maps[v]=-1;}
  return false;
 }
 const ok=go(0);return ok?(wantmap?maps.slice():true):false;
}
function generate(){
 let gs=[makeGraph([])];let counts=[1];
 for(let e=1;e<=7;e++){
  const next=[];const buckets=new Map();
  for(const g of gs)for(let u=0;u<N;u++)for(let v=u+1;v<N;v++)if(!(g.adj[u]>>v&1)){
   const h=makeGraph([...g.edges,[u,v]]);let bucket=buckets.get(h.inv);
   if(!bucket){bucket=[];buckets.set(h.inv,bucket);}
   if(!bucket.some(x=>isom(h,x))){bucket.push(h);next.push(h);}
  }
  gs=next;counts.push(gs.length);
 }
 return {gs,counts};
}
function assert(condition,message){if(!condition)throw new Error(message);}
function parse(key){return makeGraph(key.split(" ").map(e=>[Number(e[0]),Number(e[1])]));}
function hasTriangle(g){return g.edges.some(([a,b])=>(g.adj[a]&g.adj[b])!==0);}
function minCover(g){
 for(let size=0;size<=9;size++)for(let mask=0;mask<512;mask++)
  if(pop(mask)===size&&g.edges.every(([a,b])=>(mask>>a&1)||(mask>>b&1)))return size;
 throw new Error("no vertex cover");
}
function keyOf(g){return g.edges.map(e=>e.join("")).join(" ");}
function unique(gs){for(let i=0;i<gs.length;i++)for(let j=0;j<i;j++)assert(!isom(gs[i],gs[j]),"duplicate physical type");}
const excluded=EXCLUDED.map(parse),published=COVERED.map(parse),hand=HAND.map(parse);
unique([...excluded,...published,...hand]);
const {gs,counts}=generate();
assert(JSON.stringify(counts)===JSON.stringify([1,1,2,5,11,25,63,148]),"unexpected graph census");
const triangles=gs.filter(hasTriangle);
assert(triangles.length===69,"unexpected triangle count");
const covered=triangles.filter(g=>minCover(g)<=3);
assert(covered.length===40,"unexpected covered triangle count");
const leaf=covered.filter(g=>!excluded.some(h=>isom(g,h)));
assert(leaf.length===38,"unexpected raw task count");
const pool=[...published,...hand];
assert(pool.length===38,"target pool count");
assert(leaf.every(g=>pool.filter(h=>isom(g,h)).length===1),"missing or multiply covered task graph");
assert(pool.every(g=>leaf.filter(h=>isom(g,h)).length===1),"irrelevant target graph");
for(const row of COLD){
 const g=parse(row.graph),edges=row.matching.split(" ");
 assert(edges.length===3,"not three matching edges");
 assert(new Set(edges.join("").split("")).size===6,"not disjoint");
 assert(edges.every(s=>g.adj[+s[0]]>>+s[1]&1),"matching edge absent");
 const pairs=[[0,1],[0,2],[1,2]];
 pairs.forEach(([i,j],k)=>{
  const cold=row.coldCrosses[k].split("/");
  assert(cold.length===2,"not two cold pairs");
  assert(cold.every(s=>!(g.adj[+s[0]]>>+s[1]&1)),"a purported cold pair is present");
  assert(cold.join("").split("").sort().join("")===(edges[i]+edges[j]).split("").sort().join(""),"crossed total not equal");
 });
}
const h=parse("01 02 03 12 14 35 45");
for(const pair of ["05","23","15","34","04","24","13"])assert(!(h.adj[+pair[0]]>>+pair[1]&1),"eighth hand proof needs this pair globally cold");
return {
 graph_counts:counts,triangle_graphs:triangles.length,covered_triangle_graphs:covered.length,
 named_exclusions:excluded.length,task_graphs:leaf.length,published_graphs:published.length,hand_excluded_graphs:hand.length,
 publication_bijections:COVERED.map((key,i)=>{
  const representative=leaf.find(g=>isom(g,published[i]));
  return {key,representative:keyOf(representative),map:isom(representative,published[i],true),cover:minCover(published[i])};
 })
};
}
console.log(JSON.stringify(main(), null, 2));
