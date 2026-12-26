'use strict';
const $ = id => document.getElementById(id);
const report = JSON.parse($('data').textContent);
const {counts, sources, rows} = report;
const fields = ['game', 'biological', 'analytical'];
const labels = {
  game: 'Short-term challenge', biological: 'Biological variation',
  analytical: 'Technical error', repeat: 'Both visits', choice: 'Choice of two'
};
const sex = r => r.sex === 1 ? 'Men' : 'Women';
const esc = value => String(value).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const n = x => x.toLocaleString('en-US');
const fixed = (x, decimals=2) => x == null ? '—' : (x !== 0 && Math.abs(x)<.5*10**(-decimals) ?
    (x<0?'−':'')+'&lt;'+(10**(-decimals)).toFixed(decimals) : x.toFixed(decimals).replace('-', '−'));
const unit = (x, u) => x == null ? '—' : fixed(x)+u;
const short = x => x == null ? '—' : Number(x.toPrecision(5));
const hazard = x => unit(x,'%');
const full = r => fields.every(f => r[f]?.hazard != null);
const actual = (r,f) => f==='repeat'||f==='choice' ? r.paired?.[f] : r[f];
const id = r => r.metric+'-'+r.sex;
const lookup = new Map(rows.map(r=>[id(r), r]));
const variants = {
  different_examiner:'Different examiner', lower_cv:'Lower reported CV', higher_cv:'Higher reported CV',
  lowest_lot:'Lowest control CV', highest_lot:'Highest control CV', low_control:'Low control',
  high_control:'High control', shared_device_error:'Shared device error', other_reader_method:'Different reading method'
};
let mode='@@VIEW@@', sortKey=mode==='step14'?'agreement':'name', sign=1, visible=[];
const intro=`${counts.metrics} measurements. ${counts.total} sex-specific results. All six estimates available for ${counts.full}. Published screening unchanged.`;
const footnote=$('footnote').textContent;
const scopeOptions=$('scope').innerHTML;
const outcomes14={exclude:'Exclude',retain:'Retain',untested:'Untested'};
const stepOptions=`<option value="all">All measurements</option><option value="exclude">Excluded</option><option value="below">Below requirement</option><option value="retain">Retained after testing</option><option value="untested">Untested</option><option value="changed">Differs from first pass</option>`;
const basis=()=>$('basis').value;
const cutoff=()=>Number($('threshold').value)/100;
const defaultRule=()=>cutoff()===0.5&&basis()==='rank';
const status14=s=>s.limits[basis()]==null?'untested':s.limits[basis()]<=cutoff()?'exclude':'retain';
const badge=s=>`<span class="status ${s}">${outcomes14[s]}</span>`;
const pct=(x,d=1)=>x==null?'—':fixed(100*x,d)+'%';
const prob=p=>p==null?'—':p<.1?Number(p.toPrecision(3)).toString():fixed(p,3);
$('tag').textContent=report.screening;
const movementCoverage=fields.map(f=>{
  const c=counts[f];
  return `<div class="${f}"><div class="stat">${labels[f]}<span>${c.points} / ${counts.total}</span></div>
    <div class="track"><i style="width:${100*c.points/counts.total}%"></i></div>
    <small>${c.hazard} hazard estimates${c.derived?' · '+c.derived+' from components':''}</small></div>`;
}).join('');

function updateHeader(){
  const test=mode==='step14';
  $('experiment').hidden=!test;
  $('yearsLabel').hidden=test;
  $('coverage').classList.toggle('stability',test);
  $('kicker').textContent=test?'Proposed Step 14  /  First pass':'Step 13 survivors  /  Exploratory study';
  $('headline').textContent=test?'Short-term repeatability':'Measurement stability';
  $('footnote').textContent=test?'Exploratory analysis of a nonrandom repeat sample. Published screening and clocks unchanged.':footnote;
  if(!test){
    $('coverage').innerHTML=movementCoverage;
    $('intro').textContent=intro;
    return;
  }
  const data=report.step.summary, total=data.entered.rows;
  const selected=rows.filter(r=>status14(r.step)==='exclude');
  const kept=rows.filter(r=>status14(r.step)!=='exclude');
  const distinct=new Set(kept.map(r=>r.metric));
  const left=kept.filter(r=>r.sex===1).length, right=kept.length-left;
  const different=rows.filter(r=>status14(r.step)!==r.step.decision).length;
  const tile=(number,caption,detail,style)=>`<div class="${style}"><div class="keyfigure">${number}</div><div class="stat">${caption}</div><small>${detail}</small></div>`;
  $('intro').textContent=defaultRule()?
    'Exclude a measurement when short-term disagreement outweighs stable differences between people of the same age and sex, after correction for multiple tests.':
    'Explore how the list changes with the required agreement and measurement scale. The first pass uses ranks and requires 50% agreement.';
  $('coverage').innerHTML=tile(data.tested.rows,'Tested',`${data.untested.rows} untested of ${total}`,'analytical')+
    tile(selected.length,'Excluded',`Men ${data.entered.counts[0]-left} · Women ${data.entered.counts[1]-right}`,'exclude')+
    tile(kept.length,'Still eligible',`Men ${left} · Women ${right}`,'retain');
  $('cut').textContent=pct(cutoff());
  $('defaultRule').hidden=defaultRule();
  $('step-outcome').textContent=defaultRule()?`${distinct.size} distinct biomarkers remain`:
    `${different} changed · ${distinct.size} biomarkers remain`;
}
function val(r,key){
  const s=r.step;
  if(key==='decision')return status14(s);
  if(key==='agreement')return s[basis()]?.agreement;
  if(key==='q')return s[basis()]?.q;
  if(key==='boundary')return s.limits[basis()];
  if(key==='people')return s.n;
  if(key==='reversed')return s.reversal;
  if(key==='name')return r.name;
  if(key==='sex')return r.sex;
  if(key==='pairs')return r.paired?.n;
  if(key==='days')return r.paired?.days;
  if(key==='opposite')return r.paired?.repeat.opposite;
  const [f,stat]=key.split('.');
  if(stat==='points'&&$('years').checked){
    if(f==='choice')return r.paired?.by_year_choice;
    if(f==='repeat')return r.paired?.by_year;
    return r[f]?.by_year;
  }
  return actual(r,f)?.[stat];
}
function normalize(s){
  return s.normalize('NFKD').replace(/[^\p{L}\d]/gu,'').toLowerCase();
}
function matches(r){
  const q=normalize($('query').value);
  if(q&&!normalize(r.name+' '+r.metric).includes(q))return false;
  if($('sex').value && Number($('sex').value)!==r.sex)return false;
  const filter=$('scope').value;
  if(mode==='step14'){
    if(filter==='below')return val(r,'agreement')!=null && val(r,'agreement')<cutoff();
    if(filter==='changed')return status14(r.step)!==r.step.decision;
    return filter==='all'||filter===status14(r.step);
  }
  if(filter==='partial')return !full(r);
  if(filter==='full')return full(r);
  if(filter==='paired')return !!r.paired;
  if(filter==='sparse')return !r.coefficients;
  if(filter==='propagated')return fields.some(f=>r[f]?.source==='propagated');
  if(fields.includes(filter))return !r[filter];
  return true;
}
function compare(a,b){
  const u=val(a,sortKey), v=val(b,sortKey);
  if((u==null)!==(v==null))return u==null ? 1 : -1;
  const order=typeof u==='string'?u.localeCompare(v,'en'):(u??0)-(v??0);
  return order*sign || a.name.localeCompare(b.name,'en') || a.sex-b.sex;
}
function heading(key,text,attr='',cls='sub'){
  const active=sortKey===key;
  const order=sign===1?'ascending':'descending';
  return `<th ${attr} class="${cls}" aria-sort="${active?order:'none'}"><button data-key="${key}">${text} ${active?(sign===1?'↑':'↓'):'↕'}</button></th>`;
}
function valueCell(r,f,stat) {
  const value=val(r,f+'.'+stat), v=actual(r,f);
  const derived=v?.source==='propagated';
  if(value==null){
    const why=!v?r.gaps[f]||r.gaps.repeat:stat==='hazard'?r.cox:'No same-year comparison';
    return `<td><span class="na" title="${esc(why)}">—</span></td>`;
  }
  return `<td class="${f}"><span class="meter" style="--w:${Math.min(100,Math.abs(value))}%">${fixed(value)}${derived?'<sup>*</sup>':''}</span></td>`;
}
function drawStep(){
  const qs=cutoff()===.5;
  $('head').innerHTML=`<tr>${heading('name','Measurement','','')}${heading('sex','Sex','','sex')}${heading('decision',defaultRule()?'Decision':'Scenario')}${heading('agreement','Agreement')}${heading('people','People')}${heading('boundary','Exclude at')}${qs?heading('q','Adjusted p'):'<th>First pass</th>'}${heading('reversed','Reversed')}</tr>`;
  $('body').innerHTML=visible.map(r=>{
    const s=r.step, d=status14(s), fit=s[basis()];
    const interval=fit?`<span class="interval ${d}" title="Pointwise 95% interval ${pct(fit.lo)} to ${pct(fit.hi)}">
      <i aria-hidden="true" style="--cut:${100*cutoff()}%;--lo:${100*fit.lo}%;--point:${100*fit.agreement}%;--span:${100*(fit.hi-fit.lo)}%"><em></em></i>
      <b>${pct(fit.agreement)}</b></span>`:'<span class="na">—</span>';
    return `<tr data-id="${id(r)}" data-decision="${d}"><td><button class="name" aria-label="${esc(r.name)}, ${sex(r)}, details"><span>›</span>${esc(r.name)}</button><small class="mobile">${sex(r)}</small></td>
      <td>${sex(r)}</td><td>${badge(d)}</td><td>${interval}</td><td>${s.n??'—'}</td>
      <td>${pct(s.limits[basis()],2)}</td><td>${qs?prob(fit?.q):badge(s.decision)}</td><td>${s.reversal==null?'—':pct(s.reversal/100)}</td></tr>`;
  }).join('');
}
function drawTable(){
  if(mode==='step14')return drawStep();
  const visits=mode==='visits';
  const groups=visits?['repeat','choice']:fields;
  const common=heading('name','Measurement','rowspan="2"','')+heading('sex','Sex','rowspan="2"','sex');
  const pair=heading('pairs','Pairs','rowspan="2"')+heading('days','Days','rowspan="2"');
  const label=groups.map(k=>`<th class="grp ${k}" colspan="2">${labels[k]}</th>`).join('');
  const cols=groups.map(f=>heading(f+'.points','Rank pp')+heading(f+'.hazard','Hazard %')).join('');
  $('head').innerHTML=`<tr>${common}${visits?pair:''}${label}${visits?heading('opposite','Disagree %','rowspan="2"'):''}</tr><tr>${cols}</tr>`;
  $('body').innerHTML=visible.map(r=>{
    const metrics=groups.map(f=>valueCell(r,f,'points')+valueCell(r,f,'hazard')).join('');
    const p=r.paired;
    return `<tr data-id="${id(r)}"><td><button class="name" aria-label="${esc(r.name)}, ${sex(r)}, details"><span>›</span>${esc(r.name)}</button><small class="mobile">${sex(r)}</small></td>
      <td>${sex(r)}</td>${visits?'<td>'+n(p.n)+'</td><td>'+p.days+'</td>':''}${metrics}
      ${visits?'<td>'+fixed(p.repeat.opposite,1)+'</td>':''}</tr>`;
  }).join('');
}
function drawPlot(){
  const f=$('series').value;
  const w=innerWidth<620?430:950, h=innerWidth<620?400:420, x0=50, y0=h-44;
  const points=visible.map(r=>[r,val(r,f+'.points'),val(r,f+'.hazard')]).filter(([,x,y])=>x!=null&&y!=null);
  const maxX=Math.max(5,Math.ceil(Math.max(...points.map(p=>p[1]),0)/5)*5);
  const maxY=Math.max(5,Math.ceil(Math.max(...points.map(p=>p[2]),0)/5)*5);
  const minY=Math.floor(Math.min(0,...points.map(p=>p[2]))/5)*5;
  const X=x=>x0+(w-78)*x/maxX;
  const Y=y=>y0-(h-67)*(y-minY)/(maxY-minY);
  const svg=[];
  for(let x=0;x<=maxX;x+=5){
    svg.push(`<path d="M${X(x)} 23 V${y0}" stroke="#e2e9e6"/><text x="${X(x)}" y="${y0+17}" text-anchor="middle">${x}</text>`);
  }
  for(let y=minY;y<=maxY;y+=5){
    svg.push(`<path d="M${x0} ${Y(y)} H${w-28}" stroke="${y===0?'#90aba8':'#e2e9e6'}"/><text x="41" y="${Y(y)+4}" text-anchor="end">${y}%</text>`);
  }
  svg.push(`<text x="50" y="13" font-weight="600">Hazard</text><text x="${w/2}" y="${h-3}" text-anchor="middle">Change in percentile points</text>`);
  for(const [r,x,y] of points){
    const text=`${r.name} · ${sex(r)} · ${x.toFixed(2)} pp / ${y.toFixed(2)}%`;
    svg.push(`<circle role="button" tabindex="0" aria-label="${esc(text)}" data-id="${id(r)}" class="${r.sex===2?'female':''}" cx="${X(x)}" cy="${Y(y)}" r="5"/>`);
  }
  $('chart').className=f;
  $('chart').innerHTML=`<svg viewBox="0 0 ${w} ${h}" fill="#526a74" font-size="13">${svg.join('')}</svg>`;
  $('pointCount').textContent=`${points.length} measurements with both estimates. Select a point for details.`;
  return points.length;
}
function draw(){
  updateHeader();
  const inPlot=mode==='plot', visits=mode==='visits';
  visible=rows.filter(r=>matches(r)&&(!visits||r.paired)).sort(compare);
  document.querySelectorAll('nav button').forEach(b=>b.setAttribute('aria-selected',String(mode===b.dataset.view)));
  $('summary').textContent=mode==='step14'?
    `${visible.length} of ${rows.length} rows · ${report.step.median_days} days between exams at the median · Select a measurement for details`:
     `${visible.length} of ${visits?counts.paired:rows.length} rows · ${$('years').checked?'Interpolated ranks within each completed age':'Ranks after continuous age adjustment'} · ${inPlot?'Select a point':'Select a measurement or sort a column'}`;
  const shown=inPlot?drawPlot():visible.length;
  $('plot').hidden=!inPlot||!shown;
  $('table').hidden=inPlot||!shown;
  $('empty').hidden=!!shown;
  if(!inPlot)drawTable();
  $('note').textContent=mode==='step14'?
    'Bars show individual 95% intervals. The line marks the requirement. “Exclude at” is the first requirement that would exclude this result with the full multiple-testing correction. “Reversed” counts changes of order between people of the same completed age, omitting ties. Untested measurements stay eligible.':
    visits?
    'Both visits shows the mean absolute movement. Choice keeps the second result only if it scores better on fitted time lived. Days is the median interval. Disagree is the share of all pairs for which the two models prefer opposite results.':
    inPlot?'Vertical position measures apparent hazard change. Horizontal position measures rank movement. The two can tell different stories.':
    'A dash means the estimate is unavailable. An asterisk marks a calculation from components assuming zero correlation. The challenge column covers only the scenarios tested. Zero can mean none was favorable.';
}

function source(code){
  const [text,href]=sources[code];
  return `<p class="source"><a href="${esc(href)}" rel="noopener noreferrer" target="_blank">${esc(code)} ↗</a> &nbsp;${esc(text)}</p>`;
}
function outcomes(title,value,year=value.by_year){
  return `<tr><td>${esc(title)}</td><td>${fixed(value.points)}</td><td>${fixed(year)}</td><td>${hazard(value.hazard)}</td></tr>`;
}
function block(content){
  return `<table><thead><tr><th>Comparison</th><th>Rank pp</th><th>Within year pp</th><th>Hazard %</th></tr></thead><tbody>${content}</tbody></table>`;
}
const describeScale=s=>s.unit==='SD'?'SD '+short(s.magnitude):'CV '+short(s.magnitude)+'%';
function scaleSection(r,field){
  const item=r[field];
  if(!item)return `<p>${esc(r.gaps[field])}</p>`;
  const derived=item.source==='propagated';
  let body=outcomes(derived?'Zero correlation':'Estimated movement',item);
  let txt='', refs;
  if(derived){
    body+=outcomes('Smallest combined SD',item.min_sd)+outcomes('Largest combined SD',item.max_sd);
    txt='The other two rows vary correlation to minimize or maximize the combined standard deviation (SD). These are sensitivity checks. The SD limits are not confidence limits for either outcome.';
    const entries=Object.entries(item.inputs);
    refs=[...new Set(entries.map(([,a])=>a.source))].map(source).join('');
    txt+=`</p><p class="small">${entries.map(([key,a])=>esc(key.replaceAll('_',' '))+' '+describeScale(a)).join(' · ')}`;
  }else{
    txt=describeScale(item)+(item.unit==='SD'?' '+esc(r.unit):'')+' per measurement.';
    refs=source(item.source);
  }
  if(field==='analytical'){
    for(const [key,x] of Object.entries(r.alternatives))body+=outcomes(variants[key]||key,x);
    if(r.waist_only)body+=outcomes('Waist error alone',r.waist_only);
  }
  return block(body)+`<p class="small">${txt}</p>${refs}`;
}
function scenarioLabel(s){
  const size=s.kind==='factor'?'×'+short(s.size):s.kind==='calcium'?'Ca ×'+short(s.size)+', albumin ×'+short(s.other):
    s.kind==='add'?(s.size>0?'+':'')+short(s.size):'';
  return `${s.source} · ${s.detail} ${size}`;
}
function challenge(r){
  if(!r.game)return `<p>${esc(r.gaps.game)}</p>`;
  const g=r.game, trials=g.scenarios;
  const details=trials.map(t=>outcomes(scenarioLabel(t),t)).join('');
  const raw=trials.map(t=>`<tr><td>${esc(scenarioLabel(t))}</td><td>${fixed(t.all_points)}</td><td>${hazard(t.all_hazard)}</td><td>${fixed(t.improves,1)}%</td></tr>`).join('');
  return block(outcomes('Best tested option',g)+details)+
    `<p class="small">${fixed(g.improves,1)}% would change their result. The original stays available. Each option is tested alone. ${g.opposite!=null?fixed(g.opposite,1)+'% of all rows improve fitted time lived while the hazard fit worsens.':''}</p>
    <details><summary>Movement even when unfavorable</summary><table><thead><tr><th>Scenario</th><th>Rank pp</th><th>Hazard %</th><th>Favorable</th></tr></thead><tbody>${raw}</tbody></table></details>`+
    [...new Set(trials.map(s=>s.source))].map(source).join('');
}
function repeatSection(r){
  const p=r.paired;
  let result=`<p>${esc(r.gaps.repeat||'')}</p>`;
  if(p){
    result=block(outcomes('Visit 1 vs visit 2',p.repeat,p.by_year)+outcomes('Choice of either',p.choice,p.by_year_choice))+
       `<p>${n(p.n)} pairs · ${p.days} days apart at the median · ${fixed(p.same,1)}% exactly equal.</p>
        <p class="small">Median movement ${fixed(p.median_points)} pp. The 90th percentile was ${fixed(p.p90_points)} pp. The two models disagreed on direction in ${fixed(p.repeat.opposite,1)}% of all pairs. The second result was preferable by time lived for ${fixed(p.choice.improves,1)}%.</p>
        <p class="small">Median age ${fixed(p.age,1)} among these pairs and ${fixed(p.reference_age,1)} among ${n(p.population)} people at the initial exam. ${n(p.by_year_n)} pairs have a same-year reference.</p>`+source('repeat');
  }
  if(r.collection)result+=`<h3>Collection time</h3>`+block(outcomes('Spot vs morning',r.collection))+`<p>${n(r.collection.n)} paired specimens. This comparison changes the sampling protocol.</p>`+source('morning');
  if(r.attempts)result+=`<h3>Number of attempts</h3>`+block(outcomes('First vs best',r.attempts))+`<p>${n(r.attempts.n)} people. Mean increase of ${fixed(r.attempts.kg)} kgf across trials.</p>`+source('attempt');
  return result;
}
function present(caption,title,html){
  $('tooltip').hidden=true;
  $('caption').textContent=caption;
  $('detail').innerHTML=`<h2 id="title">${esc(title)}</h2>${html}`;
  $('panel').showModal();
  $('panel').scrollTop=0;
}
function stepDetail(r){
  const s=r.step, a=s.rank, d=status14(s);
  const shared=r.metric===6636?'<p>Relative fat mass shares the waist-to-height ratio calculation, including its units for the scale check.</p>':'';
  const decision=`<p>${badge(s.decision)} &nbsp;${esc(s.reason)}</p>${shared}`;
  if(!a)return decision+`<section><h3>Retained provisionally</h3><p>Without a matched retest, this step cannot establish repeatability. The other evidence is available in the six estimates.</p>${source('repeat')}</section>`;
  const limits=s.limits, measured=s[basis()];
  const experiment=defaultRule()?'':`<section class="${d}"><h3>Scenario &nbsp; ${badge(d)}</h3>
    <p>${$('basis').selectedOptions[0].text} · Requirement ${pct(cutoff())}. Agreement ${pct(measured.agreement)}. The full correction first excludes this row at ${pct(limits[basis()],2)}.</p></section>`;
  const method=(title,key)=>{
    const x=s[key];
    return `<tr><td>${title}</td><td>${pct(x.agreement)}</td><td>${pct(x.lo)}–${pct(x.hi)}</td><td>${prob(x.p)}</td><td>${prob(x.q)}</td><td>${pct(limits[key],2)}</td></tr>`;
  };
  const order=s.order;
  const b=report.step.audit.bicarbonate, checks=b[String(r.sex)], match=checks.matched;
  const extra=r.metric===114?
    `<p>Median absolute change ${short(checks.median_absolute_change)} mmol/L. The exploratory difference in agreement between men and women was ${fixed(b.difference.estimate,3)} (95% interval ${fixed(b.difference.lo,3)} to ${fixed(b.difference.hi,3)}).</p>
      <details><summary>Change the reference group</summary>
      <p>Agreement was ${pct(checks.first_exam_scale)} using everyone eligible at the first visit to set percentiles. With the original percentiles and no age adjustment, it was ${pct(checks.without_age)}.</p>
      <p>Resampling people ${n(checks.draws)} times gave a 95% interval of ${pct(checks.rank_interval[0])} to ${pct(checks.rank_interval[1])} for the first pass.</p></details>`:'';
  const compareOrders=[111,114].includes(r.metric)?
    `<p>In the same ${n(match.comparable)} comparisons untied for both tests, bicarbonate reversed ${n(match.bicarbonate)} times and sodium ${n(match.sodium)} times. The 90th percentile of movement across people was ${fixed(match.bicarbonate_p90,1)} points for bicarbonate and ${fixed(match.sodium_p90,1)} for sodium.</p>`:'';
  return decision+experiment+`<section class="repeat"><h3>First pass · ${s.n} people · ${s.days} days at the median</h3>
      <p>Stable differences account for ${pct(a.agreement)} of the variation in a single rank after age adjustment. Short-term disagreement accounts for ${pct(1-a.agreement)}.</p>
      <p>Standard deviations were ${fixed(Math.sqrt(a.stable),1)} and ${fixed(Math.sqrt(a.within),1)} percentile points, respectively. The mean absolute movement was ${fixed(s.movement,1)} points.</p>${extra}</section>
    <section><h3>Tests at 50% required agreement</h3><div class="detailTable"><table><thead><tr><th>Scale</th><th>Agreement</th><th>95% interval</th><th>p</th><th>Adjusted p</th><th>Exclude at</th></tr></thead>
      <tbody>${method('Ranks','rank')}${method('Original units','raw')}${method('Shift removed','centered')}</tbody></table></div>
      <p class="small">The first row determines eligibility. Intervals apply to individual estimates. The one-sided tests adjust for ${s.family} hypotheses. “Exclude at” varies the requirement while keeping this correction.</p></section>
    <section><h3>Did people switch order?</h3><p>Among ${n(order.reversed+order.unchanged)} same-age comparisons with a strict order at both visits, ${n(order.reversed)} reversed (${fixed(s.reversal,1)}%). Another ${n(order.tied)} had a tie. People appear in several comparisons.</p>
      ${compareOrders}<p>${fixed(s.same,1)}% had exactly the same result on both visits. Agreement was ${pct(s.near.agreement)} for returns by day ${s.days} (${s.near.n} people) and ${pct(s.later.agreement)} for later returns (${s.later.n} people).</p></section>
    <section><h3>Who returned?</h3><p>Median age was ${fixed(s.age,1)} years among those with two results and ${fixed(s.first_age,1)} among the ${n(s.first_n)} eligible at the first examination. Returning participants had a mean percentile rank of ${fixed(s.return_rank,1)} at the first visit.</p>
      <p class="small">Across the survey’s race and ethnicity categories, the largest difference in any group’s share was ${fixed(s.composition_gap,1)} percentage points. The repeat sample was nonrandom.</p>${source('repeat')}</section>`;
}
function openRow(key){
  const r=lookup.get(key);
  if(mode==='step14')return present('Proposed Step 14 · '+sex(r)+' · '+r.metric,r.name,stepDetail(r));
  const prefix=`<p>${esc(r.unit)} · ${n(r.n)} participants · ${n(r.deaths)} deaths by month ${r.month}</p>`;
  const warning=!r.coefficients?`<p class="warning">Hazard estimates withheld. ${esc(r.cox)}. Ranks can be coarse or sensitive to individual readings in a small sample.</p>`:'';
  const shared=r.metric===6636?'<p>Relative fat mass and waist-to-height ratio share the Step 13 curve. All changes use that ratio.</p>':'';
  const parts=fields.map(f=>`<section class="${f}"><h3>${labels[f]}</h3>${f==='game'?challenge(r):scaleSection(r,f)}</section>`).join('');
  present('Measurement '+r.metric+' · '+sex(r),r.name,prefix+warning+shared+parts+
      `<section class="repeat"><h3>Repeat visits</h3>${repeatSection(r)}</section>
      <p class="small">Ranks use the original age adjustment. The second rank column compares readings within a completed year of age (${n(r.by_year_n)} eligible reference readings). Both are in percentile points. Hazard differences are associations.</p>`);
}
function methods(){
  if(mode==='step14')return present('Proposed Step 14','Exclude measurements with poor short-term repeatability',`
    <section><h3>What makes one reading useful?</h3><p>We compare stable differences between people with how much the same person’s reading varies across two examinations. At 50% agreement, the two sources contribute equally. That boundary is a judgment about one reading. Move the slider to explore a different requirement.</p></section>
    <section><h3>How are the ranks calculated?</h3><p>For each sex, put both visits on a common percentile scale and split ties evenly. Fit a smooth age curve to the average of each person’s two ranks. Subtract the variance of the half-differences from the residual variance of these averages to estimate stable variation.</p>
    <p>Short-term disagreement is twice the sum of the variance and squared mean of the half-differences. Agreement is stable variation divided by the sum of both components. The model assumes independent visit errors around a stable level.</p></section>
    <section><h3>What counts as an exclusion?</h3><p>Leave one person out at a time and refit. Test for agreement below the requirement on the Fisher z scale. Apply the Benjamini–Hochberg correction within each sex at 5%. Include missing tests as p = 1 for the correction. Waist-to-height ratio and relative fat mass count once. Searching or filtering never changes the correction.</p>
    <p>The first pass uses ranks and a 50% requirement. The other scales and requirements are sensitivity checks. All comparisons between people of the same completed age are descriptive. A reversal means the person with the higher numerical result changed.</p></section>
    <section><h3>What remains uncertain?</h3><p>Only ${report.step.available} people from the development sample returned with a recorded interval of ${report.step.first_day}–${report.step.last_day} days. Fewer had both readings for any one test. The subsample was nonrandom, and dependence between people could affect the uncertainty. We used no survey design weights or sampling units. This analysis measures total short-term disagreement. It cannot separate a change in health from a change in measurement conditions.</p>${source('repeat')}</section>`);
  present('Study notes','Reading the six estimates',`
    <section><h3>What moves?</h3><p>Each row concerns a single measurement in one sex. There is no combined clock. A larger percentile change means a larger shift in the person’s place among peers. A larger hazard contrast means that a change in the result looks more consequential under a separate mortality model.</p></section>
    <section><h3>Two scales</h3><p>We subtract the Step 12 age curve and compare empirical percentiles of the deviations. Modeled pairs exclude their own starting reading. The within-year check interpolates midranks at each completed age and omits ages with no spread.</p>
    <p>Step 12 models months lived. To compare hazard, we fit a Cox model separately at the selected month, with the same age and measurement terms and a baseline hazard per wave. The result is an in-sample association. Five sparse fits are withheld.</p></section>
    <section><h3>Short-term challenges</h3><p>For each person, keep the original value or the single tested shift with the greatest gain in fitted months lived. Report the average absolute rank change and the signed percentage reduction in fitted hazard, counting unchanged results as zero. A negative hazard value means that the models disagree on what looks favorable.</p>
    <p>The scenarios transfer published group contrasts and some protocol deviations. They cannot establish maximum gameability. Some lack time controls, and different measurements have different sets of scenarios.</p></section>
    <section><h3>Biological variation and technical error</h3><p>For each source of variation, model two readings around the observed value. Each reported standard deviation (SD) or coefficient of variation (CV) governs a single reading. Average over the distribution of absolute differences for two independent errors. Use geometric midpoints for relative error and arithmetic midpoints for additive error.</p>
    <p>Hazard shows the average gap as a percentage of the larger fitted hazard. For derived quantities, an asterisk marks first-order propagation assuming uncorrelated inputs. The row details show sensitivity to unknown correlations. These projections can exceed what happens at a real retest.</p></section>
    <section><h3>What happened on a second visit?</h3><p>Observed movement combines collection, measurement and biological variation. “Choice of two” measures the gain from keeping the second reading only when it improves fitted time lived. Sample selection and true changes between visits can matter. The repeat subsample is nonrandom.</p>${source('repeat')}</section>
    <section><h3>Coverage</h3><p>${counts.cells} of ${n(6*counts.total)} cells have a value. ${counts.paired} rows have repeat visits. Missing evidence carries no penalty.</p>
    <details><summary>All sources</summary>${Object.keys(sources).sort().map(source).join('')}</details></section>`);
}
function download(output,filename){
  const lines=output.map(row=>row.map(value=>'"'+String(value??'').replaceAll('"','""')+'"').join(',')).join('\r\n');
  const a=document.createElement('a');
  a.href=URL.createObjectURL(new Blob(['\ufeff',lines],{type:'text/csv;charset=utf-8'}));
  a.download=filename;
  a.click();
  setTimeout(()=>URL.revokeObjectURL(a.href),1000);
}
function save(){
  if(mode==='step14'){
    const heading=['id','sex','measurement','first_pass','first_pass_reason','scenario_scale','required_agreement','scenario_result','exclude_at','n','median_days','agreement','lo95','hi95','p_at_half','q_at_half','same_age_reversed_pct','same_age_reversed','same_age_unchanged','same_age_tied'];
    const data=visible.map(r=>{
      const s=r.step,x=s[basis()];
      return [r.metric,sex(r),r.name,s.decision,s.reason,basis(),cutoff(),status14(s),s.limits[basis()],s.n,s.days,x?.agreement,x?.lo,x?.hi,x?.p,x?.q,s.reversal,s.order?.reversed,s.order?.unchanged,s.order?.tied];
    });
    return download([heading,...data],'step-14.csv');
  }
  const header=['id','sex','measurement','unit','rank_definition','fit_n','deaths','follow_up_months'];
  const metrics=[...fields,'repeat','choice'];
  for(const f of metrics)header.push(f+'_pp',f+'_hazard_pct');
  header.push('repeat_n','median_days','disagree_pct','biological_basis','technical_basis');
  const output=[header,...visible.map(r=>[r.metric,sex(r),r.name,r.unit,$('years').checked?'completed_age':'age_adjusted',r.n,r.deaths,r.month,
    ...metrics.flatMap(f=>[val(r,f+'.points'),val(r,f+'.hazard')]),r.paired?.n,r.paired?.days,r.paired?.repeat.opposite,
    r.biological?.source,r.analytical?.source])];
  download(output,'measurement-stability.csv');
}
const tabs=[...document.querySelectorAll('nav button')];
function options(){
  $('scope').innerHTML=mode==='step14'?stepOptions:scopeOptions;
  $('scope').setAttribute('aria-label',mode==='step14'?'Screening status':'Evidence coverage');
}
tabs.forEach((tab,i)=>{
  tab.onclick=()=>{
    const changed=(mode==='step14')!==(tab.dataset.view==='step14');
    mode=tab.dataset.view;
    if(changed)options();
    sortKey=mode==='step14'?'agreement':'name'; sign=1;
    $('table').scrollTop=0; $('table').scrollLeft=0;
    draw();
  };
  tab.onkeydown=e=>{
    if(e.key==='ArrowRight'||e.key==='ArrowLeft'){
      const next=tabs[(i+(e.key==='ArrowRight'?1:tabs.length-1))%tabs.length];
      next.focus(); next.click();
    }
  };
});
for(const key of ['query','sex','scope','years','series','basis','threshold'])$(key).oninput=()=>{
  if(sortKey==='q'&&cutoff()!==.5)sortKey='boundary';
  $('table').scrollTop=0;
  draw();
};
$('defaultRule').onclick=()=>{
  $('basis').value='rank';$('threshold').value=50;
  if($('scope').value==='changed')$('scope').value='all';
  $('table').scrollTop=0;draw();
};
$('reset').onclick=()=>{$('scope').value='all';$('sex').value='';$('query').value='';draw();};
$('head').onclick=e=>{
  const b=e.target.closest('button');
  if(!b)return;
  const key=b.dataset.key;
  sign=key===sortKey?-sign:['name','sex','decision','q','boundary','agreement'].includes(key)?1:-1;
  sortKey=key;
  $('table').scrollTop=0;
  draw();
  $('head').querySelector(`[data-key="${key}"]`)?.focus({preventScroll:true});
};
for(const key of ['body','chart'])$(key).onclick=e=>{
  const target=e.target.closest('[data-id]');
  if(target)openRow(target.dataset.id);
};
$('chart').onkeydown=e=>{
  if(e.target.dataset.id && ['Enter',' '].includes(e.key)){
    e.preventDefault();openRow(e.target.dataset.id);
  }
};
function tip(e){
  if(!e.target.dataset.id){$('tooltip').hidden=true;return;}
  const rect=e.target.getBoundingClientRect(), t=$('tooltip');
  t.textContent=e.target.getAttribute('aria-label');t.hidden=false;
  t.style.left=Math.max(5,Math.min(innerWidth-t.offsetWidth-10,rect.right+10))+'px';
  t.style.top=Math.min(innerHeight-t.offsetHeight-8,Math.max(5,rect.top-t.offsetHeight-5))+'px';
}
$('chart').onpointermove=tip;
$('chart').onfocusin=tip;
$('chart').onpointerleave=$('chart').onfocusout=()=>{$('tooltip').hidden=true;};
$('methods').onclick=methods;
$('export').onclick=save;
$('close').onclick=()=>$('panel').close();
$('panel').onclick=e=>{if(e.target===$('panel'))$('panel').close();};
window.addEventListener('resize',()=>{if(mode==='plot')drawPlot();});
options();
draw();
