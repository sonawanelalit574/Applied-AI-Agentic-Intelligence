const $ = s => document.querySelector(s);
let latest = null, profile = {};
const fields = [
  ["age","What is your age?","number"],
  ["annual_income","What is your annual family income (₹)?","number"],
  ["gender","What is the applicant's gender?","select",["woman","man"]],
  ["farmer","Are you a farmer?","bool"],
  ["bpl","Is your household BPL?","bool"],
  ["rural","Do you live in a rural area?","bool"],
  ["bank_account","Do you have a bank account?","bool"],
  ["girl_child_under_10","Do you have a girl child under 10?","bool"],
  ["pregnant_or_nursing","Are you pregnant or nursing?","bool"],
  ["pucca_house","Do you have a pucca house?","bool"],
  ["lpg_connection","Do you already have an LPG connection?","bool"]
];
function esc(s){return String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));}
function labelState(s){return s==="criteria_matched"?"Criteria matched":s==="potential_match"?"More information needed":"Not matched";}
function render(data){
 latest=data; profile=data.profile||{};
 $("#results").classList.remove("hidden");
 $("#stats").innerHTML = `<div class="stat"><b>${data.summary.criteria_matched}</b><span>Criteria matched*</span></div><div class="stat"><b>${data.summary.potential_matches}</b><span>Potential matches</span></div><div class="stat"><b>${data.summary.not_matched}</b><span>Not matched</span></div>`;
 const order={"criteria_matched":0,"potential_match":1,"not_matched":2};
 const sorted=[...data.matches].sort((a,b)=>order[a.status]-order[b.status]);
 $("#matches").innerHTML=sorted.map(m=>`<article class="scheme"><div class="schemehead"><h4>${esc(m.name)}</h4><span class="badge ${m.status==="criteria_matched"?"matched":m.status==="potential_match"?"potential":"notmatched"}">${labelState(m.status)}</span></div><p>${esc(m.description)} · ${esc(m.benefit)}</p><div class="criteria">${m.criteria.map(c=>`<span>${c.state==="met"?"✓":c.state==="not_met"?"×":"?"} ${esc(c.label)}</span>`).join("")}</div><a href="${esc(m.url)}" target="_blank" rel="noopener">Official scheme website ↗</a><div class="note">${esc(m.note)}</div></article>`).join("");
 $("#questions").innerHTML=data.questions.length?data.questions.map(q=>{
   const f=fields.find(x=>x[0]===q.field); if(!f)return "";
   let control=f[2]==="bool"?`<select data-field="${f[0]}"><option value="">Select answer</option><option value="true">Yes</option><option value="false">No</option></select>`:f[2]==="select"?`<select data-field="${f[0]}"><option value="">Select answer</option>${f[3].map(v=>`<option value="${v}">${v}</option>`).join("")}</select>`:`<input data-field="${f[0]}" type="number" min="0" placeholder="Enter value">`;
   return `<div class="question"><label>${esc(f[1])}</label>${control}</div>`;
 }).join(""):`<p class="muted small">No additional profile questions were identified by the current rule set. You can still review each scheme's official conditions.</p>`;
 $("#documents").innerHTML=data.documents.length?data.documents.map(d=>`<label class="doc"><input type="checkbox"> ${esc(d)}</label>`).join(""):`<p class="muted small">Documents will appear when a scheme is a potential or criteria-matched result.</p>`;
 $("#plan").innerHTML=data.plan.map((p,i)=>`<div class="planitem"><span class="num">${i+1}</span><div><b>${esc(p.title)}</b><p>${esc(p.detail)}</p></div></div>`).join("");
 $("#trace").innerHTML=data.trace.map(t=>`<div class="traceitem"><b>${esc(t.agent)}</b><span>${esc(t.result)}</span></div>`).join("");
 $("#safety").innerHTML=data.safety.map(s=>`<li>${esc(s)}</li>`).join("");
 $("#agentlist").innerHTML=data.trace.map((t,i)=>`<div class="agent done"><b>${String(i+1).padStart(2,"0")}</b><span><strong>${esc(t.agent)}</strong><small>${esc(t.result)}</small></span><i>✓</i></div>`).join("");
 $("#results").scrollIntoView({behavior:"smooth",block:"start"});
}
async function analyze(){
 const message=$("#message").value.trim();
 if(!message&&!Object.keys(profile).length){$("#status").textContent="Please describe your situation first.";return;}
 const btn=$("#analyze");btn.disabled=true;$("#status").textContent="Agents are analyzing your situation…";
 try{
   const res=await fetch("/api/analyze",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({message,profile})});
   if(!res.ok)throw new Error("Server returned "+res.status);
   const data=await res.json();render(data);$("#status").textContent="Analysis complete.";
 }catch(e){$("#status").textContent="Could not analyze. Is the server running? "+e.message;}
 finally{btn.disabled=false;}
}
$("#analyze").addEventListener("click",()=>{profile={};analyze();});
$("#reanalyze").addEventListener("click",()=>{
 document.querySelectorAll("[data-field]").forEach(el=>{
   if(el.value==="")return;
   const f=el.dataset.field;
   profile[f]=el.type==="number"?Number(el.value):el.value==="true"?true:el.value==="false"?false:el.value;
 });
 analyze();
});
$("#reset").addEventListener("click",()=>{profile={};latest=null;$("#message").value="";$("#results").classList.add("hidden");$("#status").textContent="";});
document.querySelectorAll("[data-example]").forEach(b=>b.addEventListener("click",()=>{$("#message").value=b.dataset.example;}));
$("#print").addEventListener("click",()=>window.print());
$("#theme").addEventListener("click",()=>{const dark=document.documentElement.dataset.theme!=="dark";document.documentElement.dataset.theme=dark?"dark":"light";localStorage.setItem("sahayak-theme",dark?"dark":"light");});
const saved=localStorage.getItem("sahayak-theme");if(saved)document.documentElement.dataset.theme=saved;
