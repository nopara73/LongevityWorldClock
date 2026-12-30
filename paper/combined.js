"use strict";
// The fitted grids and the missing-reading model are embedded in the download.
function estimate(payload, side, input, count=10000) {
  const model=payload[side], terms=model.terms;
  const known=[], missing=[], z=[], values=[], parts=[];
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
  if (input.tg>=400) invalid("Estimated VLDL needs fasting triglycerides below 400 mg/dL. Leave this field blank to continue.",["tg"]);
  function compute(t) {
    const [a,b]=t.inputs.map(key=>input[key]);
    if (a===undefined || t.inputs.length===2 && b===undefined) return null;
    let v=a;
    switch(t.metric) {
      case 118:case 129:v=100*a/b;break;
      case 7074:v=a+b;break;
      case 7088:v=a/Math.pow(b/100,1.5)-18;break;
      case 6628:v=a-Math.PI*b/10;break;
      case 2719:v=a/5;break;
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
  function sampled(t,x) {
    const v=t.center+t.scale*x;
    return interp(t,Math.max(t.support[0],Math.min(t.support[1],t.log?Math.exp(v):v)));
  }
  for(const [i,t] of terms.entries()){
    const v=compute(t);values[i]=v;
    if(v===null){missing.push(i);continue;}
    known.push(i);parts[i]=interp(t,v);
    z.push(Math.max(t.robust[0],Math.min(t.robust[1],((t.log?Math.log(v||t.support[0]):v)-t.center)/t.scale)));
  }
  if(!known.length)return null;
  // Lower triangular Cholesky factor and forward substitution.
  function lower(a){
    return a.map((row,i)=>{
      for(let j=0;j<=i;j++){
        let x=row[j];
        for(let k=0;k<j;k++)x-=row[k]*a[j][k];
        row[j]=i===j?Math.sqrt(x):x/a[j][j];
      }
      return row;
    });
  }
  function solve(l,row){
    for(let i=0;i<row.length;i++){
      for(let j=0;j<i;j++)row[i]-=l[i][j]*row[j];
      row[i]/=l[i][i];
    }
    return row;
  }
  const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
  let spread=0;
  if(missing.length){
    const r=model.correlation;
    const l=lower(known.map(i=>known.map(j=>r[i][j]+(i===j?.05:0))));
    const x=missing.map(i=>solve(l,known.map(j=>r[i][j]))), observed=solve(l,z);
    const mu=x.map(a=>dot(a,observed));
    const cov=missing.map((i,u)=>missing.map((j,v)=>r[i][j]-dot(x[u],x[v])));
    const sd=cov.map((row,i)=>Math.sqrt(row[i]));
    missing.forEach((key,i)=>{
      parts[key]=payload.nodes.reduce((a,node,j)=>a+payload.weights[j]*sampled(terms[key],mu[i]+sd[i]*node),0);
    });
    if(count){
      const b=lower(cov), noise=new Float64Array(missing.length);
      let seed=116720,mean=0,v=0;
      function uniform(){
        seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;
        return ((seed>>>0)+.5)/4294967296;
      }
      for(let n=1;n<=count;n++){
        for(let j=0;j<noise.length;j+=2){
          const a=Math.sqrt(-2*Math.log(uniform())), angle=2*Math.PI*uniform();
          noise[j]=a*Math.cos(angle);
          if(j+1<noise.length)noise[j+1]=a*Math.sin(angle);
        }
        let total=0;
        for(let j=0;j<noise.length;j++){
          let val=mu[j];for(let h=0;h<=j;h++)val+=b[j][h]*noise[h];
          total+=sampled(terms[missing[j]],val);
        }
        const delta=total-mean;mean+=delta/n;v+=delta*(total-mean);
      }
      spread=Math.sqrt(v/count);
    }else spread=null;
  }
  const score=parts.reduce((s,x)=>s+x,0);
  const a=model.scale, u=score*a.ticks_per_score-a.first_tick, j=Math.floor(u), last=a.years.length-1;
  const years=u<=0?18:u>=last?a.years[last]+(u-last)/(a.ticks_per_score*a.slope):a.years[j]+(u-j)*(a.years[j+1]-a.years[j]);
  return {score,years,sd:spread,values,parts,known:known.length};
}
