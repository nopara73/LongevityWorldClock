// Search the same inventory and decisions that generated the chapters.
function showDirectory(a,q){
 const [page,filter]=a, D=E.directory, root=$("directory"), number=page==="inventory"?1:+page.slice(5);
 const detail=page==="entry"||page==="metric";
 const show=detail||(number>=1&&number<=10)||(number===11&&filter!=="kept");
 document.querySelector("main").hidden=show;
 root.hidden=!show;
 if(!show)return false;
 scrollTo(0,0);
 const early=(s)=>s===1?"#inventory/individual":"#step-"+s;
 const decision=(v)=>`<div class="links"><b class="${v.ok?"pass":"loss"}">${v.ok?"Kept":"Excluded"}${v.uncertain?" · uncertain":""}</b>${v.url&&/^https?:/.test(v.url)?link(v.url,v.label||"Source ↗"):esc(v.label||"")}</div><p>${esc(v.note||"")}${v.basis&&/^https?:/.test(v.basis)?" "+link(v.basis,"Proxy evidence ↗"):""}</p>`;
 const title=(m)=>esc(m.name)+(m.unit&&m.unit!=="ratio"?" · "+esc(m.unit):"");
 const head='<div class="links">'+link(E.source+"research/sources.md","Source register")+link("#step-11/kept","Survival results →")+'</div>';
 if(detail){
  const item=(page==="entry"?D.raw:D.rows).find(x=>x.k===+filter);
  if(!item){root.innerHTML=head+link(D.original+(page==="entry"?"entry/":"test/")+Number(filter),"See this definition in the measurement catalogue ↗");return true}
  if(page==="entry"){
   root.innerHTML=head+'<h1>'+title(item)+'</h1><p>'+esc(item.category)+(item.original?' · Original label: '+esc(item.original):'')+'</p><section>'+
    item.ids.map(k=>link("#metric/"+k,D.rows.find(x=>x.k===k)?.name||"See measurement")).join(" · ")+
    (item.discovery?"<p>"+esc(item.discovery)+"</p>":"")+(item.reason?"<p>"+esc(item.reason)+"</p>":"")+
    (item.rating?"A subjective assessment fell out at Step 2.":"")+
    '<div class="links">'+item.sources.filter(u=>/^https?:/.test(u)).map((u,i)=>link(u,"Source "+(i+1))).join(" ")+
    (item.k<10184?link(D.original+"entry/"+item.k,"Names, aliases and origins ↗"):"")+'</div></section>';
  }else{
   const tested=E.markers.find(m=>m.k===item.k);
   root.innerHTML=head+'<h1>'+title(item)+'</h1><p>'+esc(item.definition||"")+'</p><div class="links">'+link("#entry/"+item.raw,"Inventory entry")+
    (tested?link("#test/"+item.k,"See survival results →"):"")+"</div>"+
    item.steps.map(v=>'<section><h2>'+link(early(v.i),v.i+". "+D.titles[v.i-1][0])+'</h2>'+decision(v)+'</section>').join("");
  }
  return true;
 }
 const sexIndex=["men","women"].indexOf(q.get("sex")), doc=Number(q.get("source")), category=q.get("category");
 const inv=number===1, kept=filter==="kept",lost=filter==="lost",t=D.titles[number-1];
 const unmatched=number===2&&filter==="unmapped";
 const ratings=number===2&&lost?D.raw.flatMap(z=>z.readings.map(name=>({k:z.k,name,rated:true,steps:[{i:2,ok:false,note:"This reading requires a subjective judgment. See the inventory entry for the protocol."}]}))):[];
 const candidates=(inv||unmatched?D.raw:D.rows.concat(ratings)).filter(m=>{
  if(unmatched)return m.unmapped;
  if(inv)return (!category||category===m.category)&&(filter!=="backfilled"||m.later);
  if(doc&&m.doc!==doc||filter==="proxy"&&!m.proxy)return false;
  const v=m.steps.find(w=>w.i===number);
  if(number===2&&!v)return !lost;
  if(!v)return false;
  const pass=v.sex&&sexIndex>=0?v.sex[sexIndex]:v.ok;
  return (!lost||!pass)&&(!kept||pass)&&(filter!=="uncertain"||v.uncertain);
 }).sort((a,b)=>a.name.localeCompare(b.name));
 const tabs=inv?link("#inventory/individual","All entries")+link(D.original+"inventory/families","Families")+link(D.original+"inventory/grouped","Grouped names")+link("#inventory/backfilled","Later discoveries"):
 link(early(number),"All")+link(early(number)+"/kept","Kept")+link(early(number)+"/lost","Excluded")+(number===9?link("#step-9/proxy","Proxies"):"");
 root.innerHTML=head+'<h1>'+number+'. '+esc(t[0])+'</h1><div class="links">'+tabs+link(E.source+"docs/"+t[1]+".md","Read the chapter ↗")+'</div><div class="pick"><input type="search" id="query" aria-label="Search measurements" placeholder="Find a measurement"><select id="move" aria-label="Explore a different step">'+D.titles.map(([name],i)=>'<option value="'+early(i+1)+'" '+(number===i+1?"selected":"")+'>'+(i+1)+'. '+esc(name)+'</option>').join("")+'</select></div><small id="found" aria-live="polite"></small><div id="collection"></div><button id="more">Show more</button>';
 $("move").onchange=()=>location.hash=$("move").value;
 function search(){
  const term=normalize($("query").value);
  const out=candidates.filter(m=>normalize([m.name,m.original,aliases[m.k]||"",m.k,m.category||"",m.definition||""].join(" ")).includes(term));
  const context=[category,doc?"Source "+doc:"",sexIndex>=0?names[sexIndex]:"",!inv&&filter?(filter==="lost"?"excluded":filter):""].filter(Boolean).join(" · ");
  $("found").textContent=fmt(out.length)+(inv?" entries":" measurements")+(context?" · "+context:"");
  $("collection").innerHTML="";
  let start=0;
  function next(){
   $("collection").insertAdjacentHTML("beforeend",out.slice(start,start+40).map(m=>{
    const v=m.steps?.find(w=>w.i===number);
    return '<section><h2>'+link((inv||unmatched||m.rated?"#entry/":"#metric/")+m.k,m.name)+'</h2>'+(inv||unmatched?'<small>'+esc(m.reason||m.category)+'</small>':v?decision(v):'<p>'+esc(m.definition||m.unit||"")+'</p>')+'</section>';
   }).join(""));
   start+=40;
   $("more").hidden=start>=out.length;
  }
  $("more").onclick=next;next();
 }
 $("query").oninput=search;search();
 return true
}
