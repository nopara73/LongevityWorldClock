"use strict";
// The fitted grids and the missing-reading model are embedded in the download.
function estimate(payload, side, input) {
  const model=payload[side], terms=model.terms;
  input=Object.fromEntries(Object.entries(input).filter(([k])=>!model.ignored_fields.includes(k)));
  const known=[], missing=[], values=[], parts=[];
  function invalid(message, keys) { throw Object.assign(new Error(message), {keys}); }
  for (const [key,v] of Object.entries(input)) {
    if (!model.fields.includes(key)) invalid("Unknown reading.",[key]);
    const [lo, inclusive, hi]=payload.fields[key].range;
    if (!Number.isFinite(v) || (lo!==null && (v<lo || (!inclusive && v===lo))) || (hi!==null && v>hi))
      invalid("Check "+payload.fields[key].name.toLowerCase()+" and its units.",[key]);
  }
  for (const [a,b,strict] of [["other_grip","grip",false],["fev1","fvc",false],["lymphocytes","wbc",false],["albumin","total_protein",true],["dbp","sbp",true]]) {
    if (a in input && b in input && (input[a]>input[b] || (strict && input[a]===input[b])))
      invalid("Check "+payload.fields[a].name.toLowerCase()+" against "+payload.fields[b].name.toLowerCase()+".",[a,b]);
  }
  function compute(t,readings) {
    const [a,b]=t.inputs.map(key=>readings[key]);
    if (a===undefined || t.inputs.length===2 && b===undefined) return null;
    let v=a;
    switch(t.metric) {
      case 118:case 129:v=100*a/b;break;
      case 7074:v=a+b;break;
      case 7088:v=a/Math.pow(b/100,1.5)-18;break;
      case 6628:v=a-Math.PI*b/10;break;
    }
    if (!Number.isFinite(v) || (t.inputs.length>1 && v<=0 && t.metric!==118 && t.metric!==7074))
      invalid("Check the inputs for "+t.name+".",t.inputs);
    return v;
  }
  function interp(t,v) {
    let i=0, j=t.x.length-1;
    if (v<=t.x[0]) return t.y[0];
    if (v>=t.x[j]) return t.y[j];
    while(j-i>1) {const h=(i+j)>>1;if(t.x[h]<=v)i=h;else j=h;}
    return t.y[i]+(v-t.x[i])*(t.y[j]-t.y[i])/(t.x[j]-t.x[i]);
  }
  for(const [i,t] of terms.entries()){
    if(!t.final_coefficient){values[i]=null;parts[i]=0;continue;}
    const v=compute(t,input);values[i]=v;
    if(v===null){missing.push(i);continue;}
    known.push(i);parts[i]=interp(t,v);
  }
  if(!known.length)return null;
  const count=known.length;
  const scale=model.scale;
  function years(score) {
    const u=score*scale.ticks_per_score-scale.first_tick, j=Math.floor(u), last=scale.years.length-1;
    return u<=0?18:u>=last?scale.years[last]+(u-last)/(scale.ticks_per_score*scale.slope):scale.years[j]+(u-j)*(scale.years[j+1]-scale.years[j]);
  }
  function quantile(sorted,p) {
    const x=Math.max(0,Math.min(sorted.length-1,p*sorted.length-.5)),i=Math.floor(x);
    return sorted[i]+(x-i)*(sorted[Math.ceil(x)]-sorted[i]);
  }
  let total=0;
  for(const i of known)total+=parts[i];
  if(!missing.length) {return {score:total,years:years(total),sd:0,values,parts,known:count,
    year_range:[years(total),years(total)],score_range:[total,total],profiles:1,pairing:"complete"};}

  const fit=model.reconstruction, n=fit.nodes, r={...input};
  if("lymphocytes" in r) {
    if("wbc" in r && !("lymph_pct" in r)) r.lymph_pct=100*r.lymphocytes/r.wbc;
    else if(r.lymph_pct>0 && !("wbc" in r))r.wbc=100*r.lymphocytes/r.lymph_pct;
  }
  const obs=[],lost=[];
  fit.fields.forEach((k,i)=>(k in r?obs:lost).push(i));
  const order=obs.concat(lost),d=obs.length;
  const raw=obs.map(i=>{
    const law=fit.marginal[i],v=interp({x:law.values,y:law.z},r[fit.fields[i]]);
    return Math.max(law.limits[0],Math.min(law.limits[1],v));
  });
  function factor(cov){
    const l=order.map(i=>order.map(j=>cov[i][j]));
    for(let i=0;i<l.length;i++){
      for(let j=0;j<=i;j++){
        let x=l[i][j];
        for(let k=0;k<j;k++)x-=l[i][k]*l[j][k];
        l[i][j]=i===j?Math.sqrt(x):x/l[j][j];
      }
    }
    return l;
  }
  const factors=fit.covariance.map(factor);
  function level(a,c,i){
    const x=Math.min(59,Math.max(0,a-20)),j=Math.floor(x);
    return fit.center[c][i]+fit.trend[j][i]+(x-j)*(fit.trend[Math.ceil(x)][i]-fit.trend[j][i]);
  }
  function residual(a,c){
    const z=[];
    for(let i=0;i<d;i++){
      let x=raw[i]-level(a,c,obs[i]);
      for(let j=0;j<i;j++)x-=factors[c][i][j]*z[j];
      z.push(x/factors[c][i][i]);
    }
    return z;
  }
  const log=[];
  factors.forEach((l,c)=>{
    const det=obs.reduce((s,_,i)=>s+Math.log(l[i][i]),0);
    fit.ages.forEach((a,i)=>{
      const z=residual(a,c);
      log.push(Math.log(fit.counts[i]*fit.probability[c])-det-.5*z.reduce((v,x)=>v+x*x,0));
    });
  });
  const peak=Math.max(...log),cdf=[];
  let mass=0;
  for(const x of log)cdf.push(mass+=Math.exp(x-peak));
  function reading(law,z) {
    let lo=0,hi=law.edges.length;
    while(lo<hi){const m=(lo+hi)>>1;if(law.edges[m]<z)lo=m+1;else hi=m;}
    return law.values[lo];
  }
  if(!payload.normal){
    const bytes=Uint8Array.from(atob(payload.integration),v=>v.charCodeAt(0));
    Object.defineProperty(payload,"normal",{value:new Float64Array(bytes.buffer)});
  }
  const pattern=fit.patterns[lost.map(i=>fit.columns[i]).join(",")];
  const targets=lost.map(i=>fit.fields[i]);
  const constraints=[["dbp","sbp",true],["albumin","total_protein",true],["fev1","fvc",false],
    ["other_grip","grip",false],["iron","tibc",false],["triceps","arm",true]]
    .filter(([a,b])=>(targets.includes(a)||targets.includes(b))&&fit.fields.includes(a)&&fit.fields.includes(b));
  const bound=(a,b)=>a==="triceps"?b*10/Math.PI:b;
  function repair(rows,a,b,strict) {
    const sorted=[...rows].sort((x,y)=>x[b]-y[b]);
    for(let i=0;i<sorted.length;i++){
      const limit=bound(a,sorted[i][b]),can=x=>strict?x<limit:x<=limit;
      if(can(sorted[i][a]))continue;
      let best=-1;
      for(let j=i+1;j<sorted.length;j++)
        if(can(sorted[j][a])&&(best===-1||sorted[best][a]<sorted[j][a]))best=j;
      if(best===-1) invalid("Inconsistent joint profile.",[a,b]);
      [sorted[i][a],sorted[best][a]]=[sorted[best][a],sorted[i][a]];
    }
  }
  const scores=[];
  for(const i of missing)parts[i]=0;
  let id=0;
  for(let block=0;block<fit.steps;block++){
    while(cdf[id]<(block+.5)*mass/fit.steps)id++;
    const a=fit.ages[id%fit.ages.length],c=Math.floor(id/fit.ages.length);
    const z=residual(a,c),l=factors[c], mu=lost.map((k,i)=>{
      let x=level(a,c,k);
      for(let j=0;j<d;j++)x+=l[d+i][j]*z[j];
      return x;
    });
    let rows=[];
    for(let node=0;node<payload.normal.length/payload.dimension && rows.length<n;node++){
      const row={...r};
      for(let i=0;i<lost.length;i++){
        let x=mu[i];
        for(let j=0;j<=i;j++)x+=l[d+i][d+j]*payload.normal[node*payload.dimension+j];
        row[targets[i]]=reading(fit.marginal[lost[i]],x);
      }
      if(constraints.every(([a,b,s])=>s?row[a]<bound(a,row[b]):row[a]<=row[b]))rows.push(row);
    }
    if(!rows.length)continue;
    if(rows.length<n)rows=Array.from({length:n},(_,i)=>({...rows[Math.floor(i*rows.length/n)]}));
    if(pattern){
      lost.forEach((k,j)=>{
        const key=targets[j],rank=atob(fit.orders[pattern[fit.columns[k]][block]]);
        const sorted=rows.map(row=>row[key]).sort((a,b)=>a-b);
        rows.forEach((row,i)=>row[key]=sorted[rank.charCodeAt(i)]);
      });
      for(const [a,b,s] of constraints)if(targets.includes(a)&&targets.includes(b))repair(rows,a,b,s);
    }
    for(const row of rows){
      if("lymphocytes" in row) {
        if(row.lymphocytes>row.wbc||row.lymph_pct>100)continue;
        if(targets.includes("lymph_pct"))row.lymph_pct=100*row.lymphocytes/row.wbc;
      } else {
        const x=row.wbc*row.lymph_pct/100*10;
        row.lymphocytes=(x%1===.5?2*Math.round(x/2):Math.round(x))/10;
      }
      let sum=total;
      for(const i of missing){
        const v=compute(terms[i],row);
        if(v===null)invalid("Incomplete profile.",[]);
        const y=interp(terms[i],v);
        parts[i]+=y;sum+=y;
      }
      scores.push(sum);
    }
  }
  if(!scores.length)invalid("No compatible complete profile for these readings.",[]);
  const size=scores.length;
  for(const i of missing)parts[i]/=size;
  scores.sort((a,b)=>a-b);
  const ages=scores.map(years);
  const avg=xs=>xs.reduce((s,x)=>s+x,0)/xs.length;
  const score=parts.reduce((s,x)=>s+x,0);
  return {score,years:avg(ages),sd:Math.sqrt(avg(scores.map(x=>(x-score)**2))),values,parts,known:count,
    year_range:[quantile(ages,.05),quantile(ages,.95)],score_range:[quantile(scores,.025),quantile(scores,.975)],
    profiles:size,pairing:pattern?"adjusted":lost.length>1?"mixture":"unnecessary"};
}
